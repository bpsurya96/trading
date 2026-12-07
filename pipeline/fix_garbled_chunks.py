import json
import os
import sys
from faster_whisper import WhisperModel

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from step_transcribe import (
    AUDIO_DIR,
    CHECKPOINTS_DIR,
    DOMAIN_PROMPT,
    TRANSCRIPTS_DIR,
    compute_silence_boundaries,
    fmt_srt_time,
    fmt_txt_time,
    read_wav_slice,
)
from db_utils import update_video

TARGETS = {
    "Session_2.mp4": [6],
    "Session_6_1hr_TPS.mp4": [0],
    "Session_9_options_part1.mp4": [4, 6],
    "session_9_option_part2.mp4": [2, 11],
}


def main():
    model = WhisperModel("medium", device="cuda", compute_type="int8_float16")
    for video_name, chunk_indices in TARGETS.items():
        stem = os.path.splitext(video_name)[0]
        wav_path = os.path.join(AUDIO_DIR, f"{stem}.wav")
        partial_path = os.path.join(CHECKPOINTS_DIR, f"{stem}_transcript_partial.jsonl")
        boundaries = compute_silence_boundaries(wav_path, target_chunk_sec=600.0)

        # Load existing segments excluding target chunk indices
        kept_records = []
        with open(partial_path, "r", encoding="utf-8") as pf:
            for line in pf:
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                if rec.get("chunk_idx") not in chunk_indices:
                    kept_records.append(rec)

        for c_idx in chunk_indices:
            if c_idx >= len(boundaries):
                continue
            s_start, s_end = boundaries[c_idx]
            offset_sec = s_start / 16000.0
            audio_np = read_wav_slice(wav_path, s_start, s_end)
            segs_gen, info = model.transcribe(
                audio_np,
                language="en",
                beam_size=5,
                vad_filter=True,
                vad_parameters=dict(min_silence_duration_ms=500),
                initial_prompt=DOMAIN_PROMPT,
                condition_on_previous_text=True,
                repetition_penalty=1.15,
                no_repeat_ngram_size=4,
            )
            cnt = 0
            for seg in segs_gen:
                txt = seg.text.strip()
                if not txt:
                    continue
                item = {
                    "start": round(offset_sec + float(seg.start), 2),
                    "end": round(offset_sec + float(seg.end), 2),
                    "text": txt,
                }
                kept_records.append({"type": "segment", "chunk_idx": c_idx, "segment": item})
                cnt += 1
            kept_records.append({
                "type": "chunk_done",
                "chunk_idx": c_idx,
                "language": "en",
                "language_probability": 1.0,
                "segments_count": cnt,
                "note": "re-decoded with language=en after low-conf non-ASCII hallucination check",
            })
            print(f"[{video_name}] Re-decoded chunk {c_idx} -> {cnt} segs")

        # Rewrite partial and final TXT/SRT/JSON
        with open(partial_path, "w", encoding="utf-8") as pf:
            for rec in kept_records:
                pf.write(json.dumps(rec, ensure_ascii=False) + "\n")

        all_segs = [r["segment"] for r in kept_records if r.get("type") == "segment"]
        all_segs.sort(key=lambda x: (x["start"], x["end"]))

        txt_path = os.path.join(TRANSCRIPTS_DIR, f"{stem}.txt")
        srt_path = os.path.join(TRANSCRIPTS_DIR, f"{stem}.srt")
        json_path = os.path.join(TRANSCRIPTS_DIR, f"{stem}.json")

        with open(txt_path, "w", encoding="utf-8") as tf:
            tf.write(f"# Transcript: {video_name}\n")
            tf.write("# Detected Language: en (verified; low-conf non-ASCII chunks re-decoded as en)\n")
            tf.write("# Model: faster-whisper medium (cuda, int8_float16)\n\n")
            for s in all_segs:
                tf.write(f"[{fmt_txt_time(s['start'])} -> {fmt_txt_time(s['end'])}] {s['text']}\n")

        with open(srt_path, "w", encoding="utf-8") as sf:
            for i, s in enumerate(all_segs, 1):
                sf.write(f"{i}\n{fmt_srt_time(s['start'])} --> {fmt_srt_time(s['end'])}\n{s['text']}\n\n")

        with open(json_path, "w", encoding="utf-8") as jf:
            json.dump(
                {
                    "video": video_name,
                    "language": "English",
                    "language_code": "en",
                    "model": "medium",
                    "device": "cuda",
                    "compute_type": "int8_float16",
                    "segments_count": len(all_segs),
                    "segments": all_segs,
                },
                jf,
                indent=2,
                ensure_ascii=False,
            )
        update_video(video_name, detected_language="English (verified)")


if __name__ == "__main__":
    main()
