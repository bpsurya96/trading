# Pipeline Validation & Coverage Report

**Generated:** Final Stage Verification | **Project:** Trading Strategy Lecture Analysis (`lecture_videos/`)

---

## 1. Environment & Tooling Verification

- **OS & Hardware:** Windows 11 host (16 GB RAM, Intel Core i7-13650HX, 20 logical CPUs) + WSL2 Ubuntu-24.04 (`7.6 GiB` RAM, `2.0 GiB` swap, `880 GB` free disk).
- **GPU & CUDA:** NVIDIA GeForce RTX 4050 Laptop GPU (`6,141 MiB` VRAM), Driver `620.85.01`, CUDA `13.5` active inside WSL (`/usr/lib/wsl/lib/libcuda.so.1`).
- **Software Stack:** Python `3.12.3`, FFmpeg `6.1.1`, `faster-whisper==1.2.1` (`ctranslate2==4.9.2` CUDA), Ollama `0.40.17` (`qwen2.5vl:7b` local vision model).

---

## 2. Whisper Model Benchmark & Configuration Choice

Benchmarked on a 3-minute slice (`180s`) of `session_5_POB.mp4`:
- `small | cuda | float16`: `4.96s`, `1,053 MiB` VRAM — fastest, but mis-transcribed trading domain terminology.
- **`medium | cuda | int8_float16` (Selected):** `9.38s` (`0.052x` RTF), `1,373 MiB` VRAM — best balance of Indian-English technical term accuracy and speed.
- `medium | cuda | float16`: `8.45s`, `2,333 MiB` VRAM — higher VRAM with same accuracy.
- `large-v3 | cuda | int8_float16`: `38.06s` (`0.211x` RTF), `2,333 MiB` VRAM — `4×` slower and more prone to accent hallucinations.
- **Audio Settings:** 16 kHz mono WAV streamed in 600s silence-aligned chunks, VAD (`min_silence_duration_ms=500`), incremental `.txt`/`.srt`/`.json` output.

---

## 3. Per-Video Processing Completeness & Quality Audit

*Verified directly against `lecture_videos/analysis/checkpoints/pipeline_state.db` and `pipeline/audit_transcripts.py`.*

| # | Video File | Duration | Language Audit | Tr. Time | Frames Extracted | VLM Analyzed | Individual Report | DB Status |
|---|------------|----------|----------------|----------|------------------|--------------|-------------------|-----------|
| 1 | `Session_2.mp4` | `85.5m` | English (verified; chunk 6 fixed; 6 non-ASCII ellip./Tamil lines) | `664.4s` | 60 | 18 | [LECTURE_02_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/individual_video_analysis/LECTURE_02_ANALYSIS.md) | **Validated** |
| 2 | `session_4.mp4` | `135.8m` | `en`-forced chunks (tag `te 0.51`; 7 `…` ellipsis lines) | `439.6s` | 60 | 18 | [LECTURE_04_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/individual_video_analysis/LECTURE_04_ANALYSIS.md) | **Validated** |
| 3 | `session_5_POB.mp4` | `88.7m` | English (`0.97`; `0` non-ASCII) | `279.5s` | 60 | 20 (pilot) | [LECTURE_05_POB_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/individual_video_analysis/LECTURE_05_POB_ANALYSIS.md) | **Validated** |
| 4 | `Session_6_1hr_TPS.mp4` | `84.3m` | English (verified; chunk 0 fixed; 2 `…` lines) | `350.2s` | 60 | 18 | [LECTURE_06_TPS_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/individual_video_analysis/LECTURE_06_TPS_ANALYSIS.md) | **Validated** |
| 5 | `session_7_FOREX.mp4` | `197.2m` | English (`0.93`; `0` non-ASCII) | `723.4s` | 60 | 18 | [LECTURE_07_FOREX_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/individual_video_analysis/LECTURE_07_FOREX_ANALYSIS.md) | **Validated** |
| 6 | `session_8_FOREX.mp4` | `187.8m` | English (`0.91`; `0` non-ASCII) | `660.3s` | 60 | 18 | [LECTURE_08_FOREX_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/individual_video_analysis/LECTURE_08_FOREX_ANALYSIS.md) | **Validated** |
| 7 | `Session_9_options_part1.mp4` | `106.2m` | English (verified; chunks 4 & 6 fixed; 3 Hindi lines @ `5770–5785s` + un-transcribed `5m20s`/`2m14s` gap) | `872.2s` | 60 | 18 | [LECTURE_09_PART1_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/individual_video_analysis/LECTURE_09_PART1_ANALYSIS.md) | **Validated** |
| 8 | `session_9_option_part2.mp4` | `114.5m` | English (verified; chunks 2 & 11 fixed; 1 `…` line) | `514.3s` | 60 | 18 | [LECTURE_09_PART2_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/individual_video_analysis/LECTURE_09_PART2_ANALYSIS.md) | **Validated** |
| 9 | `session_10_Astro.mp4` | `90.3m` | English (`0.62`; `0` non-ASCII) | `281.3s` | 60 | 18 | [LECTURE_10_ASTRO_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/individual_video_analysis/LECTURE_10_ASTRO_ANALYSIS.md) | **Validated** |
| 10 | `Session_11_Combo.mp4` | `48.4m` | English (`0.91`; `0` non-ASCII) | `169.2s` | 60 | 18 | [LECTURE_11_COMBO_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/individual_video_analysis/LECTURE_11_COMBO_ANALYSIS.md) | **Validated** |
| **Total** | **10 Videos (`11.09 GB`)** | **`18.98h` (`1,138.7m`)** | **16,496 total transcript segments** | **`4,954.4s`** | **600 (`manifest.json`)** | **182 VLM** | **10 / 10 Complete** | **10 / 10 Validated** |

---

## 4. Visual Verification & Frame Integrity Check

- **VLM Limitations Identified & Corrected:** Automated `qwen2.5vl:7b` captions occasionally hallucinated chart labels (e.g., mistaking TradingView's top-left paper-order Bid/Ask price in `Session_11` `frame_021` for Buy/Sell indicator signals, or omitting fine yellow cyclic lines). Key calculator, Excel, Pine Script, slide, and level screenshots across Sessions 2, 4, 5, 6, 7, 8, 9p1, 9p2, 10, and 11 were **directly inspected at full 1080p** to verify exact numbers.
- **Deliverables Preserving Original Files:** Zero original `.mp4`, `.xlsx`, `.png`, or script files inside `lecture_videos/` were renamed, moved, overwritten, or deleted. All `.txt`, `.srt`, `.json`, `.jpg`, `_visual.md`, and analysis reports live cleanly under `lecture_videos/analysis/`.
