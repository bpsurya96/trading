import argparse
import json
import os
import re
import subprocess
import sys
import time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from db_utils import ANALYSIS_DIR, BASE_DIR, get_conn, log_stage, update_video

FRAMES_ROOT = os.path.join(ANALYSIS_DIR, "extracted_frames")
TRANSCRIPTS_DIR = os.path.join(ANALYSIS_DIR, "transcripts")

TRIGGER_PATTERNS = [
    r"\bchart\b", r"\bcandle\b", r"\btime\s*frame\b", r"\bminute\b", r"\bhour\b",
    r"\bindicator\b", r"\bzig\s*zag\b", r"\bpob\b", r"\bpurity\b", r"\btps\b",
    r"\bentry\b", r"\bexit\b", r"\bstop\s*loss\b", r"\bsl\b", r"\btarget\b",
    r"\bsupport\b", r"\bresistance\b", r"\btrend\b", r"\bstrike\b", r"\boption\s*chain\b",
    r"\bvix\b", r"\bdecider\b", r"\bonm\b", r"\bformula\b", r"\bexcel\b", r"\bscript\b",
    r"\bexample\b", r"\bbacktest\b", r"\blot\b", r"\bbreakout\b", r"\bretest\b",
    r"\bfake\b", r"\bmagical\b", r"\bastro\b", r"\bgann\b", r"\bfibo\b",
    r"\bsquare\b", r"\bdepth\b", r"\bdeviation\b", r"\brejection\b", r"\btiming\b",
    r"\brisk\b", r"\breward\b", r"\bnifty\b", r"\bbank\s*nifty\b", r"\bforex\b",
]
TRIGGER_RE = re.compile("|".join(TRIGGER_PATTERNS), re.IGNORECASE)


def fmt_hms(seconds: float) -> str:
    s = int(round(seconds))
    h, rem = divmod(s, 3600)
    m, sec = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{sec:02d}"


def load_transcript_triggers(stem: str) -> list[dict]:
    json_path = os.path.join(TRANSCRIPTS_DIR, f"{stem}.json")
    if not os.path.exists(json_path):
        return []
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    triggers = []
    for seg in data.get("segments", []):
        m = TRIGGER_RE.findall(seg["text"])
        if m:
            kws = sorted(set(k.lower() for k in m))
            triggers.append({
                "time": float(seg["start"]),
                "end": float(seg["end"]),
                "keywords": kws[:5],
                "text": seg["text"],
            })
    return triggers


def scan_video_changes(video_path: str, duration_sec: float, fps_scan: float = 0.25):
    """Stream downscaled grayscale frames at fps_scan (default 1 frame per 4s) using keyframe-friendly decode."""
    w, h = 320, 180
    frame_bytes = w * h
    cmd = [
        "ffmpeg", "-v", "error",
        "-skip_frame", "nokey",
        "-i", video_path,
        "-vf", f"fps={fps_scan},scale={w}:{h}",
        "-f", "rawvideo", "-pix_fmt", "gray", "-",
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    frames = []
    idx = 0
    while True:
        buf = proc.stdout.read(frame_bytes)
        if len(buf) < frame_bytes:
            break
        arr = np.frombuffer(buf, dtype=np.uint8)
        t = idx / fps_scan
        if t <= duration_sec + 5:
            frames.append((t, arr))
        idx += 1
    _, stderr = proc.communicate()
    if proc.returncode != 0 and not frames:
        raise RuntimeError(f"FFmpeg frame scan failed: {stderr.decode(errors='ignore')[-400:]}")
    return frames


def extract_single_frame(video_path: str, ts: float, out_path: str):
    cmd = [
        "ffmpeg", "-v", "error", "-y",
        "-ss", f"{ts:.3f}",
        "-i", video_path,
        "-frames:v", "1",
        "-q:v", "2",
        out_path,
    ]
    subprocess.run(cmd, check=True)


def process_frames(
    video_name: str,
    interval_sec: float = 180.0,
    scene_thresh: float = 12.0,
    dedup_thresh: float = 3.5,
    min_gap_sec: float = 15.0,
    max_frames: int = 80,
    force: bool = False,
):
    stem = os.path.splitext(video_name)[0]
    video_path = os.path.join(BASE_DIR, video_name)
    out_dir = os.path.join(FRAMES_ROOT, stem)
    manifest_path = os.path.join(out_dir, "manifest.json")

    if not force and os.path.exists(manifest_path):
        with get_conn() as conn:
            row = conn.execute("SELECT frames_extracted FROM videos WHERE video_name=?", (video_name,)).fetchone()
        if row and row[0] == 1:
            print(f"[{video_name}] Frames already extracted, skipping.")
            return

    with get_conn() as conn:
        row = conn.execute("SELECT duration_sec, fps FROM videos WHERE video_name=?", (video_name,)).fetchone()
    duration_sec = float(row[0]) if row else 3600.0
    fps_str = row[1] if row else "60/1"
    try:
        num, den = fps_str.split("/")
        fps_val = float(num) / float(den)
    except Exception:
        fps_val = 60.0

    os.makedirs(out_dir, exist_ok=True)
    log_stage(video_name, "frames", "started", f"interval={interval_sec}s, scene_thresh={scene_thresh}, max_frames={max_frames}")
    t0 = time.time()

    scanned = scan_video_changes(video_path, duration_sec, fps_scan=0.25)
    triggers = load_transcript_triggers(stem)

    # Index triggers into a lookup by 4-second buckets
    selected = []
    last_saved_arr = None
    last_saved_t = -9999.0

    # First pass: collect candidate timestamps with scores
    candidates = []
    for i, (t, arr) in enumerate(scanned):
        if i == 0:
            diff_prev = 999.0
        else:
            diff_prev = float(np.mean(np.abs(arr.astype(np.int16) - scanned[i - 1][1].astype(np.int16))))

        # Find nearest transcript trigger within +/- 4 seconds
        near_trigs = [tr for tr in triggers if abs(tr["time"] - t) <= 4.0]
        reasons = []
        if i == 0:
            reasons.append("lecture_start")
        if diff_prev >= scene_thresh:
            reasons.append(f"scene_change(diff={diff_prev:.1f})")
        if near_trigs:
            kws = sorted(set(k for tr in near_trigs for k in tr["keywords"]))
            reasons.append(f"transcript_trigger:{','.join(kws[:4])}")
        if t - last_saved_t >= interval_sec:
            reasons.append("periodic_interval")

        if not reasons:
            continue

        # Check deduplication against last saved frame
        if last_saved_arr is not None:
            diff_saved = float(np.mean(np.abs(arr.astype(np.int16) - last_saved_arr.astype(np.int16))))
            if t - last_saved_t < min_gap_sec:
                continue
            if diff_saved < dedup_thresh and "lecture_start" not in reasons:
                continue
        else:
            diff_saved = 999.0

        priority = (
            (3 if diff_prev >= scene_thresh else 0)
            + (2 if near_trigs else 0)
            + (1 if "periodic_interval" in reasons else 0)
        )
        ctx = near_trigs[0]["text"] if near_trigs else ""
        candidates.append({
            "t": t,
            "arr": arr,
            "reasons": reasons,
            "priority": priority,
            "diff_saved": diff_saved,
            "transcript_context": ctx,
        })
        last_saved_arr = arr
        last_saved_t = t

    # If too many frames, downsample lower-priority frames while keeping highest-priority & evenly spaced ones
    if len(candidates) > max_frames:
        # Always keep first, last, and highest-priority frames up to max_frames
        candidates_sorted = sorted(candidates, key=lambda c: (-c["priority"], -c["diff_saved"]))
        kept = sorted(candidates_sorted[:max_frames], key=lambda c: c["t"])
        selected = kept
    else:
        selected = candidates

    # Extract full-res JPEGs
    manifest = {
        "video": video_name,
        "duration_sec": duration_sec,
        "fps": fps_val,
        "total_candidates": len(candidates),
        "extracted_count": len(selected),
        "frames": [],
    }
    for idx, item in enumerate(selected, 1):
        t = item["t"]
        frame_num = int(round(t * fps_val))
        fname = f"frame_{idx:03d}_{fmt_hms(t).replace(':', '-')}.jpg"
        out_path = os.path.join(out_dir, fname)
        extract_single_frame(video_path, t, out_path)
        manifest["frames"].append({
            "index": idx,
            "video": video_name,
            "filename": fname,
            "path": out_path,
            "timestamp_sec": round(t, 2),
            "timestamp_hms": fmt_hms(t),
            "frame_number": frame_num,
            "reasons": item["reasons"],
            "transcript_context": item["transcript_context"],
        })

    with open(manifest_path, "w", encoding="utf-8") as mf:
        json.dump(manifest, mf, indent=2, ensure_ascii=False)

    dt = time.time() - t0
    update_video(
        video_name,
        frames_extracted=1,
        frames_count=len(selected),
        status="Frames Extracted",
        last_error=None,
    )
    log_stage(video_name, "frames", "completed", f"extracted={len(selected)} frames (from {len(candidates)} candidates) in {dt:.2f}s")
    print(f"[{video_name}] Extracted {len(selected)} frames in {dt:.2f}s -> {out_dir}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True)
    parser.add_argument("--interval-sec", type=float, default=180.0)
    parser.add_argument("--scene-thresh", type=float, default=10.0)
    parser.add_argument("--dedup-thresh", type=float, default=3.5)
    parser.add_argument("--min-gap-sec", type=float, default=15.0)
    parser.add_argument("--max-frames", type=int, default=60)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    try:
        process_frames(
            args.video,
            interval_sec=args.interval_sec,
            scene_thresh=args.scene_thresh,
            dedup_thresh=args.dedup_thresh,
            min_gap_sec=args.min_gap_sec,
            max_frames=args.max_frames,
            force=args.force,
        )
    except Exception as e:
        log_stage(args.video, "frames", "failed", str(e))
        update_video(args.video, status="Failed", last_error=str(e)[:500])
        raise


if __name__ == "__main__":
    main()
