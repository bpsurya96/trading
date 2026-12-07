# Lecture Analysis: `Session_9_options_part1.mp4` (Session 9 Part 1 — Volatility Filter, Strike Selection, Monthly/Weekly Square-of-3 Options & Expected Move)

**Source File:** `lecture_videos/Session_9_options_part1.mp4`  
**Duration:** `01:46:11` (6,371.2s) | **Resolution:** 1920×1080 @ 60fps | **Language:** English (Chunks 4 & 6 re-decoded as `en`; minor 3-line Hindi artifact around `01:36:10`)  
**Transcript:** [Session_9_options_part1.txt](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/transcripts/Session_9_options_part1.txt)  
**Visual Analysis:** [Session_9_options_part1_visual.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/visual_analysis/Session_9_options_part1_visual.md)  
**Supporting Materials:** [VOLATALITY CALCULATOR FOR BATCH STUDENTS.xlsx](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/VOLATALITY%20CALCULATOR%20FOR%20BATCH%20STUDENTS.xlsx), [range_calc_scripts](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/range_calc_scripts)

---

## A. Lecture Overview

- **Main Topic:** Positional Index Option Buying & Option Selling (Monthly and Weekly) without Option Chain, OI, PCR, IV, Greeks, or multi-leg spreads (`00:00:16–00:01:38`).
- **Continuity:** Builds on `Session_2` (`Fortune Signals`), `session_5_POB` (`POB`), `Session_6_1hr_TPS`, and `Range Calculation`; directly precedes `session_9_option_part2.mp4` (intraday & stock options) and shows a `20–24 Jul` forecast slide (`frame_031`) bridging to `session_10_Astro.mp4`.
- **Key Takeaways:**
  - Option buyers profit only during **expansion after 2–3 days of range contraction** (`00:02:45–00:06:55`).
  - Mechanical workflow: **Direction** (1H/30m opening candle + Expected Move Range) + **Strike** (Closing-price division model) + **Entry/SL/Targets** (Multiples of 3 squared: `9, 36, 81, 144, 225, 324, 441, 576, 729...`) (`01:10:09`).
  - Trade **minimum 3 lots**: exit 1 lot at `T1`, 1 lot at `T2`, trail 3rd lot (`00:28:37`, `01:29:53`). **Never average losing options** (`01:45:57`).

---

## B. Trading Strategies Explained

### Strategy 1: Yearly Volatility Calculator (Contraction-to-Expansion Filter)
- **Source:** `Session_9_options_part1.mp4` (`00:02:45–00:08:05`), `frame_005` (`00:05:24`), `VOLATATLITY CAL` sheet
- **Exact Formula:** Using Dec 31 prior-year Close $P_{\text{yr}}$ and India VIX (`9.475`):
  $$D = \frac{\text{VIX}}{\sqrt{365}} \approx 0.4959, \qquad \text{Daily Range} = \frac{P_{\text{yr}} \times D}{100}$$
  Values: `NIFTY = 129.59` (`~130` pts), `BANKNIFTY = 295.49` (`~300`), `FINNIFTY = 116.61`, `MIDCP = 64.01`, `SENSEX = 387.53`.
- **Signal:** Pre-trade timing filter on `1D` Spot — when **2 to 3 consecutive daily candles** contract inside `Daily Range`, prepare for directional expansion on Day 3/4 (`00:04:32–00:07:53`).

### Strategy 2: Mechanical Strike Price Selection Model (`how to select strike prices`)
- **Source:** `Session_9_options_part1.mp4` (`00:08:13–00:17:39`, `00:58:52–01:00:15`), `frame_007` (`00:12:52`), `frame_052` (`01:35:44`)
- **ATM:** Nearest rounded strike (`100`-increment) to prior period close (`00:13:46`).
- **Offsets (`VOLATALITY CALCULATOR` XML):**
  - Weekly Index (`E7:F17`): $S_1 = P/2$, $S_2 = S_1/10$, $S_3 = S_2/2$, $S_4 = S_3/2$; rows 13–14 = $P \pm S_3$, rows 16–17 = $P \pm S_4$.
  - Monthly Index (`I7:M17`): $S_1 = P/2$, $S_2 = S_1/10$, $S_3 = S_2/2$; rows 13–14 = $P \pm S_3$, rows 16–17 = $P \pm S_2$.
  - Mid-month roll (`00:58:52`): Hold 1st–15th strikes until the 15th; recalculate after the 15th using 14th/15th close.
- **Labeling Discrepancy (`REQUIRES MANUAL VERIFICATION`):** Live screen (`frame_007`) labels rows 13–14 `AGGRESSIVE` and rows 16–17 `CONSERVATIVE`, whereas the saved `.xlsx` labels them `MEDIAM` and `HERO ZERO`, and Weekly vs Monthly swap which row is closer to ATM.

### Strategy 3: Monthly Positional Option Buying (1H Opening Candle + Square-of-3 Ladder)
- **Source:** `Session_9_options_part1.mp4` (`00:17:43–00:58:52`, `01:28:25–01:30:25`), `frame_012` (`00:24:48`), `monthly s & c` sheet
- **Timeframe:** `1H` RTH on 1st trading day of month (Spot + CE + PE); `15m` `Fortune Signals` optional confirmation (`00:19:27`, `01:28:25`).
- **Square-of-3 Ladder (`(3n)²`):** `9, 36, 81, 144, 225, 324, 441, 576, 729, 900, 1089, 1296...` (`144` = Jupiter, `225` = Venus Monthly King, `729` = $27^2=9^3$).
- **Hospital Zones:** `144` Home, `81` Ward, `36` ICU, `9` Ventilator/Coma, `<9` Mortuary (`00:53:55`).
- **Entry & Cross-Check:** Spot `1H` close above high -> Call bias (`00:21:44`). Even if Call dips below 1H low via theta, stay Call-biased if Spot holds 1H candle AND Put fails to close above Put 1H high (`00:41:10`). Enter at nearest square breakout/support.
- **SL & Trailing (`00:28:37–00:29:23`):** Closing-basis SL **1 square level below** entry (`441 -> SL 324`; `144 -> SL 81`; `36 -> SL 9`; deep-OTM `9 -> SL 6` exception). Trade **3 lots**: exit 1 at `T1`, 1 at `T2`, trail 3rd lot SL to `T1` after close above `T2`.

### Strategy 4: Weekly Positional Option Buying (`30m` Opening Candle + Shifted Hospital Levels)
- **Source:** `Session_9_options_part1.mp4` (`01:10:59–01:22:14`)
- **Setup:** First `30m` candle on Monday (`01:12:28`) + `15m` `FS` (`01:22:14`).
- **Shifted Weekly Levels (`01:13:11`, `01:18:10`):** `81` = Bullish threshold; `36` (`36–39`) = Weekly Ward; `9` = ICU; `0` = Coma.
  - Setup A: Monday holds `144` (above `81`) -> Buy `144`, `SL = 81`, Targets `225, 324`.
  - Setup B: Reversal from Weekly Ward -> Buy `36` (`36–39`), `SL = 9`, Targets `81, 144, 225`.

### Strategy 5: Option Selling "Brahmastra" (`15m` Fortune Signals + Square-of-3)
- **Source:** `Session_9_options_part1.mp4` (`00:39:25–00:43:16`, `01:22:14–01:29:49`), `frame_042` (`01:24:08`), `frame_046`
- **Setup:** `15m` option chart with `Fortune Signals` (**`G-Sell` enabled** for positional, `01:28:51`).
- **Rules:** Short broken square (`225` below `324`) when `15m FS` is in `Sell`/`G-Sell`; **SL = 1 square above** (`324`) on `15m` candle close; ride down to `144 -> 81 -> 36 -> 9 -> 0` (`01:24:44`, `01:27:03–01:27:55`).

### Strategy 6: Expected Move Range Calculation (`range_calc_scripts`)
- **Source:** `Session_9_options_part1.mp4` (`01:00:24–01:10:44`, `01:41:04–01:44:57`), `frame_025`, `frame_058`, [range_calc_scripts](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/range_calc_scripts)
- **Exact Formula:**
  $$\text{EM} = \text{Close} \times \frac{\text{INDIAVIX}}{100} \times \sqrt{\frac{\text{DTE}}{360}}$$
  `DTE = 5` (Weekly), `DTE = 30` (Monthly, fixed regardless of holidays `01:09:03`).
  `High Range = Close + EM`, `Low Range = Close - EM`, `Bull T1..T3 = round(High Range) + {1,2,3}*round(EM)`, `Bear T1..T3 = round(Low Range) - {1,2,3}*round(EM)`.
- **Behavior (`01:43:02–01:43:48`):** Weekly hits High or Low Range **95% of the time**; Monthly usually stays inside High/Low Range, flying if broken. Combine with Period Opening Price & `15m FS` (`01:03:28`, `01:44:26`).

---

## C. Practical Demonstrations Observed

- `NIFTY 1D` (`00:05:23`): Daily range `130 pts`, 2–3 day contraction before Day 3 expansion.
- `NIFTY 28 JUL 2026 23900 CE` (`1H`, `00:15:45–00:36:49`): Bought 3 lots @ `441` (`SL 324`) -> T1 `576` (exit 1), T2 `729` (exit 1), 3rd trailed out at `576`; re-entered `324` (`225` held).
- `NIFTY 28 JUL 2026 23900 PE` (`1H`/`15m`, `00:37:15–00:43:16`, `01:26:01`): Shorted @ `225` (`SL 324`) -> hit `144` & `81` (`81.40` on `frame_058`).
- `NIFTY 28 JUL 2026 24500 CE` & `25000 CE` (`00:43:17–00:56:57`): `24500 CE` (`144->225`, failed `324` via theta); `25000 CE` (`36->78`, missed `81`, fell back).
- `NIFTY 21 JUL 2026 24300 CE/PE` (`01:10:59–01:25:05`, `frame_042`): Weekly plan for `20 Jul` (`144 -> 225, 324`; PE short `324 -> 225, 144`).
- `NIFTY` & `BANKNIFTY` Range Calc (`01:01:51`, `01:41:04`, `frame_025`, `frame_058`): Monthly `NIFTY 23909–24648`, `BANKNIFTY 55375–59711` (`Close=57543, VIX=13.05, DTE=30`). `BANKNIFTY 57500 CE` stopped out on `1296` (`SL 1089`).

---

## D. Knowledge Gaps & `REQUIRES MANUAL VERIFICATION` Items

1. **Missing Transcript Segments (`01:30:25–01:35:45` & `01:37:10–01:39:24`):** ~5m20s silent/untranscribed stretch around `frame_048` ("TIME TRADING" slide) and ~2m14s gap around `BANKNIFTY` (`REQUIRES MANUAL VERIFICATION`).
2. **Strike Calculator Labeling & Formula Swap:** `AGGRESSIVE`/`CONSERVATIVE` (live screen) vs `MEDIAM`/`HERO ZERO` (saved `.xlsx`), plus Weekly vs Monthly formula swap (`REQUIRES MANUAL VERIFICATION`).
3. **`365` vs `360` Days in Year:** `VOLATATLITY CAL` uses `365` (`D11=365`) whereas `range_calc_scripts` uses `diy = 360`; `VOLATATLITY CAL` also has copy-paste `"FINNIFTY YEARLY CLOSING"` labels on `MIDCP` (`O9`) and `SENSEX` (`S9`).
4. **Numeric/Visual Minor Discrepancies:** `frame_025` shows `High Range: 24648` while speaker cites `24,711` (`01:04:33`); `frame_058` shows `Break Below: 51040`; ad-hoc `9 -> SL 6` & `802` SL (`00:52:45`, `01:39:24`) deviate from $(3n)^2$ table.
