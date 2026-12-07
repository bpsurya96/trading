import argparse
import gc
import json
import os
import subprocess
import sys
import time
import wave
import numpy as np
from faster_whisper import WhisperModel

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from db_utils import ANALYSIS_DIR, BASE_DIR, get_conn, log_stage, update_video

AUDIO_DIR = os.path.join(ANALYSIS_DIR, "audio")
TRANSCRIPTS_DIR = os.path.join(ANALYSIS_DIR, "transcripts")
CHECKPOINTS_DIR = os.path.join(ANALYSIS_DIR, "checkpoints")

DOMAIN_PROMPT = (
    "Nifty, BankNifty, FinNifty, Sensex, POB, Purity of Breakout, TPS, Time Price Square, "
    "ONM, Decider, Zig Zag, VIX, Gann Square of 9, Fibonacci, option chain, strike price, "
    "ATM, OTM, ITM, call, put, stop loss, target, support, resistance, breakout, retest."
)


def fmt_srt_time(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    h, rem = divmod(ms_total, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def fmt_txt_time(seconds: float) -> str:
    s_total = max(0, int(seconds))
    h, rem = divmod(s_total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def extract_audio(video_path: str, wav_path: str, video_name: str):
    if os.path.exists(wav_path) and os.path.getsize(wav_path) > 100_000:
        log_stage(video_name, "audio", "skipped", f"Using existing {wav_path}")
        update_video(video_name, audio_extracted=1, status="Audio Extracted")
        return

    os.makedirs(AUDIO_DIR, exist_ok=True)
    t0 = time.time()
    log_stage(video_name, "audio", "started", f"Extracting 16kHz mono WAV to {wav_path}")
    cmd = [
        "ffmpeg", "-y", "-i", video_path,
        "-vn", "-acodec", "pcm_s16le", "-ar", "16000", "-ac", "1",
        wav_path,
    ]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg audio extraction failed: {proc.stderr[-500:]}")
    dt = time.time() - t0
    log_stage(video_name, "audio", "completed", f"Extracted in {dt:.2f}s ({os.path.getsize(wav_path)/1e6:.1f} MB)")
    update_video(video_name, audio_extracted=1, status="Audio Extracted", last_error=None)


def compute_silence_boundaries(wav_path: str, target_chunk_sec: float = 600.0) -> list[tuple[int, int]]:
    """Find sample boundaries near every target_chunk_sec at the quietest 100ms window (+/-15s)."""
    with wave.open(wav_path, "rb") as wf:
        sr = wf.getframerate()
        n_frames = wf.getnframes()
        assert sr == 16000, f"Expected 16000Hz WAV, got {sr}"

        target_samples = int(target_chunk_sec * sr)
        if n_frames <= target_samples:
            return [(0, n_frames)]

        boundaries = [0]
        search_half = int(15 * sr)
        win = int(0.1 * sr)  # 100ms window

        pos = target_samples
        while pos + int(60 * sr) < n_frames:
            lo = max(boundaries[-1] + int(60 * sr), pos - search_half)
            hi = min(n_frames - int(10 * sr), pos + search_half)
            wf.setpos(lo)
            raw = wf.readframes(hi - lo)
            samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
            # Compute energy per 100ms block
            n_blocks = len(samples) // win
            if n_blocks > 0:
                blocks = samples[: n_blocks * win].reshape(n_blocks, win)
                energies = np.mean(blocks * blocks, axis=1)
                best_idx = int(np.argmin(energies))
                split_sample = lo + best_idx * win + win // 2
            else:
                split_sample = pos
            boundaries.append(split_sample)
            pos = split_sample + target_samples

        boundaries.append(n_frames)
        return [(boundaries[i], boundaries[i + 1]) for i in range(len(boundaries) - 1)]


def read_wav_slice(wav_path: str, start_sample: int, end_sample: int) -> np.ndarray:
    with wave.open(wav_path, "rb") as wf:
        wf.setpos(start_sample)
        raw = wf.readframes(end_sample - start_sample)
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


def transcribe_video(video_name: str, model_name: str, device: str, compute_type: str, chunk_sec: float, force: bool):
    os.makedirs(TRANSCRIPTS_DIR, exist_ok=True)
    stem = os.path.splitext(video_name)[0]
    video_path = os.path.join(BASE_DIR, video_name)
    wav_path = os.path.join(AUDIO_DIR, f"{stem}.wav")

    txt_path = os.path.join(TRANSCRIPTS_DIR, f"{stem}.txt")
    srt_path = os.path.join(TRANSCRIPTS_DIR, f"{stem}.srt")
    json_path = os.path.join(TRANSCRIPTS_DIR, f"{stem}.json")
    partial_path = os.path.join(CHECKPOINTS_DIR, f"{stem}_transcript_partial.jsonl")

    if not force and all(os.path.exists(p) for p in [txt_path, srt_path, json_path]):
        with get_conn() as conn:
            row = conn.execute("SELECT transcription_completed FROM videos WHERE video_name=?", (video_name,)).fetchone()
        if row and row[0] == 1:
            print(f"[{video_name}] Transcription already completed, skipping.")
            return

    extract_audio(video_path, wav_path, video_name)

    chunks = compute_silence_boundaries(wav_path, target_chunk_sec=chunk_sec)
    log_stage(video_name, "transcription", "started", f"model={model_name}, device={device}, compute={compute_type}, chunks={len(chunks)}")

    # Check partial progress
    completed_chunks = set()
    existing_segments = []
    detected_lang = None
    detected_prob = None
    if not force and os.path.exists(partial_path):
        with open(partial_path, "r", encoding="utf-8") as pf:
            for line in pf:
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                if rec.get("type") == "chunk_done":
                    completed_chunks.add(rec["chunk_idx"])
                    if not detected_lang and rec.get("language"):
                        detected_lang = rec["language"]
                        detected_prob = rec.get("language_probability")
                elif rec.get("type") == "segment":
                    existing_segments.append(rec["segment"])
        if completed_chunks:
            print(f"[{video_name}] Resuming from partial checkpoint: {len(completed_chunks)}/{len(chunks)} chunks done.")

    t0 = time.time()
    model = None
    try:
        model = WhisperModel(model_name, device=device, compute_type=compute_type)
        mode = "w" if force or not os.path.exists(partial_path) else "a"
        with open(partial_path, mode, encoding="utf-8") as pf:
            for c_idx, (s_start, s_end) in enumerate(chunks):
                if c_idx in completed_chunks:
                    continue
                offset_sec = s_start / 16000.0
                dur_chunk = (s_end - s_start) / 16000.0
                audio_np = read_wav_slice(wav_path, s_start, s_end)

                segments_gen, info = model.transcribe(
                    audio_np,
                    language=None,  # auto-detect per chunk or overall
                    beam_size=5,
                    vad_filter=True,
                    vad_parameters=dict(min_silence_duration_ms=500),
                    initial_prompt=DOMAIN_PROMPT,
                    condition_on_previous_text=True,
                )

                if detected_lang is None and info.language:
                    detected_lang = info.language
                    detected_prob = float(info.language_probability)

                chunk_segs = 0
                for seg in segments_gen:
                    text = seg.text.strip()
                    if not text:
                        continue
                    item = {
                        "start": round(offset_sec + float(seg.start), 2),
                        "end": round(offset_sec + float(seg.end), 2),
                        "text": text,
                    }
                    existing_segments.append(item)
                    pf.write(json.dumps({"type": "segment", "chunk_idx": c_idx, "segment": item}, ensure_ascii=False) + "\n")
                    chunk_segs += 1

                pf.write(json.dumps({
                    "type": "chunk_done",
                    "chunk_idx": c_idx,
                    "language": info.language,
                    "language_probability": float(info.language_probability),
                    "segments_count": chunk_segs,
                }) + "\n")
                pf.flush()
                del audio_np
                gc.collect()
                print(f"[{video_name}] Chunk {c_idx+1}/{len(chunks)} ({dur_chunk:.1f}s @ {fmt_txt_time(offset_sec)}) -> {chunk_segs} segs (lang={info.language}:{info.language_probability:.2f})")

    finally:
        if model is not None:
            del model
        gc.collect()

    elapsed = time.time() - t0

    # Sort segments cleanly by start time
    existing_segments.sort(key=lambda x: (x["start"], x["end"]))

    # Write TXT
    with open(txt_path, "w", encoding="utf-8") as tf:
        tf.write(f"# Transcript: {video_name}\n")
        tf.write(f"# Detected Language: {detected_lang} (prob={detected_prob})\n")
        tf.write(f"# Model: faster-whisper {model_name} ({device}, {compute_type})\n\n")
        for s in existing_segments:
            tf.write(f"[{fmt_txt_time(s['start'])} -> {fmt_txt_time(s['end'])}] {s['text']}\n")

    # Write SRT
    with open(srt_path, "w", encoding="utf-8") as sf:
        for i, s in enumerate(existing_segments, 1):
            sf.write(f"{i}\n")
            sf.write(f"{fmt_srt_time(s['start'])} --> {fmt_srt_time(s['end'])}\n")
            sf.write(f"{s['text']}\n\n")

    # Write JSON (Section 5 format)
    lang_map = {"en": "English", "hi": "Hindi"}
    lang_label = lang_map.get(detected_lang, detected_lang or "unknown")
    with open(json_path, "w", encoding="utf-8") as jf:
        json.dump(
            {
                "video": video_name,
                "language": lang_label,
                "language_code": detected_lang,
                "language_probability": detected_prob,
                "model": model_name,
                "device": device,
                "compute_type": compute_type,
                "segments_count": len(existing_segments),
                "segments": existing_segments,
            },
            jf,
            indent=2,
            ensure_ascii=False,
        )

    update_video(
        video_name,
        detected_language=f"{lang_label} ({detected_prob:.2f})" if detected_prob else lang_label,
        transcription_completed=1,
        whisper_model=model_name,
        compute_type=f"{device}:{compute_type}",
        transcription_time_sec=round(elapsed, 2),
        status="Transcription Completed",
        last_error=None,
    )
    log_stage(video_name, "transcription", "completed", f"segs={len(existing_segments)}, lang={lang_label}, elapsed={elapsed:.2f}s")
    print(f"[{video_name}] Saved TXT, SRT, JSON ({len(existing_segments)} segments) in {elapsed:.2f}s")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True, help="Video filename in lecture_videos/")
    parser.add_argument("--model", default="medium")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--compute-type", default="int8_float16")
    parser.add_argument("--chunk-sec", type=float, default=600.0)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    try:
        transcribe_video(args.video, args.model, args.device, args.compute_type, args.chunk_sec, args.force)
    except Exception as e:
        log_stage(args.video, "transcription", "failed", str(e))
        update_video(args.video, status="Failed", last_error=str(e)[:500])
        raise


if __name__ == "__main__":
    main()
