# Lecture Analysis: `session_4.mp4` (Session 4 — No-Loss 5m Timing Candle, Gap-Up/Gap-Down Inside Bar & One Number Magic)

**Source File:** `lecture_videos/session_4.mp4`  
**Duration:** `02:15:47` (8,147.5s) | **Resolution:** 1920×1080 @ 60fps | **Language:** English  
**Transcript:** [session_4.txt](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/transcripts/session_4.txt)  
**Visual Analysis:** [session_4_visual.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/visual_analysis/session_4_visual.md)  
**Supporting Materials:** [trend_change.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/trend_change.png), [stock_trade.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/stock_trade.png)

---

## A. Lecture Overview

- **Main Topic:** Three indicator-free price-action strategies: (1) **"No-Loss Strategy"** (any fixed 5-minute timing candle between `09:45` and `12:30`), (2) **Gap-Up / Gap-Down Strategy** (with `Open = High` / `Open = Low` filter, 30m range, and 2nd-candle Inside Bar entry), and (3) **One Number Magic (`ONM`)** positional opening-price strategy.
- **Continuity:** Follows Session 3 (missing from folder, which taught **God Strategy** `09:15–09:16` `1m` candle and **Guru Strategy** `11:39–11:40` `1m` candle) and precedes `session_5_POB.mp4`.
- **Key Takeaways:**
  - First 30 minutes (`09:15–09:45`, "mentals") and last 30 minutes (`15:00–15:30`, "donkeys") are excluded from the timing-candle strategy (`00:13:28–00:17:25`).
  - No indicators, candlesticks patterns, or trendlines are required for these three setups (`00:03:02`, `00:22:53`, `01:40:41`).
  - Only trade **volatile, liquid stocks** (watchlist in `stock_trade.png`; e.g., `DIXON`, `HAL`, `MAZDOCK`, `BDL`, `GODFRYPHLP`), avoiding slow movers like `ITC` or `PETRONET` (`00:29:14–00:31:02`).

---

## B. Trading Strategies Explained

### Strategy 1: "No-Loss Strategy" (Fixed 5-Minute Timing Candle)
- **Source:** `session_4.mp4` (`00:07:24–00:41:45`, `01:19:20–01:19:27`, `02:08:15–02:10:33`)
- **Timeframe:** `5m` chart (`00:07:24`). Out of 75 five-minute candles in an NSE day (`09:15–15:30`), exclude `09:15–09:45` and `15:00–15:30`, and leave >= 3 hours before `15:15` square-off -> choose **any single fixed 5m candle between `09:45` and `12:30`** (33 candidate candles; e.g., `10:45–10:50`) and stick to that exact candle for 6 months (`00:18:49–00:28:03`).
- **Instruments:** `NIFTY`, `BANKNIFTY`, volatile F&O stocks (`stock_trade.png`), Commodities (`XAUUSD`, `XAGUSD`), Crypto (`BTCUSDT`), US equities (`00:33:01–00:33:15`).
- **Entry Conditions:** Mark the chosen 5m candle's `High` and `Low`. Wait for a 5m candle to **close above High** (or **below Low**), then enter on **retracement back to that candle's High/Low** (`00:31:57–00:32:18`).
- **Stop-Loss:** Candle-close basis beyond the **recent swing high / swing low** (`00:32:05`, `01:33:16–01:34:58`, `01:39:14`).
- **Re-Entry Limit:** Maximum **3 trades per day** (`01:19:20–01:19:27`).
- **Exit:** Square off at **`15:15` EOD** (100% intraday, `00:32:47`).

### Strategy 2: Gap-Up / Gap-Down Strategy (30m Range + Inside Bar + O=H / O=L Filter)
- **Source:** `session_4.mp4` (`00:43:09–01:18:53`, `01:28:13–01:31:52`), `frame_032` (`01:05:24`), [trend_change.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/trend_change.png)
- **Gap Qualification Threshold (`00:53:43–00:54:59`, `01:30:32`):**
  - **Index (`NIFTY`, `BANKNIFTY`, `SENSEX`):** Gap >= **0.5%** from previous close (e.g., `25,000` -> `>= 125 pts`; `SENSEX` `~250 pts`).
  - **Stocks:** Gap >= **1.5%** from previous close (e.g., `DIXON` `12,000` -> `>= ₹180`).
- **Directional Filter on First 5m Candle (`00:55:22–00:59:17`, `01:12:30–01:13:00`):**
  - **Gap-Up with `Open == High`** (zero upper wick): Top likely done -> **Do NOT Buy** until breakout above 30m high; option sellers can **Sell Call** (`00:58:28`, `01:03:43`).
  - **Gap-Down with `Open == Low`** (zero lower wick): Bottom likely done -> **Do NOT Sell** until breakdown below 30m low; option sellers can **Sell Put** (`00:58:19`, `01:03:48`).
  - Any wick invalidates exact `O=H`/`O=L` (`01:00:43–01:02:57`).
- **Entry Modes (`5m` chart):**
  1. **Early Inside-Bar Entry (`01:04:28–01:07:36`, `01:28:43–01:29:57`, `frame_032`):** If the **2nd 5m candle (`09:20–09:25`)** is completely inside the 1st 5m candle (`09:15–09:20`), mark the **2nd candle's High/Low**, enter on close + retracement, with SL beyond the 2nd candle (or half-candle, `01:11:48`).
  2. **Standard 30-Minute Range Entry (`00:56:55`, `01:08:15–01:08:37`):** If the 2nd candle breaks outside the 1st candle, wait until **`09:45`**, mark the **first 30m (`09:15–09:45`) High and Low**, and enter on breakout close + retracement.
- **Range Filter (Skip Rule, `01:08:31–01:08:42`, `01:18:49`, `01:31:33`):**
  - **NIFTY:** Skip if 30m range `> 150 points` (trade when `<= 150`, e.g., `60 pts` good).
  - **SENSEX:** Skip if 30m range `> 250 points` (`01:31:33`).
- **Exit:** Close at **`15:15` EOD** (`01:11:58`). Note: Only occurs ~4 trading days/month (`01:08:50`).

### Strategy 3: One Number Magic (`ONM`) — Period Opening Price Strategy
- **Source:** `session_4.mp4` (`01:38:07–02:07:41`), `frame_050` (`01:53:52`)
- **Concept:** The **opening price** of a period (Week, Month, Quarter, or Year) is the single "dictator" level (`01:41:59–01:42:42`).
  - Quarters start **Jan 1, Apr 1, Jul 1, Oct 1** (`01:50:14–01:50:41`; note speaker momentarily says "September" then corrects to "October").
- **Entry & Confirmation:**
  - **Monthly (`01:51:04–01:51:51`, `02:04:48–02:05:59`):** Wait on Day 1 of month; trade from Day 2 onward when a daily candle closes above/below the monthly opening price (or first day's High/Low) + retracement (or `15m` `Fortune Signals` `G-Buy`/`G-Sell` alignment, `02:03:55`, `02:14:54`). SL = Day 1 High/Low (`01:51:46`).
  - **Weekly (`01:51:55–01:54:05`, `02:07:20–02:07:41`):** Mark Monday opening price; option sellers **sell Put** above opening price or **sell Call** below opening price (`02:07:27`).
  - **Yearly / Quarterly (`01:45:29–01:50:49`):** Check monthly/daily candle closes relative to Jan 1 / Quarter-start open.
- **Note on `ONM & DECIDER` Indicator (`01:53:52`, `frame_050`):** `frame_050` (`BSE 15m`) shows `DECIDER: 4009` and `ONM: 3897` plotted on screen, alongside `3829` weekly open (`01:52:17`); at `02:05:20`, instructor tells a student not to confuse the fixed monthly `ONM` table (`ONM & DECIDER FOR AUG 2026.xlsx`) with raw opening price (`02:15:26`: `"this number i will not teach"`).

### Strategy 4: God Strategy & Guru Strategy (Recapped via Student Q&A)
- **Source:** `session_4.mp4` (`00:23:33`, `01:21:00–01:27:45`, `01:32:36–01:42:25`)
- **Details Confirmed Here (originally taught in missing Session 3):**
  - **God Strategy:** First `1m` candle (`09:15–09:16`) High/Low; ignore gap-up/gap-down (`01:24:36`); max candle range **`<= 70 pts`** on index or **`<= 0.5%`** on stocks (`01:24:49–01:25:08`). Enter on close + retracement.
  - **Guru Strategy:** `11:39–11:40` `1m` timing candle (`00:23:33`).
  - **Stop-Loss Clarification (`01:29:50–01:42:25`):** Instructor explicitly states his rule for both God & Guru is **candle close beyond recent swing high/low** (not just the 1m candle high/low), though a student backtested 1m high/low profitably.

---

## C. Practical Demonstrations Observed

| Timestamp | Instrument | Type | Setup / Numbers | Outcome / Notes |
|-----------|-----------|------|-----------------|-----------------|
| `00:59:17–01:02:57` | `NIFTY`, `BSE` | Historical | `O=H` check (`01 Jun` / `02 Jun` / `01 Dec`) | Showed wicks invalidate `O=H` / `O=L` (`~₹30` diff in `BSE` example) |
| `01:05:24` (`frame_032`) | `NIFTY` (`5m`) | Historical | Gap-up `26,321.60` / `26,269.75`, 2nd candle inside bar | Long SL triggered -> reversed short -> fell to `26,159.25` |
| `01:09:56–01:11:58` | `NIFTY` (`5m`) | Historical | `Sep 2025` (`60 pt` 30m range); `16 Dec` `O=H` (`60 pt` 1st candle, `20 pt` 2nd inside bar) | `Sep`: SL hit; `16 Dec`: short hit EOD fall (`01:11:46`) |
| `01:32:22–01:34:15` (`frame_041`) | `ABB` (`5m`/`1h`) | Historical | `17 Jun` (`7,090.05` / `7,012.75`) | Swing SL prevented premature exit; caught full move (`01:34:05`) |
| `01:45:29–01:47:52` (`frame_045`) | `BSE` (`1M` Monthly) | Historical | 3 years of Jan opening price | `2024` & `2026` bullish; `2025` short then long reversal |
| `01:52:03–01:54:05` (`frame_050`) | `BSE` (`15m`) | Live/Recent | Weekly open `3,829` (`O=H`), `ONM=3,897`, `Decider=4,009` | Short below `3,829` -> fell to `3,678.70` |
| `01:55:20–01:57:40` | `NIFTY` (`1M`/`1Q`) | Historical | Jan 2025 open `26,173` (`O=H`), Apr Q2 open `22,899` | Q1 short `-4,000 pts` (`26k->22k`); Q2 & Jul bullish |
| `02:03:14–02:06:07` | `CIPLA` (`1M`/`1D`) | Historical | Apr open `1,255`; Jul open `1,468` (`H=1,472.15`, `L=1,446`) | Q2 bullish above `1,255`; Jul bearish below `1,468` |

---

## D. Important Concepts Taught

1. **Seasonality (Pre- vs. Post-COVID, `01:58:36–02:02:02`):** Pre-2020: Jan high -> Dec low (or Jan low -> Dec high), still observed in individual stocks. Post-2020 Index (`NIFTY`): March tends to form the yearly low, December the yearly peak.
2. **Inside Bar ("Mother & Child", `01:06:48–01:07:10`):** Second candle contained within first candle compresses SL from `~60–150 pts` down to `~20 pts`.
3. **Volatility-Based Stock Selection (`00:29:14–00:31:02`, `stock_trade.png`):** Choose volatile F&O stocks; avoid low-beta defensives like `ITC` or `PETRONET`.
4. **Missing Prerequisite Session Note:** Exact original rules for `God Strategy` and `Guru Strategy` (taught in Session 3) and the numeric `ONM & Decider` formula (`02:15:26` — kept proprietary by instructor) are not fully shown in this file (**REQUIRES MANUAL VERIFICATION**).
