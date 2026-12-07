import os
import sqlite3
from datetime import datetime, timezone

BASE_DIR = "/home/bpsurya96/projects/Option_trading/lecture_videos"
ANALYSIS_DIR = os.path.join(BASE_DIR, "analysis")
DB_PATH = os.path.join(ANALYSIS_DIR, "checkpoints", "pipeline_state.db")


def get_conn():
    return sqlite3.connect(DB_PATH, timeout=30)


def log_stage(video_name: str, stage: str, status: str, message: str = ""):
    now = datetime.now(timezone.utc).isoformat()
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO stage_logs (video_name, stage, status, message, created_at) VALUES (?, ?, ?, ?, ?)",
            (video_name, stage, status, message, now),
        )
        conn.commit()
    log_dir = os.path.join(ANALYSIS_DIR, "logs")
    os.makedirs(log_dir, exist_ok=True)
    stem = os.path.splitext(video_name)[0]
    with open(os.path.join(log_dir, f"{stem}.log"), "a", encoding="utf-8") as lf:
        lf.write(f"[{now}] [{stage}] [{status}] {message}\n")


def update_video(video_name: str, **fields):
    if not fields:
        return
    fields["updated_at"] = datetime.now(timezone.utc).isoformat()
    cols = ", ".join(f"{k}=?" for k in fields.keys())
    vals = list(fields.values()) + [video_name]
    with get_conn() as conn:
        conn.execute(f"UPDATE videos SET {cols} WHERE video_name=?", vals)
        conn.commit()
    refresh_processing_status()


def fmt_hms(seconds: float) -> str:
    s = int(round(seconds or 0))
    h, rem = divmod(s, 3600)
    m, sec = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{sec:02d}"


def refresh_processing_status():
    with get_conn() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM videos ORDER BY video_name").fetchall()

    # Natural sort by video_name
    import re
    rows = sorted(
        rows,
        key=lambda r: [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", r["video_name"].lower())],
    )
    now = datetime.now(timezone.utc).isoformat()
    status_path = os.path.join(BASE_DIR, "PROCESSING_STATUS.md")
    with open(status_path, "w", encoding="utf-8") as sf:
        sf.write("# Lecture Video Processing Status\n\n")
        sf.write(f"**Last Updated:** {now}\n\n")
        sf.write("| # | Video | Duration | Status | Metadata | Audio | Transcript | Frames | Visual | Strategy | Validated | Error |\n")
        sf.write("|---|-------|----------|--------|----------|-------|------------|--------|--------|----------|-----------|-------|\n")
        for idx, r in enumerate(rows, 1):
            yn = lambda v: "Yes" if v else "No"
            err = (r["last_error"] or "").replace("\n", " ")[:60]
            sf.write(
                f"| {idx} | `{r['video_name']}` | {fmt_hms(r['duration_sec'])} | {r['status']} | "
                f"{yn(r['metadata_completed'])} | {yn(r['audio_extracted'])} | "
                f"{yn(r['transcription_completed'])} | {yn(r['frames_extracted'])} ({r['frames_count'] or 0}) | "
                f"{yn(r['visual_analysis_completed'])} | {yn(r['strategy_analysis_completed'])} | "
                f"{yn(r['validated'])} | {err} |\n"
            )
