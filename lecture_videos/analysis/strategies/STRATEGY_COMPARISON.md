# Cross-Video Strategy Comparison & Consolidation

This document satisfies **Section 8 (Cross-Video Strategy Consolidation)** and preserves all differences across lectures without flattening distinct rules into generic hybrids.

---

## 1. Strategies Repeated Across Multiple Lectures

| Strategy / Core Module | Primary Teaching Video | Secondary / Recap Appearances | Evolution or Nuance Across Videos |
|------------------------|-----------------------|-------------------------------|-----------------------------------|
| **Purity of Breakout (`POB`)** | `session_5_POB.mp4` (`00:07:10–01:25:48`) | `Session_6_1hr_TPS` (`00:22:27`), `session_8_FOREX` (`02:35:13`), `session_10_Astro` (`00:02:09`, `00:16:19`, `01:08:49`), `Session_11_Combo` (`00:27:57`, `00:34:10`) | Introduced in Session 5 as standalone range targets; later becomes the **universal target calculator** for `1Hr TPS`, Astro cycles, Panchak (`1.000/1.272/1.618/2.058/2.618` variant!), and `Combo Candle` (`Session_11`). Session 10 (`00:02:09`) clarifies `ONM`–`Decider` acts as a rejection zone. |
| **Fortune Signals (`FS v3 / v6`)** | `Session_2.mp4` (`00:05:20–01:22:17`) | `session_4` (`02:03:55`), `session_5_POB` (`00:45:42`), `Session_6` (`00:24:08`), `session_7` (`02:23:12`), `session_8` (`02:56:25`), `Session_9_p1` (`01:22:14`), `session_9_p2` (`00:49:46`), `session_10` (`01:19:25`) | `Session_2` teaches `RTH` vs `ETH`, Blue Line, `MGC`, `FSB`. `Session_8` (`02:56:25`) introduces **V6** checkboxes (`G-Buy`/`G-Sell`/`R-MGC`/`331 Magical Buy`/`Buy Fake`) and warns to keep only ONE box checked. `Session_9` uses `15m FS` strictly as confirmation for `Option Selling Brahmastra`, `Degree Gann`, and `Coma`. |
| **God Strategy (`1m` Opening)** & **Guru Strategy (`11:39`/`09:30`)** | *Originally Session 3 (missing)* | `session_4.mp4` (`00:23:33`, `01:21:00–01:42:25`), `session_7_FOREX` (`01:26:10`, `02:49:09`, `03:05:08`), `session_8` (`02:41:54`), `session_10` (`00:01:16`) | `Session_4` defines NSE `God = 09:15–09:16 1m` (`<=70pt`/`0.5%`), `Guru = 11:39–11:40 1m`. `Session_7` adapts `God` to Forex session opens (`03:30/06:30/12:30/19:00 1m`) and defines **`09:30` IST `5m`** as Gold Guru/Timing candle. |
| **One Number Magic (`ONM` Opening Price)** | `session_4.mp4` (`01:38:07–02:07:41`) | `session_5_POB` (`01:14:53`, `01:22:23`), `Session_11_Combo` (`00:24:47–00:25:24`) | Used as raw period opening price (`1W`/`1M`/`1Q`/`1Y`) dictating trend (`Session_4`/`5`/`11`), **distinct from** the `+0.146R` `POB ONM` line and the secret static monthly `ONM` Excel list (`session_4 02:05:20`). |
| **Open=High / Open=Low (`O=H`/`O=L`)** | `session_4.mp4` (`00:55:22–01:03:48`) | `Session_6_1hr_TPS` (`00:02:11–00:13:45`), `session_10_Astro` (`00:25:57`, `00:43:27`) | `Session_4` uses `O=H`/`O=L` on `09:15` `5m` gap days to block counter-trend trades; `Session_6` expands it to non-gap days (`15m` breakdown/short-covering trigger) and 1st-day-of-month / Astro cycle days (`Session_10`). |
| **1-Hour Time Price Square (`1Hr TPS`)** | `Session_6_1hr_TPS.mp4` (`00:13:45–01:24:13`) | `session_10_Astro.mp4` (`00:00:57–00:02:04`) | `Session_10` adds a critical operational edge-case rule: if the forecasted `1h` TPS candle falls **after `15:30`** (or weekend), shift to the **next trading day's first `1h` candle**. |
| **Square-of-3 / Square-of-9 Numbers** | `session_8_FOREX.mp4` (`01:28:41–02:09:04`) | `Session_9_options_part1` (`00:17:43`), `session_9_option_part2` (`00:01:07–00:54:05`), `session_10` (`01:25:04–01:30:05`) | `Session_8` applies odd squares (`9..225 × 10^k`) to `1D` Spot; `Session_9` splits into `(3n)^2` (`9, 36, 81...`) for Monthly/Weekly option charts and full $n^2$ (`9, 16, 25...`) for Intraday options; `Session_10` Q&A re-confirms intraday midpoint vs positional skip-one SL. |
| **Range Calculation (`range_calc_scripts`)** | `Session_9_options_part1.mp4` (`01:00:24–01:10:44`) | `session_9_option_part2` (`00:46:40`), `Session_11` (`frame_040` Slide 12) | Monthly (`DTE=30`) & Weekly (`DTE=5`) Expected Move bands shown across Option sessions and Slide 12 PPT forecasts. |

---

## 2. Strategy Extensions & Dependency Chains

1. **Opening-Price Chain:** `Session_4` Raw Opening Price (`ONM`, `S-09a`) -> `Session_5` Weekly `30m`/Monthly `1H` `POB` (`S-14`) -> `Session_11` Digit-Sum Intraday Timing Candle (`S-47a`).
2. **Range-Breakout Chain:** `Session_4` Fixed Timing Candle / Gap Inside Bar (`S-07`, `S-08`) -> `Session_5` Mathematical POB Target Expansion (`S-12`) -> `Session_6` Timing-Candle + Prior Swing POB (`S-13`) -> `Session_10` Panchak 5-Day + Fibonacci POB Ladder (`S-45`).
3. **Time-Cycle to Execution Chain:** `Session_8` (`Anniversary`, `WDC`, `Price-to-Time %`) & `Session_10` (`Eclipse`, `Retrograde/Direct`, `Moon 27.3`, `Panchak`) **only forecast WHICH day/candle to mark** -> Execution still relies on `POB`, `O=H`/`O=L`, `15m`/`30m` opening breakout, or `Fortune Signals`.
4. **Options Architecture Chain:**
   `S-31` (VIX Daily Contraction Pre-Filter) + `S-36` (Expected Move Weekly/Monthly Range) + `S-32` (Strike Selection) -> `S-12` / `S-47a` (Spot Trigger & Breakout) -> `S-37` / `S-33` (Option-Chart $n^2$ or $(3n)^2$ Entry, SL & 3-Lot Scaling).

---

## 3. Complementary vs. Non-Combining Strategy Stacks

- **Highest-Synergy Objective Stack for Nifty Intraday Options (Zero Proprietary Code Required):**
  1. **Pre-Market Filter (`S-31` + `S-36`):** Check prior `2–3` daily candles against Yearly `Daily Range` (~130 pts) + Weekly Expected Move bounds (`DTE=5`).
  2. **09:07–09:45 Morning Selection (`S-47a` OR `S-08` / `S-12`):**
     - On gap days `>= 0.5%`: run `S-08` (`O=H`/`O=L` filter + `2nd`-candle Inside Bar or `30m <= 150pt` Range) + `POB` (`S-12`) targets.
     - On normal days: run `S-12` (Previous-Day `1D` POB Regime Filter + First `5m`/`15m` POB -> `3m` retest) OR `S-47a` (Combo Digit-Sum `5m` bar `K` in `30..40`, high priority on `.00` or `2×` Combo days).
  3. **Option Execution Layer (`S-37`):** Map Spot signal onto nearest `50`/`100`-increment ATM strike; align Spot breakout with Option-chart $n^2$ entry (`S-37`), closing-basis `(Entry + Sq_3_back)/2` SL, 3-lot target exits (`S_{k+1}, S_{k+2}, S_{k+3}`), and `15:15` hard EOD square-off.
- **Avoid Mixing Multiple Overlapping Indicators:**
  - `Session_2` (`00:26:22`), `Session_8` (`03:00:03`, `03:05:51`), `Session_10` (`01:14:33`): Instructors explicitly forbid stacking all signals/astro events together (e.g., do not combine `FS V6` checkboxes, and do not mix all Astro dates at once).

---

## 4. Direct Cross-Video Conflicts & Technical Contradictions (Preserved)

> [!CAUTION]
> The contradictions below appear directly in the instructor recordings or supporting Excel/code files and **must be resolved explicitly** before coding any automated backtest.

| # | Conflict Area | Source A (Rule & Citation) | Source B (Conflicting Rule & Citation) | Impact on Nifty Automation |
|---|---------------|----------------------------|----------------------------------------|----------------------------|
| **C-01** | **Spot ("Mother") vs. Option Chart ("Baby") Analysis** | `session_5_POB` (`01:08:08`) & `Session_2` (`01:21:45`): Strictly analyze Spot for signals/POB; never mark POB on decaying options. | `Session_6` (`00:40:26–01:08:04`), `Session_9 p1` (`00:24:48`), `Session_9 p2` (`00:04:30`), `Session_10` (`01:27:24`): Run `1Hr TPS`, `Square-of-3`, and `n^2` directly on Option charts (requiring Spot + opposite Option cross-check). | **Critical:** Backtester needs *both* Spot OHLC (trigger/regime) and Option OHLC (square levels & SL cross-check). |
| **C-02** | **Weekly Positional Option SL Formula** | `session_9_option_part2` (`00:01:58`, `01:29:12` in `Session_10`): Positional monthly/weekly SL = prior **yellow** `(3n)^2` square (`144 -> 81`, `225 -> 144`). | `session_9_option_part2` (`00:27:19`): Weekly entry at `225` given `SL = (225+144)/2 = 184.5` (50% midpoint!). | Affects `S-34` Weekly Option Buying drawdown & win rate. |
| **C-03** | **Monthly vs. Weekly Strike Selection Formula & Labels** | Live screen `frame_007` (`Session_9 p1 00:12:52`): Rows 13–14 = `AGGRESSIVE`, Rows 16–17 = `CONSERVATIVE`; `part2` (`00:42:20`) verbally says `/2, /5`. | Saved `VOLATALITY CALCULATOR` `.xlsx` (`how to select strike prices`): Rows = `MEDIAM` / `HERO ZERO`, Weekly uses `/2, /10, /2, /2` while Monthly swaps `/2, /10, /2` placement, and Dixon XML uses `/2, /2, /5`! | Must standardize Strike Offset Rule explicitly in config before coding `S-32`. |
| **C-04** | **`Open = High` / `Open = Low` Wick Tolerance** | `session_4` (`01:00:43–01:02:57`): **Zero wick** strict equality (`₹30` wick rejected). | `Session_6` (`00:11:52` vs `00:09:50`): Mentions `1–2 pts` tolerance in Index (`O ≈ H`), while rejecting `₹10`/`₹17`. | Needs explicit configurable parameter `wick_tol_pct` / `wick_tol_pts` in `S-08`/`S-18`. |
| **C-05** | **Square-Off Time Cutoff (`15:15` vs `15:30/15:50`)** | `Session_2` (`00:09:26`), `session_4` (`00:32:47`), `POB_6.png`, `session_9_p2` (`00:40:00`), `Session_11` (`00:34:31`): Hard square-off / no trades after **`15:15`** IST. | `session_8_FOREX` (`02:41:54`): Instructor mentions holding God/Guru to `"3:30 or 3:50"` (NSE cash closes at `15:30`, `3:50` impossible in NSE). | Keep **`15:15` IST** for NSE automated intraday (respects broker auto-square-off). |
| **C-06** | **Days-in-Year Constant (`365` vs `360`)** | `VOLATALITY CALCULATOR` (`VOLATATLITY CAL` cell `D11 = 365`). | `range_calc_scripts` line 18 (`diy = 360`, `dte = 30`). | Minor (`0.7%` difference in $\sqrt{1/D}$); preserve exact sheet/script choice per module. |
| **C-07** | **Nifty `100`-Increment vs `50`-Increment Strikes** | `Session_2` (`01:14:30`), `Session_6` (`00:45:04`), `session_9_p2` (`00:03:28`): Strictly **`100`-multiples**, *never* `x50`. | `session_9_p2` (`00:03:01`), `Session_10` (`01:27:57`): **Intraday** and `<= 2 days to expiry` explicitly **allow `x50` strikes** (`24,150`, `23,950`). | Resolved by horizon: **`x50` allowed intraday / late-week**, `x100` for positional weekly/monthly! |
| **C-08** | **`15s` vs `15m` Fortune Signals in Jackpot Strategy** | `POB_1.png` (`"15-SEC TIMEFRAME ONLY"`) & `session_5` `frame_025`/`frame_028` (`15s` chart on `XAUUSD` & `DIXON`). | `session_5_POB` audio (`00:46:22`, `00:49:48`) says `"15 minutes candle"`, and `NIFTY 1D` example uses `15m`. | Jackpot `S-16` excluded from Category 1 anyway (closed `FS`). |
| **C-09** | **ZigZag++ Depth/Deviation Parameters** | `session_5_POB` (`00:25:00`) & `Session_6` (`00:15:30`): `50, 50` (and `POB_5.png` lists `50:50` or `25:25`). | `session_5` `frame_042`: `100, 100`; `Session_6` (`00:35:52`, `01:00:29`): `100/100` or `150/150`; `TPS_1.png`: `25:25` or `10:10`. | Requires explicit backtest sweep if used for swing (`S-15`). |
| **C-10** | **God & Guru Stop-Loss Definition** | `session_4` (`01:29:50–01:42:25`): Instructor states **recent swing high/low** (not 1m candle H/L) is the official rule. | `session_4` (`01:36:00` student backtest) uses **1m candle opposite H/L**; `session_7` (`01:28:09`, `03:15:20`) uses `1–2 pts` outside box/swing. | Needs comparison in `S-10`/`S-11` backtest. |
| **C-11** | **`1Hr TPS` Merged `Timing + S/R` Interpretation** | `Session_6` (`00:29:08–00:29:37`, `00:42:42`): Overlapping Timing & S/R = "deadly" explosive trend (`NIFTY 23900 CE`). | `Session_6` (`00:57:27` `EURUSD`): Overlapping Timing & S/R causes **sideways chop** until breakout. | `S-19` excluded (closed formula). |
| **C-12** | **Mercury Retrograde Bias** | `session_10_Astro` (`01:00:40`): *"Mercury retrograde is bearish"*. | `session_10_Astro` (`01:15:13`): *"Mercury retrograde is bullish"*. | `inference` sheet in `Astro dates for 2026` unseen -> `REQUIRES MANUAL VERIFICATION`. |
| **C-13** | **Planetary Orbit Days vs. Trading Bars & Jupiter `144`** | `session_10_Astro` (`00:10:35–00:15:16`): Spoken as `"88 days"` / `"84 days"`; `Basic` tab lists Jupiter `DAYS = 144`. | `session_10` `frame_015` (`88 bars, 128d`) & `frame_023` (`-84 bars, -588d`) plot **trading bars**; Jupiter true period = `11.86 yrs`. | Standardize planetary cycle count strictly as **trading bars** if testing `S-42`. |
| **C-14** | **Gold `"9th Candle"` vs `"9th Cycle"`** | `Session_11_Combo` (`00:23:12`): Verbally counts `1..9` as `"9th candle"`. | `Session_11` `frame_030` (`16:15` IST from `03:30` = `153` bars = **`9 × 17`**) shows it is **9th `17`-bar cycle**. | Confirmed mathematically (`9 × N_dec`); NSE `S-47a` uses $K \times m$ bar count in `30..40`. |
| **C-15** | **`S-32` & `AMBER` Excel Sheet Bugs** | `VOLATALITY CALCULATOR` (`VOLATATLITY CAL` has `"FINNIFTY"` label copied onto `MIDCP` & `SENSEX`; `DEGREE GANN` has `#REF!` from row 38). | `Session_11` `frame_009` (`AMBER 67263` displays `33` instead of `24`); `intraday timing...xlsx` uses clean `=SUM(MID(...))`. | Always recompute formulas programmatically rather than trusting display cells. |

---

## 5. Discretionary vs. Objective Rule-Based Summary

- **100% Algorithmic Without Human Visual Judgment (`Category 1` Core):**
  - `POB` Range Math (`H, L -> ONM, Decider, SL, T1..T8`) (`pob_trading_view_Scriipts`)
  - `Expected Move` Range Math (`Close, INDIAVIX, DTE -> High/Low Range, T1..T3`) (`range_calc_scripts`)
  - `Yearly Volatility Contraction` Filter (`Daily Range` formula vs prior 2–3 daily `H - L`)
  - `Gap-Up/Down` (`>= 0.5%`, `O=H`/`O=L`, 2nd-bar Inside Bar, `30m <= 150pt`)
  - `Intraday Timing Digit-Sum` (`09:07` pre-open -> `N_int`, `N_dec`, multiplier into `[30..40]`)
  - `Intraday Square-of-N Options` ($n^2$ table, `(Entry + Sq_3_back)/2` closing SL, `+1/+2/+3` targets, `15:15` exit)
- **Inherently Subjective / Visual (`Category 3` & `Category 4`):**
  - Picking "predominant outer swing vs. internal swing" on ZigZag++ (`S-15`)
  - Deciding if a `1Hr TPS` Timing Candle falls "too late in the month" so you manually step back a swing (`S-19`)
  - Assessing "3–4 repeated tests weakening Square-of-9 resistance" (`S-29`) or "sharp Sixer Ball trap reversal" (`S-27b`)
  - Unseen closed-source Pine scripts (`Fortune Signals`, `1Hr TPS 2`) and secret monthly/evening Gann calculations (`ONM` table, `Adv Gann` windows, `Other 4 Imp Numbers`).
