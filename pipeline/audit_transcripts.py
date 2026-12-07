import glob
import json
import os
import sqlite3

DB_PATH = "/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/checkpoints/pipeline_state.db"
TRANSCRIPTS_DIR = "/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/transcripts"
PARTIALS_DIR = "/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/checkpoints"

print("=== DB SUMMARY ===")
with sqlite3.connect(DB_PATH) as conn:
    conn.row_factory = sqlite3.Row
    for r in conn.execute("SELECT video_name, duration_sec, detected_language, status, transcription_time_sec, frames_count FROM videos ORDER BY video_name"):
        print(f"{r['video_name']:30s} | {r['duration_sec']/60:6.1f}m | {str(r['detected_language']):15s} | {r['status']:26s} | tr={r['transcription_time_sec']}s | frames={r['frames_count']}")

print("\n=== NON-ASCII / LOW-CONFIDENCE CHUNK AUDIT ===")
for jf in sorted(glob.glob(os.path.join(TRANSCRIPTS_DIR, "*.json"))):
    with open(jf, "r", encoding="utf-8") as f:
        data = json.load(f)
    segs = data["segments"]
    non_ascii = [s for s in segs if any(ord(c) > 127 for c in s["text"])]
    stem = os.path.splitext(os.path.basename(jf))[0]
    pfile = os.path.join(PARTIALS_DIR, f"{stem}_transcript_partial.jsonl")
    chunk_langs = []
    if os.path.exists(pfile):
        with open(pfile, "r", encoding="utf-8") as pf:
            for line in pf:
                rec = json.loads(line)
                if rec.get("type") == "chunk_done":
                    chunk_langs.append((rec["chunk_idx"], rec["language"], round(rec["language_probability"], 2), rec["segments_count"]))
    non_en_chunks = [c for c in chunk_langs if c[1] != "en"]
    print(f"{data['video']:30s} | segs={len(segs):4d} | non_ascii_segs={len(non_ascii):3d} | non_en_chunks={non_en_chunks}")
    for s in non_ascii[:8]:
        print(f"    [{s['start']:7.1f}s] {s['text']}")
