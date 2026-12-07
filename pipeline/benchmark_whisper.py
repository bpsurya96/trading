import gc
import os
import subprocess
import time
from faster_whisper import WhisperModel

VIDEO_PATH = "/home/bpsurya96/projects/Option_trading/lecture_videos/session_5_POB.mp4"
AUDIO_DIR = "/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/audio"
FULL_WAV = os.path.join(AUDIO_DIR, "session_5_POB.wav")
CLIP_WAV = os.path.join(AUDIO_DIR, "_bench_clip_3m.wav")

os.makedirs(AUDIO_DIR, exist_ok=True)

if not os.path.exists(FULL_WAV):
    t0 = time.time()
    subprocess.run(
        ["ffmpeg", "-y", "-i", VIDEO_PATH, "-vn", "-acodec", "pcm_s16le", "-ar", "16000", "-ac", "1", FULL_WAV],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"Extracted full audio {FULL_WAV} in {time.time() - t0:.2f}s ({os.path.getsize(FULL_WAV)/1e6:.1f} MB)")

# Extract 3-minute slice (00:10:00 to 00:13:00) for benchmarking
subprocess.run(
    ["ffmpeg", "-y", "-ss", "600", "-t", "180", "-i", FULL_WAV, "-c", "copy", CLIP_WAV],
    check=True,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
)

configs = [
    ("small", "cuda", "float16"),
    ("medium", "cuda", "int8_float16"),
    ("medium", "cuda", "float16"),
    ("large-v3", "cuda", "int8_float16"),
]

for model_name, device, compute_type in configs:
    print(f"\n=== BENCHMARK: {model_name} | {device} | {compute_type} ===")
    try:
        t_load0 = time.time()
        model = WhisperModel(model_name, device=device, compute_type=compute_type)
        t_load = time.time() - t_load0

        t_tr0 = time.time()
        segments, info = model.transcribe(
            CLIP_WAV,
            beam_size=5,
            vad_filter=True,
            vad_parameters=dict(min_silence_duration_ms=500),
        )
        segs = list(segments)
        t_tr = time.time() - t_tr0

        vram = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=memory.used,memory.total", "--format=csv,noheader,nounits"]
        ).decode().strip()
        print(
            f"lang={info.language} (prob={info.language_probability:.3f}) | "
            f"load={t_load:.2f}s | transcribe_3m={t_tr:.2f}s (RTF={t_tr/180:.3f}x, est_90m={t_tr/180*5400/60:.1f}min) | "
            f"segs={len(segs)} | VRAM={vram}"
        )
        for s in segs[:4]:
            print(f"  [{s.start:6.2f} -> {s.end:6.2f}] {s.text.strip()}")

        del model
        gc.collect()
    except Exception as e:
        print(f"FAILED: {e}")

if os.path.exists(CLIP_WAV):
    os.remove(CLIP_WAV)
