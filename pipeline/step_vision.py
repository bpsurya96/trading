import argparse
import base64
import io
import json
import os
import sys
import time
from PIL import Image
import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from db_utils import ANALYSIS_DIR, get_conn, log_stage, update_video

FRAMES_ROOT = os.path.join(ANALYSIS_DIR, "extracted_frames")
VISUAL_DIR = os.path.join(ANALYSIS_DIR, "visual_analysis")

VISION_PROMPT = """Analyze ONLY what is visually visible in this trading lecture screenshot. Do NOT guess or invent unseen details; if unclear, say "Not visible".
1. Screen Type: (TradingView chart / Calculator / Excel / Slide / Option chain / Pine Script / Video call / Other)
2. Instrument & Timeframe: (Exact ticker and timeframe label in top-left of chart if visible)
3. Indicators & Settings: (Visible indicator names/parameters in legend)
4. Key Price Levels / Drawings / SL / Targets: (Visible numbers, horizontal lines, boxes, labels)
5. Trade Setup / Pattern / On-Screen Text: (Buy/Sell signals, arrows, annotations, or slide/table text)"""


def encode_resized_jpeg(path: str, max_width: int = 1280) -> str:
    with Image.open(path) as img:
        w, h = img.size
        if w > max_width:
            new_h = int(round(h * (max_width / float(w))))
            img = img.resize((max_width, new_h), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        img.convert("RGB").save(buf, format="JPEG", quality=85)
        return base64.b64encode(buf.getvalue()).decode("utf-8")


def unload_ollama_model(model: str):
    try:
        requests.post(
            "http://127.0.0.1:11434/api/chat",
            json={"model": model, "messages": [], "keep_alive": 0},
            timeout=15,
        )
    except Exception:
        pass


def select_representative_subset(frames: list[dict], max_analyze: int) -> list[dict]:
    if max_analyze <= 0 or len(frames) <= max_analyze:
        return frames
    scored = []
    for f in frames:
        reasons = " ".join(f.get("reasons", []))
        score = (3 if "transcript_trigger" in reasons else 0) + (2 if "scene_change" in reasons else 0) + (1 if "lecture_start" in reasons else 0)
        scored.append((score, f["index"], f))
    buckets = [[] for _ in range(max_analyze)]
    n = len(frames)
    for i, item in enumerate(scored):
        b = min(max_analyze - 1, int(i * max_analyze / n))
        buckets[b].append(item)
    chosen = []
    for b in buckets:
        if b:
            best = max(b, key=lambda x: (x[0], -x[1]))
            chosen.append(best[2])
    return sorted(chosen, key=lambda x: x["timestamp_sec"])


def analyze_video_frames(
    video_name: str,
    model: str = "qwen2.5vl:7b",
    max_width: int = 1280,
    max_analyze: int = 18,
    force: bool = False,
):
    os.makedirs(VISUAL_DIR, exist_ok=True)
    stem = os.path.splitext(video_name)[0]
    manifest_path = os.path.join(FRAMES_ROOT, stem, "manifest.json")
    if not os.path.exists(manifest_path):
        raise FileNotFoundError(f"Frame manifest missing: {manifest_path}")

    out_json = os.path.join(VISUAL_DIR, f"{stem}_visual.json")
    out_md = os.path.join(VISUAL_DIR, f"{stem}_visual.md")
    partial_jsonl = os.path.join(VISUAL_DIR, f"{stem}_visual_partial.jsonl")

    if not force and os.path.exists(out_json) and os.path.exists(out_md):
        with get_conn() as conn:
            row = conn.execute("SELECT visual_analysis_completed FROM videos WHERE video_name=?", (video_name,)).fetchone()
        if row and row[0] == 1:
            print(f"[{video_name}] Visual analysis already completed, skipping.")
            return

    with open(manifest_path, "r", encoding="utf-8") as mf:
        manifest = json.load(mf)
    all_frames = manifest.get("frames", [])
    frames = select_representative_subset(all_frames, max_analyze)

    done_map = {}
    if not force and os.path.exists(partial_jsonl):
        with open(partial_jsonl, "r", encoding="utf-8") as pf:
            for line in pf:
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                done_map[rec["filename"]] = rec

    log_stage(video_name, "visual", "started", f"model={model}, total_frames={len(all_frames)}, selected={len(frames)}, max_width={max_width}")
    t0 = time.time()
    mode = "w" if force or not os.path.exists(partial_jsonl) else "a"

    try:
        with open(partial_jsonl, mode, encoding="utf-8") as pf:
            for idx, fr in enumerate(frames, 1):
                fname = fr["filename"]
                if fname in done_map:
                    continue

                b64 = encode_resized_jpeg(fr["path"], max_width=max_width)
                ctx = fr.get("transcript_context", "")

                t_fr = time.time()
                resp = requests.post(
                    "http://127.0.0.1:11434/api/chat",
                    json={
                        "model": model,
                        "messages": [{"role": "user", "content": VISION_PROMPT, "images": [b64]}],
                        "stream": False,
                        "keep_alive": "5m",
                        "options": {"temperature": 0.1, "num_ctx": 1536, "num_predict": 300},
                    },
                    timeout=180,
                )
                resp.raise_for_status()
                analysis_text = resp.json()["message"]["content"].strip()
                dt_fr = time.time() - t_fr

                rec = {
                    "index": fr["index"],
                    "filename": fname,
                    "timestamp_sec": fr["timestamp_sec"],
                    "timestamp_hms": fr["timestamp_hms"],
                    "frame_number": fr["frame_number"],
                    "reasons": fr["reasons"],
                    "transcript_context": ctx,
                    "model": model,
                    "inference_sec": round(dt_fr, 2),
                    "analysis": analysis_text,
                }
                done_map[fname] = rec
                pf.write(json.dumps(rec, ensure_ascii=False) + "\n")
                pf.flush()
                print(f"[{video_name}] Visual {idx}/{len(frames)} ({fname} @ {fr['timestamp_hms']}) in {dt_fr:.1f}s")
    finally:
        unload_ollama_model(model)

    results = sorted(done_map.values(), key=lambda r: r["timestamp_sec"])
    with open(out_json, "w", encoding="utf-8") as jf:
        json.dump(
            {
                "video": video_name,
                "model": model,
                "total_extracted_frames": len(all_frames),
                "frames_analyzed": len(results),
                "frames": results,
            },
            jf,
            indent=2,
            ensure_ascii=False,
        )

    with open(out_md, "w", encoding="utf-8") as mf:
        mf.write(f"# Visual Frame Analysis: {video_name}\n\n")
        mf.write(f"**Vision Model:** `{model}` | **Extracted Frames:** {len(all_frames)} | **Frames Analyzed:** {len(results)}\n\n")
        for r in results:
            mf.write(f"## Frame {r['index']} — `{r['timestamp_hms']}` (`{r['filename']}`)\n")
            mf.write(f"- **Extraction Reason:** {', '.join(r['reasons'])}\n")
            if r["transcript_context"]:
                mf.write(f"- **Spoken Context:** \"{r['transcript_context']}\"\n")
            mf.write(f"\n{r['analysis']}\n\n---\n\n")

    elapsed = time.time() - t0
    update_video(video_name, visual_analysis_completed=1, status="Visual Analysis Completed", last_error=None)
    log_stage(video_name, "visual", "completed", f"analyzed={len(results)} frames in {elapsed:.1f}s")
    print(f"[{video_name}] Completed visual analysis ({len(results)} frames) in {elapsed:.1f}s")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True)
    parser.add_argument("--model", default="qwen2.5vl:7b")
    parser.add_argument("--max-width", type=int, default=1280)
    parser.add_argument("--max-analyze", type=int, default=18)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    try:
        analyze_video_frames(
            args.video,
            model=args.model,
            max_width=args.max_width,
            max_analyze=args.max_analyze,
            force=args.force,
        )
    except Exception as e:
        log_stage(args.video, "visual", "failed", str(e))
        update_video(args.video, status="Failed", last_error=str(e)[:500])
        raise


if __name__ == "__main__":
    main()
