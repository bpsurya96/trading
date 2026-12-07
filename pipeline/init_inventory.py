import glob
import json
import os
import sqlite3
import subprocess
from datetime import datetime, timezone

BASE_DIR = "/home/bpsurya96/projects/Option_trading/lecture_videos"
ANALYSIS_DIR = os.path.join(BASE_DIR, "analysis")

SUBDIRS = [
    "inventory",
    "audio",
    "transcripts",
    "extracted_frames",
    "visual_analysis",
    "individual_video_analysis",
    "strategies",
    "concepts",
    "quality",
    "checkpoints",
    "logs",
]

for sd in SUBDIRS:
    os.makedirs(os.path.join(ANALYSIS_DIR, sd), exist_ok=True)

DB_PATH = os.path.join(ANALYSIS_DIR, "checkpoints", "pipeline_state.db")


def fmt_hms(seconds: float) -> str:
    s = int(round(seconds))
    h, rem = divmod(s, 3600)
    m, sec = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{sec:02d}"


def natural_sort_key(filename: str):
    import re
    parts = re.split(r"(\d+)", filename.lower())
    return [int(p) if p.isdigit() else p for p in parts]


def init_db(conn: sqlite3.Connection):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS videos (
            video_name TEXT PRIMARY KEY,
            video_path TEXT NOT NULL,
            stem TEXT NOT NULL,
            size_bytes INTEGER,
            duration_sec REAL,
            width INTEGER,
            height INTEGER,
            fps TEXT,
            video_codec TEXT,
            audio_codec TEXT,
            audio_sample_rate TEXT,
            audio_channels INTEGER,
            container_language TEXT,
            detected_language TEXT,
            status TEXT DEFAULT 'Pending',
            metadata_completed INTEGER DEFAULT 0,
            audio_extracted INTEGER DEFAULT 0,
            transcription_completed INTEGER DEFAULT 0,
            frames_extracted INTEGER DEFAULT 0,
            visual_analysis_completed INTEGER DEFAULT 0,
            strategy_analysis_completed INTEGER DEFAULT 0,
            validated INTEGER DEFAULT 0,
            whisper_model TEXT,
            compute_type TEXT,
            transcription_time_sec REAL,
            frames_count INTEGER DEFAULT 0,
            last_error TEXT,
            updated_at TEXT
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS stage_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_name TEXT,
            stage TEXT,
            status TEXT,
            message TEXT,
            created_at TEXT
        )
    """)
    conn.commit()


def main():
    mp4_files = sorted(
        glob.glob(os.path.join(BASE_DIR, "*.mp4")),
        key=lambda p: natural_sort_key(os.path.basename(p)),
    )

    conn = sqlite3.connect(DB_PATH)
    init_db(conn)
    now = datetime.now(timezone.utc).isoformat()

    inventory_rows = []
    total_size = 0
    total_dur = 0.0

    for idx, fpath in enumerate(mp4_files, 1):
        fname = os.path.basename(fpath)
        stem = os.path.splitext(fname)[0]
        out = subprocess.check_output(
            ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", fpath]
        )
        meta = json.loads(out)
        fmt = meta.get("format", {})
        dur = float(fmt.get("duration", 0.0))
        size = int(fmt.get("size", os.path.getsize(fpath)))
        total_size += size
        total_dur += dur

        v_streams = [s for s in meta.get("streams", []) if s.get("codec_type") == "video"]
        a_streams = [s for s in meta.get("streams", []) if s.get("codec_type") == "audio"]
        v = v_streams[0] if v_streams else {}
        a = a_streams[0] if a_streams else {}

        width = int(v.get("width", 0))
        height = int(v.get("height", 0))
        fps = v.get("r_frame_rate", "unknown")
        v_codec = v.get("codec_name", "unknown")
        a_codec = a.get("codec_name", "none")
        a_sr = str(a.get("sample_rate", "unknown"))
        a_ch = int(a.get("channels", 0))
        lang = a.get("tags", {}).get("language", "und")

        # Save per-video raw ffprobe JSON in checkpoints
        meta_json_path = os.path.join(ANALYSIS_DIR, "checkpoints", f"{stem}_ffprobe.json")
        with open(meta_json_path, "w", encoding="utf-8") as mf:
            json.dump(meta, mf, indent=2)

        conn.execute(
            """
            INSERT INTO videos (
                video_name, video_path, stem, size_bytes, duration_sec,
                width, height, fps, video_codec, audio_codec,
                audio_sample_rate, audio_channels, container_language,
                status, metadata_completed, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Metadata Completed', 1, ?)
            ON CONFLICT(video_name) DO UPDATE SET
                size_bytes=excluded.size_bytes,
                duration_sec=excluded.duration_sec,
                width=excluded.width,
                height=excluded.height,
                fps=excluded.fps,
                video_codec=excluded.video_codec,
                audio_codec=excluded.audio_codec,
                audio_sample_rate=excluded.audio_sample_rate,
                audio_channels=excluded.audio_channels,
                container_language=excluded.container_language,
                metadata_completed=1,
                updated_at=excluded.updated_at
            """,
            (
                fname, fpath, stem, size, dur,
                width, height, fps, v_codec, a_codec,
                a_sr, a_ch, lang, now,
            ),
        )
        conn.execute(
            "INSERT INTO stage_logs (video_name, stage, status, message, created_at) VALUES (?, ?, ?, ?, ?)",
            (fname, "metadata", "completed", f"duration={dur:.2f}s, size={size}", now),
        )

        inventory_rows.append({
            "idx": idx,
            "name": fname,
            "stem": stem,
            "size_gb": size / 1e9,
            "size_mb": size / (1024 * 1024),
            "dur_sec": dur,
            "dur_hms": fmt_hms(dur),
            "dur_min": dur / 60.0,
            "res": f"{width}x{height}",
            "fps": fps,
            "v_codec": v_codec,
            "a_codec": f"{a_codec} ({a_sr}Hz, {a_ch}ch)",
            "lang": lang,
        })

    conn.commit()
    conn.close()

    # Collect non-video supporting files
    supporting = []
    for root, dirs, files in os.walk(BASE_DIR):
        if "analysis" in root.split(os.sep):
            continue
        for f in sorted(files):
            if f.endswith(".mp4") or f.endswith(":Zone.Identifier"):
                continue
            full = os.path.join(root, f)
            rel = os.path.relpath(full, BASE_DIR)
            sz = os.path.getsize(full)
            ext = os.path.splitext(f)[1] or "(no ext)"
            supporting.append((rel, ext, sz))
    supporting.sort()

    inv_path = os.path.join(ANALYSIS_DIR, "inventory", "VIDEO_INVENTORY.md")
    with open(inv_path, "w", encoding="utf-8") as out:
        out.write("# Lecture Videos & Supporting Materials Inventory\n\n")
        out.write(f"**Generated:** {now}\n")
        out.write(f"**Source Directory:** `{BASE_DIR}` (original files left untouched in place)\n\n")
        out.write("## Summary\n\n")
        out.write(f"- **Total Video Files:** {len(inventory_rows)}\n")
        out.write(f"- **Total Video Size:** {total_size / 1e9:.2f} GB ({total_size / (1024**3):.2f} GiB)\n")
        out.write(f"- **Total Video Duration:** {fmt_hms(total_dur)} ({total_dur / 3600:.2f} hours / {total_dur / 60:.1f} minutes)\n")
        out.write(f"- **Supporting Files Discovered:** {len(supporting)} (images, slides, Excel workbooks, Pine Script files)\n")
        out.write("- **Missing Session Numbers Observed:** `Session 1` and `Session 3` are not present in the directory.\n\n")

        out.write("## Video Files\n\n")
        out.write("| # | Filename | Size (GB) | Duration (HH:MM:SS) | Minutes | Resolution | FPS | Video Codec | Audio Codec | Container Lang |\n")
        out.write("|---|----------|-----------|---------------------|---------|------------|-----|-------------|-------------|----------------|\n")
        for r in inventory_rows:
            out.write(
                f"| {r['idx']} | `{r['name']}` | {r['size_gb']:.2f} | {r['dur_hms']} | {r['dur_min']:.1f} | {r['res']} | {r['fps']} | {r['v_codec']} | {r['a_codec']} | `{r['lang']}` (to be auto-detected) |\n"
            )

        out.write("\n## Supporting Documents, Slides, Scripts & Workbooks\n\n")
        out.write("| # | Relative Path | Type | Size (bytes) | Notes |\n")
        out.write("|---|---------------|------|--------------|-------|\n")
        notes_map = {
            "POB_Slide/POB_1.png": "Jackpot Trade Using PoB: Rejection Strategy (15-sec timeframe)",
            "POB_Slide/POB_2.png": "Purity of Breakout (PoB) - Intraday Strategy using Daily PoB",
            "POB_Slide/POB_3.png": "Monthly Trade Strategy using PoB (First 1-hr or 1st day candle)",
            "POB_Slide/POB_4.png": "Intraday Trading using PoB (5/15m range, 3m retest entry, min 3 lots)",
            "POB_Slide/POB_5.png": "Swing Trading with PoB using Zig Zag (50:50 or 25:25 deviation)",
            "POB_Slide/POB_6.png": "Timing Candle with PoB (5 min timing candle, no trades after 3:15 PM)",
            "TPS_Slide/TPS_1.png": "How to Trade the TPS Candle (S/R candle vs Timing candle, option strike selection)",
            "TPS_Slide/TPS_2.png": "Marking 1-Hour TPS Candle & Levels (Time Price Square, Zig Zag ++ 50/50)",
            "TPS_Slide/TPS_3.png": "Identifying TPS Candle (Next Month) Strategy (Zig Zag ++ 50/50, 25/25, 10/10; Fake Buy/Sell/Magical)",
            "stock_trade.png": "TradingView watchlist screenshot (NIFTY, BANKNIFTY, SENSEX, NSE F&O stocks)",
            "trend_change.png": "Trend Change Date (TCD) Intraday Strategy (Open=High / Open=Low, first 5m & 15m candle)",
            "VOLATALITY CALCULATOR FOR BATCH STUDENTS.xlsx": "VIX daily range calculator, strike price selection (ATM/Medium/Hero Zero), Monthly & Intraday Square/Cube, Degree Gann",
            "ONM & DECIDER FOR AUG 2026.xlsx": "Stock-level ONM & Decider levels, time-based probability list for Aug 2026",
            "intraday timing cabdle for members.xlsx": "Digit-sum intraday timing candle calculator, cyclic dates, Gann Square of 9 link",
            "pob_trading_view_Scriipts": "TradingView Pine Script v5: Targets & Decider Calculator (0.146 ONM, 0.236 Decider/SL, T1-T8)",
            "range_calc_scripts": "TradingView Pine Script v5: Monthly Expected Move & Targets (VIX-based EM & targets)",
        }
        for i, (rel, ext, sz) in enumerate(supporting, 1):
            rel_norm = rel.replace("\\", "/")
            note = notes_map.get(rel_norm, "Supporting material")
            out.write(f"| {i} | `{rel_norm}` | `{ext}` | {sz:,} | {note} |\n")

    # Initialize PROCESSING_STATUS.md
    status_path = os.path.join(BASE_DIR, "PROCESSING_STATUS.md")
    with open(status_path, "w", encoding="utf-8") as sf:
        sf.write("# Lecture Video Processing Status\n\n")
        sf.write(f"**Last Updated:** {now}\n\n")
        sf.write("| # | Video | Duration | Status | Metadata | Audio | Transcript | Frames | Visual | Strategy | Validated |\n")
        sf.write("|---|-------|----------|--------|----------|-------|------------|--------|--------|----------|-----------|\n")
        for r in inventory_rows:
            sf.write(f"| {r['idx']} | `{r['name']}` | {r['dur_hms']} | Metadata Completed | Yes | No | No | No | No | No | No |\n")

    print(f"Initialized inventory ({len(inventory_rows)} videos, {total_dur/3600:.2f}h) and SQLite DB at {DB_PATH}")


if __name__ == "__main__":
    main()
