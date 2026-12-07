# Lecture Analysis: `Session_6_1hr_TPS.mp4` (Session 6 — Open=High/Open=Low & 1-Hour Time Price Square / TPS)

**Source File:** `lecture_videos/Session_6_1hr_TPS.mp4`  
**Duration:** `01:24:15` (5,055.1s) | **Resolution:** 1920×1080 @ 60fps | **Language:** English (Chunk 0 re-decoded as `en` cleanly)  
**Transcript:** [Session_6_1hr_TPS.txt](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/transcripts/Session_6_1hr_TPS.txt)  
**Visual Analysis:** [Session_6_1hr_TPS_visual.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/visual_analysis/Session_6_1hr_TPS_visual.md)  
**Supporting Materials:** [TPS_Slide/TPS_1.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/TPS_Slide/TPS_1.png) – [TPS_3.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/TPS_Slide/TPS_3.png), [trend_change.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/trend_change.png)

---

## A. Lecture Overview

- **Main Topic:** Two major systems: (1) **Open=High / Open=Low (`O=H`/`O=L`)** intraday & time-cycle directional confirmation (`00:02:11–00:13:45`), and (2) **1-Hour Time Price Square (`1Hr TPS`)** monthly/positional timing-candle and support/resistance forecasting (`00:13:45–01:24:13`), applied directly on both **Spot charts** and **Monthly Option charts**.
- **Continuity:** Follows `session_5_POB.mp4` (combines `1Hr TPS` directly with `POB` for targets and `Fortune Signals` for non-retrace entries) and precedes Forex & Option-specific sessions.
- **Key Takeaways:**
  - `1Hr TPS` MUST be run on TradingView **`RTH` (Regular Trading Hours)** in **`1h`** timeframe (`00:14:52–00:15:14`), using `ZigZag++ [LD]` (`50/50` default, or `100/100` / `150/150` to reduce trades to 1–2/month, `00:35:52–00:36:15`, `01:00:29`).
  - Feeds two timestamps (**Previous swing Date/Time** and **Latest swing Date/Time**) into the `1Hr TPS 2` indicator or `fortuneadvisorz.com/calculator` (`1Hr TPS` tab) -> outputs a **Future Timing Candle** + a **Support/Resistance (`S/R`) Candle** (`00:15:42–00:18:11`, `01:13:20–01:15:20`).
  - **Option-Chart Execution:** Select rounded monthly ATM strike from previous month's closing price (e.g., `NIFTY` close `23,865` -> `23,900 CE`; `MARUTI` `14,115` -> `14,000 CE`), switch that **option chart to `1h`**, and apply `ZigZag++` + `1Hr TPS` directly on the option chart for tiny rupee stop-losses (`₹5–₹35`) (`00:40:26–00:52:11`, `01:03:05–01:08:04`).

---

## B. Trading Strategies Explained

### Strategy 1: Open=High / Open=Low (`O=H` / `O=L`) First-5m & 15m Rule
- **Source:** `Session_6_1hr_TPS.mp4` (`00:02:11–00:13:45`), [trend_change.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/trend_change.png)
- **Setup:** Inspect first `5m` candle (`09:15–09:20`) on Index (`NIFTY`, `BANKNIFTY`, `CNXREALTY`) or stocks (or Day 1 of month/week / major time-cycle date).
- **Rules (`00:03:07–00:05:45`, `00:12:40–00:13:35`):**
  - If `Open == High` (zero or tiny tolerance `1–2 pts`, `00:11:52`, though `₹10` or `₹17` wick rejected earlier at `00:09:50`): look **only for shorts** (buy Put) unless a `15m` candle closes above the `O=H` high — if it *does* break `O=H` after `15m`, short-covering causes a sharp upside trend (`00:04:14–00:04:38`).
  - If `Open == Low`: look **only for longs** (buy Call) unless price closes below the `15m`/`O=L` low, which triggers sharp downside (`00:04:48–00:05:21`).
  - If neither `O=H` nor `O=L`, mark first `15m` High/Low (`00:05:33–00:05:42`).
  - **Monthly/Time-Cycle Application:** `O=H` or `O=L` on 1st day of month (e.g., Aug 1) or a major time-cycle date signals multi-day/full-month direction (`00:05:54–00:06:51`).

### Strategy 2: 1-Hour Time Price Square (`1Hr TPS`) — Spot & Forex/Crypto
- **Source:** `Session_6_1hr_TPS.mp4` (`00:13:45–00:39:40`, `00:52:22–01:00:54`, `01:13:09–01:15:20`), `frame_018` (`00:38:52`), [TPS_1.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/TPS_Slide/TPS_1.png), [TPS_2.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/TPS_Slide/TPS_2.png)
- **Chart Settings:** `1h` timeframe, TradingView **`RTH`** (`00:14:52`). Indicator: `ZigZag++ [LD]` with `Depth=50, Deviation=50` (or `100/100` for fewer signals, `00:35:52–00:36:15`).
- **Inputs to `1Hr TPS 2` / Calculator (`frame_045`, `frame_050`, `00:16:00–00:18:11`, `01:13:29–01:15:20`):**
  - Enter **Previous** predominant swing Date & Time (e.g., previous month's ZigZag High/Low) and **Latest** predominant swing Date & Time.
  - Ideally, the forecasted **Timing Candle** falls within the **first 7 days** of the trading month (`00:36:46–00:37:01`). If predominant swings push the Timing Candle into the *next* month (e.g., `11 Aug` when trading July), step down to the **most recent swing high/low right before the current month starts** (`00:55:57–00:56:53`).
- **Outputs (`frame_018`, `frame_051`):**
  1. **Timing Candle** (dashed cyan vertical line + dashed blue High / red Low lines).
  2. **S/R (Support & Resistance) Candle** (solid cyan vertical line + solid blue High / red Low lines).
- **Entry & Confirmation Rules (`00:21:51–00:24:45`, `00:57:56–00:58:33`):**
  - **Primary:** Close beyond Timing Candle High/Low + **retracement** to Timing Candle (`00:22:13`).
  - **No-Retracement Fallback:** Switch to `5m` (`Fortune Signals`) and enter on `FS` `Buy`/`Sell`/`G-Sell`/`Magical Candle` (`00:24:08`, `00:27:09`, `00:58:00–00:58:32`).
- **S/R Candle Behavior (`00:28:38–00:30:37`, `TPS_1.png`):**
  - If `S/R` lies **below** Timing Candle -> strong support zone (add long if bounce, or free fall if broken, `00:28:51`, `00:32:32`).
  - If `S/R` lies **above** Timing Candle -> strong resistance zone (expect rejection / partial profit exit, `00:30:20`).
  - **Convergence ("Deadly" / Big Move, `00:29:08–00:29:37`, `00:42:42–00:43:01`):** When `S/R` candle and `Timing` candle overlap/merge within the same price range, expect an explosive directional move (though `EURUSD` example at `00:57:27` warns merged can mean sideways until breakout — **CONFLICT/NUANCE TO NOTE**).
- **Targets (`POB` Combination, `00:22:27–00:23:55`, `00:27:26–00:28:16`, `00:32:41–00:33:19`, `01:17:49–01:18:19`):**
  - Do **NOT** put Timing Candle High & Low alone into POB (range too small, `00:22:50`, `00:28:21`).
  - Bearish close below Timing Candle -> feed `Timing Candle Low` + `Previous/Recent Swing High` into `POB` (`00:22:33`, `00:32:44`, `01:18:05`).
  - Bullish close above Timing Candle -> feed `Timing Candle High` + `Previous/Recent Swing Low` into `POB` (`01:18:10`).
  - Trail SL to cost after `Target 1`; exit 1 lot each at `T1`, `T2`, `T3` (or hold to `T5`/`T6` for positional) (`00:58:35`, `01:19:23–01:20:00`).

### Strategy 3: `1Hr TPS` Directly on Monthly Option Charts
- **Source:** `Session_6_1hr_TPS.mp4` (`00:40:26–00:52:11`, `01:03:05–01:08:04`, `01:16:25–01:18:19`), `frame_039` (`01:04:04`), `frame_051` (`01:15:28`)
- **Step-by-Step Rules:**
  1. On `1D` spot chart, check **last trading day of previous month's closing price** (e.g., `NIFTY` June 30 close `23,865` -> `23,900`; `BSE` `3,865` -> `3,900`; `ABB` `7,031` -> `7,000`; `SENSEX` `76,478` -> `76,500`; `COCHINSHIP` `1,500`; `MARUTI` `14,115` -> `14,000`). Always use **rounded strikes** (`00:45:04`).
  2. Open that **monthly expiry Call or Put chart** in **`1h`** timeframe.
  3. Run `ZigZag++` (`50/50`) on the **option chart itself** to get June's High & Low timestamps, and feed them into `1Hr TPS`.
  4. Trade the resulting option-chart Timing Candle breakout/retracement (or option selling if below `S/R`, `00:49:31`, `00:51:42`).
  - *Note:* Instructor advises **against** MCX Crude/Gold options due to poor liquidity (`01:22:38–01:22:55`), and notes Sensex quotes on TradingView are 15-min delayed unless paid (`01:01:10`).

---

## C. Practical Demonstrations Observed

| Timestamp | Instrument | Type | Setup / Inputs | Outcome / Notes |
|-----------|-----------|------|----------------|-----------------|
| `00:16:40–00:23:55` | `NIFTY` (`1h`) | Historical | June `08 Jun 09:15`–`25 Jun 09:15`; `POB` `24,418` / `24,531` | Short below Timing Candle (no retrace -> `5m FS` entry) hit all POB downside targets |
| `00:25:16–00:28:16` | `DIXON` (`1h`) | Historical | `03 Jun 12:15` (L) to `18 Jun 09:15` (H); `POB` `12,071` / `11,716` | SL on initial close; `5m FS` short hit all POB targets |
| `00:30:40–00:35:30` | `BSE` (`1h`) | Historical | `08 Jun 09:15`–`17 Jun 09:15`; `POB` `3,982` / `4,079` -> next `17 Jun`–`07 Jul` -> `23 Jul` | Short hit 5 downside targets; forecasted `23 Jul` next TPS date |
| `00:38:52` (`frame_018`) | `XAUUSD` (`1h`) | Historical | `06 Jul 06:30` & `08 Jul 20:30` -> Timing `09 Jul 10:30` (`4084.33/4063.85`) | Broke above, rejected at `S/R` (`4137.54–4152.19`), retraced to Timing Candle & rallied |
| `00:41:06–00:44:20` | `NIFTY 23900 CE` (Monthly `1h`) | Historical | `25 Jun 11:15` & June low; Timing & S/R merged | `SL ~40–100 pts`, delivered `+300 pts` upside |
| `00:44:45–00:48:04` | `BSE 3900 CE` (Monthly `1h`) | Historical | `15 Jun 14:15` -> Timing `07 Jul` (`H=63.5`, `L=57.8`) | `SL ~₹5` (`00:47:27`); initial short stopped, long retrace trended |
| `00:48:12–00:52:11` | `ABB 7000 PE` / `CE` (`1h`) | Historical | `11 Jun`–`23 Jun`, `29 Jun` | Put held below `S/R` (near 0); Call dropped `360 -> 120` (`~35 pt SL`) |
| `00:52:22–00:54:16` | `BTCUSDT` (`1h`) | Historical | June H/L (`~1,000 pt` timing range) | 2 initial SLs hit, 3rd long entry gained `~4,700 pts` |
| `00:54:25–00:58:33` | `EURUSD` (`1h`) | Historical | Adjusted to pre-Jul swing | Timing & S/R merged; `5m FS` buy/MGC/fake-sell entry |
| `01:03:05–01:06:12` (`frame_039`) | `SENSEX 76500 CE` (`1h`) | Historical | `24 Jun 18:30`–`30 Jun 20:30` -> Timing `01 Jul` (`1958.15 / 1668.95`) | Gap-down loss on 1st entry, later re-entered long above Timing Candle |
| `01:06:52–01:08:04` (`frame_051`) | `COCHINSHIP 1500 CE` (`1h`) | Historical | `29 Jun 15:15`–`03 Jul 10:15` -> Timing `03 Jul 15:15` (`70.5 / 67.5`), `S/R` `42 / 33.2` | Closed below `67.5` & fell below `S/R` `33.2` -> dropped to `~16` |

---

## D. Important Concepts & Gaps

1. **RTH Mandate for Time Cycles (`00:14:52`):** Always use Regular Trading Hours when calculating `1Hr TPS` (even though `Session_2` used `ETH` for `Fortune Signals` positional).
2. **Proprietary `1Hr TPS` Formula (`01:13:16`, `frame_045`, `frame_050`):** The mathematical algorithm converting two timestamps `(T1, T2)` into `S/R Candle` timestamp and `Timing Candle` timestamp is hidden inside `1Hr TPS 2` / `fortuneadvisorz.com/calculator` (**REQUIRES MANUAL VERIFICATION** — cannot be coded directly from lecture audio alone).
3. **Excel Forecasting Sheet (`frame_016` @ `00:36:12`):** `forecast_india_02-07-2026_23-42.xlsx` shown on screen lists pre-computed `All Forecasts` / `Tomorrow TPS` dates (e.g., `BANKNIFTY 15-07-2026 13:15`, `CNXFINANCE 15-07-2026 13:15`).
4. **Spot-Derived vs. Option-Chart Method:** `Session_5` insisted on Spot-only analysis ("Mother vs Baby"), whereas `Session_6` actively demonstrates running `1Hr TPS` directly on monthly Option charts (`23900 CE`, `3900 CE`, `7000 CE/PE`, `76500 CE`, `1500 CE`, `14000 CE`) for smaller rupee stop-losses — an important cross-session nuance to preserve.
