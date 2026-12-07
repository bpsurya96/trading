import base64
import json
import subprocess
import time
import requests

IMG_PATH = "/home/bpsurya96/projects/Option_trading/lecture_videos/POB_Slide/POB_4.png"

with open(IMG_PATH, "rb") as f:
    b64 = base64.b64encode(f.read()).decode("utf-8")

t0 = time.time()
resp = requests.post(
    "http://127.0.0.1:11434/api/chat",
    json={
        "model": "qwen2.5vl:7b",
        "messages": [
            {
                "role": "user",
                "content": (
                    "Analyze this trading lecture image concisely. Extract: "
                    "1) Visible title/topic, 2) Chart timeframe(s), 3) Indicators & settings, "
                    "4) Support/resistance or price levels shown, 5) Entry/exit/SL/target rules shown."
                ),
                "images": [b64],
            }
        ],
        "stream": False,
        "options": {"temperature": 0.1, "num_ctx": 4096},
    },
    timeout=180,
)
resp.raise_for_status()
dt = time.time() - t0
data = resp.json()
print(f"Time: {dt:.2f}s")
vram = subprocess.check_output(
    ["nvidia-smi", "--query-gpu=memory.used,memory.total", "--format=csv,noheader,nounits"]
).decode().strip()
print(f"VRAM after inference: {vram}")
print("Response:\n" + data["message"]["content"])
