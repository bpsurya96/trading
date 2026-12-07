# Lecture Analysis: `session_9_option_part2.mp4` (Session 9 Part 2 — Square, Degree Gann, 432 Multiples & Cube Numbers for Options)

**Source File:** `lecture_videos/session_9_option_part2.mp4`  
**Duration:** `01:54:33` (6,873.0s) | **Resolution:** 1920×1080 @ 60fps | **Language:** English (Chunks 2 & 11 re-decoded as `en` cleanly)  
**Transcript:** [session_9_option_part2.txt](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/transcripts/session_9_option_part2.txt)  
**Visual Analysis:** [session_9_option_part2_visual.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/visual_analysis/session_9_option_part2_visual.md)  
**Supporting Material:** [VOLATALITY CALCULATOR FOR BATCH STUDENTS.xlsx](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/VOLATALITY%20CALCULATOR%20FOR%20BATCH%20STUDENTS.xlsx)

---

## A. Lecture Overview

- **Main Topic:** Mathematical **Number-Table Option Trading** — applying **Square Numbers** (intraday, weekly, monthly), **Degree Gann** numbers (options `<= ₹144` / stocks `< ₹500–₹1,000`), **"Coma" (`₹3`) Zero-to-Hero** expiry trades, **"Five Imp Numbers" (`432`-multiples from `144`)**, and **Cube Numbers** (Index/Mutual Fund/Crypto macro levels), directly on Option premium charts.
- **Continuity:** Continues immediately from `Session_9_options_part1.mp4` (monthly positional option trading) and bridges into `session_10_Astro.mp4`.
- **Key Takeaways:**
  - Explicitly rejects traditional Option Chain OI, Greeks (Delta/Gamma/Theta), Straddles/Strangles, Volume Profile, and standard MAs in favor of fixed numerical tables (`01:02:32`, `01:14:18`, `01:31:02`).
  - **Tiered Table Selection:** Option premiums `>= ₹144` (and stocks `>= ₹3,000`) use **Square Numbers**; premiums `<= ₹144` (stocks `< ₹500–₹1,000`) use **Degree Gann**; `432`-multiples act as universal S/R; **Cube Numbers** are for macro Index/BTC bottoms & tops (`00:54:06`, `01:10:42`, `01:23:00`).
  - **Closing-Basis SL (`00:30:26`):** Do not put hard touch-SLs in the broker (except `₹0.80` on `₹3` Coma trades); exit manually on candle close beyond the 50%-midpoint SL.

---

## B. Trading Strategies Explained

### Strategy 1: Intraday Square Number Options Strategy (`intraday s & c`)
- **Source:** `session_9_option_part2.mp4` (`00:01:07–00:15:55`, `00:29:00–00:41:50`), `frame_011` (`00:14:08`)
- **Strike Selection (`00:02:53–00:04:27`):** Nearest strike to day's open (`x50` strikes allowed intraday, e.g., `24,128 -> 24,150`).
- **Setup & Entry:** Mark first `15m` (or `5m`) candle High/Low on Spot and Option. On close beyond range, enter on option chart at nearest integer square ($n^2$: `9, 16, 25, ..., 81, 100, 121, 144, 169, 196, 225...`) or on Spot retracement (`00:04:30`, `00:08:44`).
- **Exact SL Formula (`00:02:04`, `00:11:09`, `frame_011` `M10:M13`):**
  $$\text{SL} = \frac{\text{Entry Square} + \text{Square 3 steps opposite}}{2}$$
  Example: Buy at `144` ($12^2$) -> 3 steps back = `81` ($9^2$) -> `SL = (144+81)/2 = 112.5` (`~113`, candle-close basis). Short at `100` -> 3 steps up = `169` -> `SL = (100+169)/2 = 134.5` (`~135`).
- **Targets & Exit:** Next **3 consecutive square numbers** (`169, 196, 225` for long at `144`); exit 1 lot per target via limit orders (`00:08:33`, `00:40:28`); square off remaining position at **`15:15`** (`00:40:00`).

### Strategy 2: Weekly Positional Square Number Strategy
- **Source:** `session_9_option_part2.mp4` (`00:15:46–00:29:56`, `00:36:00–00:36:39`, `01:41:28–01:42:36`)
- **Strike & Expiry Rules (`00:03:28`, `00:15:46–00:18:22`):** Strictly **multiples of 100** nearest Tuesday close (`24,035 -> 24,000`). Because range calc covers Mon–Fri while expiry runs Wed–Tue, either trade next week's expiry or roll to next expiry on Wednesday at the same strike.
- **Timeframe & Cross-Check (`00:18:29–00:24:25`):** First `30m` candle. Even if Spot closes below its low, do **NOT** buy Put if the Put option hasn't closed above its own first-candle high — instead short Call on retracement below Call's low.
- **Yellow Square Levels (`monthly s & c`, multiples of 3 squared):** `9, 36, 81, 144, 225, 324, 441, 576, 729, 900, 1089, 1296...`
- **Targets & SL:** Next 3 yellow squares (e.g., `225 -> 324, 441, 576`). **Contradiction Flag:** `00:01:58` states positional SL is the previous yellow square (`144 -> 81`), whereas `00:27:19` cites `(225+144)/2` for a `225` weekly entry — **REQUIRES MANUAL VERIFICATION**.

### Strategy 3: Monthly Positional Square Number & Stock Option Strike Selection
- **Source:** `session_9_option_part2.mp4` (`00:42:05–00:54:05`), `frame_019`, `frame_048`, `VOLATALITY CALCULATOR FOR BATCH STUDENTS.xlsx` (`how to select strike prices`)
- **Setup:** High-priced stocks (`> ₹3,000`, e.g., `DIXON`) & rounded Index strikes (`100`-multiples); first `1h` candle on 1st trading day of month (`00:44:42`).
- **Strike Selection (`00:42:05–00:44:35` & Excel sheet):** Start with prior month close (e.g., `DIXON = 11,920`; Excel has `340` / `24,334`): divide `/ 2`, `/ 2` (or `/ 10` in Index/Dixon demo vs spoken `/ 5`), add/subtract from close for Medium & Hero-Zero strikes (**exact spoken `/5` vs Excel `/10` & `/2` discrepancy — REQUIRES MANUAL VERIFICATION**).
- **Targets & Extension:** 3 yellow squares (e.g., `729 -> 900, 1089, 1296`), extendable up to **9 cycles** (`729 -> 2916 = 54²`) using `Fortune Signals` (`00:49:46–00:50:55`). SL = prior yellow square (`441` for `576` entry). Sizing: `₹30,000` capital reference confirmed (`00:46:08`).

### Strategy 4: Degree Gann Strategy (Premiums `<= ₹144` / Stocks `< ₹500–₹1,000`)
- **Source:** `session_9_option_part2.mp4` (`00:54:06–01:08:28`), `frame_031` (`00:58:52`), `frame_038` (`01:12:32`)
- **Timeframes:** First `1h` candle + `15m` `Fortune Signals` confirmation (`01:01:04`, `01:04:17`).
- **Degree Gann Table (`180°, 45°, 90°, 135°` up to `145`, `frame_031`):** `1,1,1,1 | 2,3,4,5 | 6,7,8,9 | 11,13,15,17 | 19,21,23,25 | 28,31,34,37 | 40,43,46,49...`
- **Rules (`00:58:32–01:00:24`):** Stocks ~₹300–₹400 often initiate at **`15`** (`90°`).
  - **SL:** 2 positions earlier in sequence (buy `15` -> `SL = 11`; buy `17` -> `SL = 13`).
  - **Targets:** Every 2 positions forward (`15 -> 19, 23, 28`; `17 -> 21, 25, 31`). Breakout accelerates above `36`; above `144` switch back to Square table (`01:03:42`, `01:07:07`).

### Strategy 5: "Coma" (`₹3`) / Mega Zero-to-Hero Strategy
- **Source:** `session_9_option_part2.mp4` (`01:03:26–01:10:39`)
- **Concept:** Deep contrarian buy when option premium drops through `9` ("ICU") to **`₹3`** ("Coma") with `15m` `Fortune Signals` confirmation (`01:04:17`). Highest edge occurs ~once/year when **Monthly Expiry Day coincides with Month/Quarter-End** (e.g., `30 Jun` Tuesday, `01:08:28`).
- **Hard SL & Targets:** Hard SL **`₹0.80`** (`80 paise`, revised from `₹1.45`; transcript ASR garbled `"Rs.80"`, `01:05:40`); targets `9`, `23`, `29–33`, `36` or `FS` trail (`01:06:10–01:06:43`).

### Strategy 6: "Five Imp Numbers" (`432`-Multiple / `144`-Multiple) Universal Strategy
- **Source:** `session_9_option_part2.mp4` (`01:10:42–01:39:25`), `frame_048` (`01:25:00`)
- **Progression (`frame_048`):** Origin `144` (`72` half, `288` double for `< ₹500` stocks, `01:33:37`), then `+432` steps: `432, 864, 1296, 1728, 2160, 2592, 3024, 3456, 3888, 4320, 4752, 5184, 5616, 6048`.
- **Rules (`01:20:06–01:22:51`):** Enter on breakout/support at level $L_k$; target next `+432` level $L_{k+1}$; **SL = 50% midpoint** $(L_k + L_{k-1})/2$ (e.g., buy `864` -> `SL = 648`; buy `1296` -> `SL = 1080`). Re-enter if price closes back above $L_k$.

### Strategy 7: Cube Number Macro Timing (Indices, Mutual Funds & Crypto)
- **Source:** `session_9_option_part2.mp4` (`01:23:00–01:24:35`, `01:35:40–01:39:25`), `frame_048`, `frame_055`
- **Progression:** $(3k)^3$: `27, 216, 729, 1728, 3375, 5832, 9261, 13824, 19683, 27000, 35937, 46656, 59319, 74088, 91125, 132651, 157464`.
- **Rule:** Strictly for macro Index/Mutual Fund bottoms & tops and `BTCUSDT` — **do NOT use Cubes for routine options** (`01:23:25`).

---

## C. Practical Demonstrations Observed

- `NIFTY 24,150 CE` & `PE` (Intraday, `00:02:34–00:13:17`): CE `144` (`SL 113`) -> `169, 196, 225`; PE short `100` (`SL 135`) -> `81, 64`.
- `NIFTY 24,000 CE / PE` (Weekly, `00:16:43–00:26:29`): Cross-check rejected PE buy; shorted CE `144/81 -> 36 (33 ICU)` then reversed long `225 -> 324, 441, 576`.
- `NIFTY 24,200 CE` (Student Q&A, `00:30:42–00:34:48`): Warning against OTM strike & hard touch-SL (`112` vs `121` entry / `93` closing SL).
- `DIXON` (Monthly `1h`, `00:42:51–00:53:05`): `576`/`729 -> 900, 1089, 1296` (+ `Range Calc` `VIX=13.15`).
- `NATIONALUM 340 CE & PE` (Degree Gann, `00:55:18–01:05:00`, `frame_038`): Put `15 -> SL 11`; Call `15 (SL 11) -> 19, 23, 28` (reached `36` line).
- `SENSEX 77,000 / 78,000`, `CDSL 15m`, `TITAN 1D`, `XAUUSD 1D`, `BANKNIFTY 58,000 CE`, `BHEL` (`432` levels, `01:12:25–01:34:50`).
- `BTCUSDT 1D` (`01:35:40`, `frame_055`): Cubes `59,319` (`39³`) support, `74,088`, `91,125`, `132,651`, `157,464`.
- `NIFTY` Macro Gann (`01:46:54`): Claims `7,511 -> 13,777` (`21 Dec 2020`) and forecasts `22,095 -> 36,163` by `21 Dec 2027` (formula withheld).

---

## D. Knowledge Gaps & `REQUIRES MANUAL VERIFICATION` Items

1. **Weekly SL Discrepancy:** `00:01:58` (full prior yellow square) vs `00:27:19` (`50%` midpoint) — **REQUIRES MANUAL VERIFICATION**.
2. **Strike Selection Formula:** Spoken `/2, /5` (`00:42:20`) vs Dixon demo `/2, /2, /10` (`00:43:39`) vs `VOLATALITY CALCULATOR` Excel tab (`how to select strike prices` uses `/2, /10, /2, /2` for Index and `/2, /2, /5` for Dixon!).
3. **"Five Imp Numbers" Enumeration:** Only `432`-multiples (origin `144`) and `729` are named; the other 4 base numbers are not listed (`REQUIRES MANUAL VERIFICATION`).
4. **Withheld Proprietary Formulas:** `Fortune Signals v3` `Get Targets` (blue/red lines), `Range Calculation` indicator internals, Gold `8,460`, and Advanced Gann `67/69, 87, 108` / `2027` forecast.
5. **ASR Typos Corrected by Math/Frames:** `"Rs.80"` SL on `₹3` Coma trade = `₹0.80`; `"577"` = `576`; `"229"` = `289`; `"1726"` = `1728`; `"824"` = `864`; `"46,46"` = `46,656`.
