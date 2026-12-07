import argparse
import os
import re
import sqlite3
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from db_utils import DB_PATH, refresh_processing_status


def get_ordered_videos() -> list[dict]:
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = [dict(r) for r in conn.execute("SELECT * FROM videos").fetchall()]
    return sorted(
        rows,
        key=lambda r: [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", r["video_name"].lower())],
    )


def run_step(script: str, args: list[str]):
    cmd = ["./pipeline/run_py.sh", f"pipeline/{script}"] + args
    proc = subprocess.run(cmd, cwd="/home/bpsurya96/projects/Option_trading")
    if proc.returncode != 0:
        raise RuntimeError(f"{script} failed with exit code {proc.returncode}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-vision", action="store_true")
    parser.add_argument("--max-analyze", type=int, default=20)
    parser.add_argument("--max-width", type=int, default=1024)
    parser.add_argument("--only", nargs="*", help="Optional subset of video filenames")
    args = parser.parse_args()

    videos = get_ordered_videos()
    if args.only:
        only_set = set(args.only)
        videos = [v for v in videos if v["video_name"] in only_set]

    print(f"Starting sequential pipeline for {len(videos)} videos...")
    t_all = time.time()

    for idx, v in enumerate(videos, 1):
        name = v["video_name"]
        print(f"\n==================== [{idx}/{len(videos)}] {name} ====================")
        try:
            run_step("step_transcribe.py", [
                "--video", name,
                "--model", "medium",
                "--device", "cuda",
                "--compute-type", "int8_float16",
                "--chunk-sec", "600",
            ])
            run_step("step_frames.py", [
                "--video", name,
                "--interval-sec", "180",
                "--scene-thresh", "10.0",
                "--dedup-thresh", "3.5",
                "--min-gap-sec", "15.0",
                "--max-frames", "60",
            ])
            if not args.skip_vision:
                run_step("step_vision.py", [
                    "--video", name,
                    "--model", "qwen2.5vl:7b",
                    "--max-width", str(args.max_width),
                    "--max-analyze", str(args.max_analyze),
                ])
        except Exception as e:
            print(f"ERROR on {name}: {e} (continuing to next video)")
            continue

    refresh_processing_status()
    print(f"\nAll queued videos finished in {(time.time() - t_all)/60:.1f} min.")


if __name__ == "__main__":
    main()
