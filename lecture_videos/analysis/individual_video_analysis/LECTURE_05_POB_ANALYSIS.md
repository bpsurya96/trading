# Lecture Analysis: `session_5_POB.mp4` (Session 5 — Purity of Breakout / POB)

**Source File:** `lecture_videos/session_5_POB.mp4`  
**Duration:** `01:28:39` (5,319.1s) | **Resolution:** 1920×1080 @ 60fps | **Language:** English (auto-detected, `0.97`)  
**Transcript:** [session_5_POB.txt](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/transcripts/session_5_POB.txt)  
**Visual Analysis:** [session_5_POB_visual.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/visual_analysis/session_5_POB_visual.md)  
**Supporting Materials:** [POB_Slide/POB_1.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/POB_Slide/POB_1.png) – [POB_6.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/POB_Slide/POB_6.png), [pob_trading_view_Scriipts](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/pob_trading_view_Scriipts)

---

## A. Lecture Overview

- **Main Topic:** **Purity of Breakout (POB)** — a universal range-expansion framework that derives breakout (`ONM`, `Decider`), stop-loss (`SL`), and 8 tiered price targets (`Target 1` to `Target 8`) from any selected candle or swing high/low.
- **Continuity:** Directly builds on earlier sessions (`Session 2` / `Session 4` — Guru Candle, God Candle, No-Loss Strategy, Timing Candle, One Number Magic / `ONM`, and Fortune Signals `FS`), which the instructor treats as prerequisites (`00:03:30`, `00:08:23`, `01:02:23`).
- **What the Instructor Teaches:**
  1. Using POB on **Daily (previous day)** High/Low as an intraday regime filter (trending vs. sideways).
  2. Executing POB across **Intraday** (1m God Candle, 5m, 15m), **Weekly** (first 30m candle), **Monthly** (first 1hr or first daily candle), **Timing Candles**, and **Swing/Positional** (`ZigZag++` 50/50 or 100/100) timeframes.
  3. **Jackpot Rejection Strategy** (fade rejections at POB `Decider` / High-Low extremes using lower-timeframe `Fortune Signals` confirmation).
  4. **Combo Timing Candle** recap (BankNifty `10:50–10:55` 5m candle positional trade, `00:00:00–00:06:25`).
- **Key Takeaways:**
  - Always analyze the **spot chart ("mother")** and execute on nearest ATM/OTM strikes (`00:01:52`, `00:51:23`, `01:08:08`).
  - Entry requires **candle close beyond `Decider`**, followed by **retracement back to `Decider`** (`00:11:48`, `00:16:02`, `00:23:13`).
  - `Target 3` and `Target 4` are the primary intraday profit-taking zone (`00:13:12`, `00:16:35`, `00:42:17`); **do not trade within the POB High/Low range** (`00:07:36`, `01:04:55`).

---

## B. Trading Strategies Explained

### Strategy 1: POB Trend-Filter + Intraday Breakout (5m / 15m / 1m God Candle)
- **Source:** `session_5_POB.mp4` (`00:07:10–00:16:57`, `00:20:32–00:24:47`, `00:58:05–01:00:52`, `01:12:18–01:13:28`)
- **Market Conditions:** Two-step filter — first check if price is outside yesterday's Daily POB `Decider` (trending regime); avoid trading inside yesterday's range (`00:20:41`, `01:04:36`).
- **Trading Instrument:** Universal (demonstrated on `BANKNIFTY`, `NIFTY`, `DIXON`, `XAUUSD`, US equities). Options executed from Spot signals (`00:51:23`).
- **Timeframes:**
  - Regime filter: Previous Daily candle High/Low -> monitor on `3m`.
  - Range definition: First `1m` (`God Candle`), first `5m` (`09:15–09:20`), or first `15m` (`09:15–09:30`) candle.
  - Execution/Retracement timeframe: `1m` (for God Candle) or `3m` (for 5m/15m setup) (`01:12:54`).
- **Indicators & Exact Formula (`frame_010` @ `00:13:48` & `pob_trading_view_Scriipts`):**
  - Given `High (H)`, `Low (L)`, `Range R = H - L`:
    - Bullish: `ONM = H + 0.146*R`, `Decider = H + 0.236*R`, `SL = H - 0.236*R`, `T1..T8 = H + {0.876, 1.460, 1.416, 2.360, 2.190, 2.774, 3.540, 4.484}*R`.
    - Bearish: `ONM = L - 0.146*R`, `Decider = L - 0.236*R`, `SL = L + 0.236*R`, `T1..T8 = L - {0.876, 1.460, 1.416, 2.360, 2.190, 2.774, 3.540, 4.484}*R`.
- **Entry Conditions:** Wait for a candle to **close above Bullish `Decider`** (or **below Bearish `Decider`**), then switch to `3m` (or `1m` for God Candle) and enter on **retracement touching `Decider`** (`00:16:21`, `00:23:13`, `01:13:21`).
- **Stop-Loss:** **Candle-close basis** on the active execution timeframe below `Bull SL` (or above `Bear SL`) — wicks do not trigger exit (`00:12:14`, `00:18:45`, `00:36:44`).
- **Profit Targets & Scaling:** Suggested 3-lot split (`POB_4.png`, `00:24:28`): exit 1 lot at `T1`, 1 lot at `T2`, hold 3rd lot for `T3`/`T4` or square off at `15:15` (`00:24:33`). Note: `T3` and `T4` are emphasized as crucial profit-booking zones (`00:16:35`).
- **Option Execution Rule:** Buy nearest ATM/OTM Call (e.g., spot `57,175` -> `57,200 CE`) on bullish signal; nearest Put on bearish signal (`00:01:52`, `00:51:23`).

### Strategy 2: POB Timing Candle Expansion Strategy
- **Source:** `session_5_POB.mp4` (`00:37:06–00:42:39`) & [POB_6.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/POB_Slide/POB_6.png)
- **Key Difference from Standard POB:** If a 5m Timing Candle itself is too narrow (e.g., Gold `09:30–09:35` `4120.375–4118` gave `< $10` target), do **not** input the timing candle's own High/Low into POB (`00:39:06`).
- **Setup Rules:**
  - Wait for a candle to close **below** the timing candle Low (bearish) or **above** the timing candle High (bullish).
  - For **Bearish**: feed `Timing Candle Low` + `Recent Meaningful Swing High` into POB (`00:39:33–00:40:24`).
  - For **Bullish**: feed `Timing Candle High` + `Recent Meaningful Swing Low` into POB (`00:40:58–00:41:29`).
- **Time Cutoff:** Slide `POB_6.png` specifies "NO TRADES AFTER 3:15 PM".

### Strategy 3: POB Weekly & Monthly Positional Strategy
- **Source:** `session_5_POB.mp4` (`00:28:34–00:31:59`, `00:59:30–01:00:13`, `01:13:45–01:16:48`) & [POB_3.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/POB_Slide/POB_3.png)
- **Weekly Setup:** Mark **first 30-minute candle** High/Low on Monday (`01:14:35`), plus weekly opening price bias (longs above open, shorts below open, `01:14:53`).
- **Monthly Setup:** Mark **first 1-hour candle** OR **first daily candle** of the calendar month (e.g., July 1st, NOT expiry day) (`00:28:50`).
- **Entry/Exit:** Close beyond `Decider` + retracement on `1h` (or `3m`/`5m` for refined entry, `00:30:38`). Book half quantity at `T3`/`T4` (`00:30:01`).

### Strategy 4: POB Swing & Macro ("Parama Bull / Bear") using ZigZag++
- **Source:** `session_5_POB.mp4` (`00:25:00–00:28:34`, `00:52:19–00:55:47`, `01:24:15–01:25:48`) & [POB_5.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/POB_Slide/POB_5.png)
- **Indicator:** `ZigZag++ [LD]` with `Depth = 50, Deviation = 50` (note: `frame_042` also shows `100 100` on screen; `POB_5.png` notes `50:50` or `25:25` — **REQUIRES MANUAL VERIFICATION** across sessions).
- **Horizons:** `15m` ZigZag (1–3 month swing), `1h` ZigZag (6-month positional), `1D` ZigZag (1-year+ macro).
- **Rule for Choosing Swings (`01:24:15–01:25:48`):** Connect the **predominant** outer swing High and swing Low; ignore smaller internal swings inside that range.

### Strategy 5: POB Jackpot Rejection Strategy (Mean-Reversion Fade)
- **Source:** `session_5_POB.mp4` (`00:32:03–00:37:00`, `00:44:45–00:50:27`, `01:01:14–01:01:44`) & [POB_1.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/POB_Slide/POB_1.png)
- **Concept:** Fade price rejections at the outer POB/Decider levels (or Asian session `06:30–10:30` LuxAlgo ICT Killzone range in Gold) to catch tops/bottoms.
- **Entry Confirmation (Important Transcript vs. Visual Observation):**
  - At `00:45:42` (`XAUUSD`), instructor mentions switching to `15s` `Fortune Signals` (`frame_025` confirms `15s` chart with `G-Sell`, `FSB`, `B-MGC`), while at `00:46:22` transcript says `"15 minutes candle gives the sell"` and at `00:49:48–00:50:04` (`DIXON`) transcript says `"15 minutes time frame"` while **`frame_028` visually shows a `15s` (15-second) chart** with `G-Sell` & `FGSB`! Slide `POB_1.png` also explicitly states **`15-SEC TIMEFRAME ONLY`**.
  - **Verification Note:** The instructor's `15s` vs `15m` verbal slip in Dixon/Gold must be reconciled with `POB_1.png` (`15s` for intraday) vs Daily swing (`15m` `Fortune Signals` on Daily POB in Nifty `00:47:58`).
- **SL & Targets (`01:01:18–01:01:31`, `POB_1.png`):**
  - SL above rejection high / `Decider`.
  - Targets on short fade: `Bull SL` -> opposite `SL` -> `Low POB / Bear Decider` (`T1 = SL1`, `T2 = SL2`, `T3 = opposite Decider`).

### Strategy 6: BankNifty Combo Timing Candle (Brief Recap)
- **Source:** `session_5_POB.mp4` (`00:00:00–00:06:25`), `frame_004` (`00:01:36`)
- **Setup:** Positional 5m candle at `10:50–10:55` on `09 Jul` (`57,198` / `57,040` at `00:17:59`, earlier stated `57,175` at `00:01:52`), valid until next combo timing (`17 Jul 01:05–01:10`). Buy `57,200 CE` on retracement to candle high; `SL ~75 pts`; delivered `1:12` (`~1,082 pts`). *Full derivation deferred to Combo session (`Session_11_Combo.mp4`).*

---

## C. Practical Demonstrations Observed

| Timestamp | Instrument | Type | Inputs / Levels | Outcome / Notes |
|-----------|-----------|------|-----------------|-----------------|
| `00:00:00–00:06:10` | `BANKNIFTY` (`5m`, `frame_004`) | Historical / Live Chart | `09 Jul 10:50–10:55` candle (`57,198` / `57,040` at `00:17:59`; `57,175` cited at `00:01:52`) | Retracement entry; ~1,082 pts move; 1:12 R:R (`00:02:21`) |
| `00:10:05–00:17:12` | `BANKNIFTY` (`frame_010`) | Historical Chart + Calc | Timing candle `H=57,712`, `L=57,577` -> `Bull Decider=57,743.86`, `SL=57,680.14` | Closed above Decider, retraced, hit T1–T2/T3 (`00:16:30`) |
| `00:21:53–00:24:43` | `BANKNIFTY` (`1D` -> `3m`, `frame_015`) | Live / Recent Chart | Prev Day `H=57,464`, `L=56,867`; first 5m `H=57,820`, `L=57,576` | Daily POB opened above -> no 3m retracement; 5m POB hit T1 & T2 |
| `00:28:50–00:31:07` | `BANKNIFTY` (`1h`) | Historical Chart | `01 Jul` first 1h candle `H=57,745`, `L=57,478` | Hit 3 bullish targets, reversed & hit 3 bearish targets |
| `00:34:38–00:40:29` | `XAUUSD` (`15m`/`5m`/`15s`) | Historical Chart | `06:30–10:30` Asian range `4134.920–4108.720`; `09:30–09:35` timing `4118`–`4127.875` | Bearish breakdown hit T1 (`00:36:40`); timing+swing hit targets |
| `00:44:45–00:46:51` | `XAUUSD` (`15s`, `frame_025`) | Historical Chart | `4130.82` / `4096.56` | Jackpot rejection at top + `15s` `Fortune Signals` sell |
| `00:47:12–00:48:39` | `NIFTY` (`1D` -> `15m`) | Historical Chart | Swing `H=26,277`, `L=21,743` | Top rejection -> 15m FS sell -> T1–T3 |
| `00:48:48–00:50:27` | `DIXON` (`15s`, `frame_028`) | Historical Chart | First candle `H=13,930`, `L=13,749` | Rejected top -> `15s` (`frame_028`) `G-Sell` -> downside targets |
| `00:53:08–00:55:47` | `XAUUSD` (`1D`) | Historical / Macro | `2067` / `1614`; later `5602.225` / `4099.125` (chart scale visible `frame_042`) | Macro targets; **NOTE:** dates/prices on chart (`Jul 2026`, Gold ~`4106–5602`) reflect 2026 live market |
| `01:15:01–01:16:39` | `NIFTY` (`30m` weekly) | Historical Chart | `06 Jul` first 30m `H=24,380`, `L=24,287` | Long hit T2 then SL hit; reversed short and hit all targets |

---

## D. Important Concepts Taught

1. **Mother vs. Baby Principle (`01:08:08`):** Always analyze Spot (`NIFTY`, `BANKNIFTY`, stock) for levels/signals, never the option premium chart for POB levels.
2. **Candle-Close Stop-Loss vs. Wick (`00:12:14`, `00:36:44`):** SL is only triggered if a candle on the active timeframe *closes* beyond the SL level.
3. **Retracement Confirmation ("Purity") (`00:16:02`, `01:00:42`):** Breakout requires a close beyond `Decider` AND a pullback/retest to `Decider` before entry.
4. **Predominant vs. Internal Swings (`01:24:15–01:25:48`):** Only anchor ZigZag POB to outer unbroken swing highs/lows.
5. **ONM & Decider Monthly "Dictator" Levels (`01:22:23–01:23:00`):** Distinction between dynamic candle-based POB vs. static monthly `ONM & Decider` numbers (`ONM & DECIDER FOR AUG 2026.xlsx`).
6. **External / Proprietary Dependencies Noted:** `Fortune Signals v3` (`FS`, invite-only TradingView script with `G-Buy`, `G-Sell`, `S-MGC`, `B-MGC`, `FSB`, `FGSB`), `1Hr TPS 2`, and `fortuneadvisorz.com/calculator`. **REQUIRES MANUAL VERIFICATION** for `Fortune Signals` internal logic unless covered in other lectures.
