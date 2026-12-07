# Consolidated Trading Strategy Catalog

**Project:** Trading Strategy Lecture Video Knowledge Base (`lecture_videos/`)  
**Sources Covered:** All 10 existing videos (`Session_2`, `session_4`, `session_5_POB`, `Session_6_1hr_TPS`, `session_7_FOREX`, `session_8_FOREX`, `Session_9_options_part1`, `session_9_option_part2`, `session_10_Astro`, `Session_11_Combo`), 2 Pine Scripts (`pob_trading_view_Scriipts`, `range_calc_scripts`), 3 Excel workbooks, and 11 infographics.  
**Missing Prerequisite Videos Noted:** `Session 1`, `Session 3`, and referenced standalone videos (`Advanced Cyclic Line`, `Pitchfork`) are not present in `lecture_videos/`.

> [!NOTE]
> **Rules Preserved Without Artificial Merging:** Strategies that share indicators (e.g., `POB` intraday vs. `POB` timing candle vs. `POB` ZigZag, or Spot-derived `1Hr TPS` vs. Option-chart `1Hr TPS`, or `God` `09:15` NSE vs. `God` FX session-open) are cataloged separately so no instructor rule or nuance is lost.

---

## 1. Master Strategy Catalog & Nifty Options Automation Classification

### Classification Legend (Section 9)
- **Category 1 – Automation Ready:** Entry, exit, SL, strike/instrument, and parameters are mathematically defined and codable from historical OHLC/VIX data.
- **Category 2 – Requires Rule Clarification:** Core concept and most formulas are clear, but ≥ 1 critical parameter (swing definition, wick tolerance, SL variant, or missing formula tab discrepancy) must be explicitly locked or clarified before live backtesting.
- **Category 3 – Discretionary Strategy:** Relies materially on visual/subjective chart judgment (e.g., dominant swing picking, repeated-test exhaustion feel, candle rejection reading).
- **Category 4 – Not Suitable / Insufficient Evidence:** Depends on undisclosed proprietary black-box scripts (`Fortune Signals`, `1Hr TPS 2`, static `ONM`, `Advanced Gann`), missing Excel tabs/videos, or explicitly targets non-Nifty / non-option markets (`XAUUSD`, `XAGUSD`, macro ETFs).

| ID | Strategy Name | Source Video(s) & Key Timestamps | Family / Approach | Primary Instrument & TF | Proprietary Dependency | Category (Nifty Options) | Nifty Intraday Suitability |
|----|---------------|----------------------------------|-------------------|-------------------------|------------------------|--------------------------|----------------------------|
| **S-01** | Fortune Signals Intraday (`RTH`, Blue-Line Retrace) | `Session_2.mp4` (`00:05:20–00:13:15`) | Proprietary Signal | Index / Stocks (`1m`, `3m` RTH) | `Fortune Signals v3` (private) | **Category 4** | No (closed Pine code) |
| **S-02** | Fortune Signals Positional (`ETH`, `G-Buy`/`G-Sell`) | `Session_2.mp4` (`00:15:36–00:17:44`) | Proprietary Signal | Index / Stocks (`1m`–`1h` ETH) | `Fortune Signals v3` (private) | **Category 4** | No (closed Pine + ETH) |
| **S-03a** | Magical Candle (`B-MGC`/`S-MGC`) Standalone | `Session_2.mp4` (`00:18:31–00:38:33`, `00:50:00`) | Proprietary Signal | `BNF <=70–100pt`, `NIFTY`, `1D` Equity | `Fortune Signals v3` (`MGC`) | **Category 4** | No (closed `MGC` trigger) |
| **S-03b** | "Sogam" `15s` Gold Magical Candle (`<= $3`) | `Session_2.mp4` (`01:02:24–01:07:28`) | Proprietary Signal | `XAUUSD` (`15s`) | `Fortune Signals v3` (`MGC`) | **Category 4** | No (`XAUUSD` + closed) |
| **S-04** | Fake Buy / Fake Sell (`FSB`) Reversal | `Session_2.mp4` (`00:13:17–00:17:21`, `00:52:26`) | Proprietary Reversal | Universal (`1m`–`1D`) | `Fortune Signals v3` (`FSB`) | **Category 4** | No (closed `FS` trigger) |
| **S-05** | 4-Lot Fortune Signals Pyramiding | `Session_2.mp4` (`00:18:07–00:21:17`) | Scaling / Execution | Universal (`1m`–`1h`) | `Fortune Signals v3` | **Category 4** | Concept only (lot scaling) |
| **S-06** | Next-Month ATM Option `15m` MGC (20th Entry) | `Session_2.mp4` (`01:14:21–01:22:17`) | Option-Chart Signal | Rounded `100`-strikes (`15m`) | `Fortune Signals v3` (`MGC`) | **Category 4** | Hybrid (closed `MGC`, good strike rule) |
| **S-07** | "No-Loss" Fixed `5m` Timing Candle (`09:45–12:30`) | `session_4.mp4` (`00:07:24–00:41:45`, `01:19:20`) | Pure Price Action | Index / Volatile F&O (`5m`) | None | **Category 2** | High (needs formal swing-SL rule) |
| **S-08** | Gap-Up / Gap-Down (`>=0.5%`, `O=H`/`O=L`, 2nd Inside Bar / `30m <= 150pt`) | `session_4.mp4` (`00:43:09–01:18:53`, `01:28:13`) | Opening Range / Gap | `NIFTY`, `SENSEX`, Stocks (`5m`) | None | **Category 1** | **Yes** (~4 days/mo high-precision) |
| **S-09a** | One Number Magic (`ONM` Raw Opening Price) | `session_4.mp4` (`01:38:07–02:07:41`), `Session_11` (`00:24:47`) | Opening-Price Bias | `NIFTY`, `BSE`, Stocks (`1W`/`1M`/`1Q`/`1Y`) | None (for raw open) | **Category 2** | Filter only (higher-TF bias) |
| **S-09b** | Static Monthly `ONM & Decider` Indicator/Sheet | `session_4.mp4` (`01:53:52`, `02:15:26`), `Session_10` (`00:02:09`) | Proprietary Levels | Stocks / `BSE` (`ONM AUG 2026.xlsx`) | Formula explicitly withheld | **Category 4** | No (formula secret) |
| **S-10** | God Strategy NSE (`09:15–09:16` `1m`, `<=70pt` / `<=0.5%`) | `session_4.mp4` (`01:21:00–01:42:25`), `Session_10` (`00:01:16`) | Opening `1m` Breakout | Index / Stocks (`1m`) | None | **Category 2** | High (Session 3 missing; SL & gap nuance) |
| **S-11** | Guru Strategy NSE (`11:39–11:40` `1m` Timing Candle) | `session_4.mp4` (`00:23:33`, `01:32:36–01:42:25`) | Fixed-Time `1m` | Index / Stocks (`1m`) | None | **Category 2** | Medium-High (Session 3 missing) |
| **S-12** | **POB Trend-Filter + Intraday Breakout (`1m`/`5m`/`15m` -> `3m`)** | `session_5_POB.mp4` (`00:07:10–00:24:47`, `00:58:05`), `pob_trading_view_Scriipts` | Exact Formula Breakout | Universal (`1D` filter + `1m`/`3m`/`5m`/`15m`) | None (Pine script provided) | **Category 1** | **Yes (Prime Intraday Candidate)** |
| **S-13** | POB Timing Candle + Prior Swing Expansion | `session_5_POB.mp4` (`00:37:06–00:42:39`), `Session_11` (`00:34:10`) | Hybrid Breakout | Gold / NSE (`5m` + swing) | None (`POB` formula public) | **Category 2** | High (needs swing-anchor algorithm) |
| **S-14** | **POB Weekly (`30m` Mon) & Monthly (`1H`/`1D`) Positional** | `session_5_POB.mp4` (`00:28:34–00:31:59`, `01:13:45`) | Multi-Day Breakout | `NIFTY`, `BNF`, Global (`30m`/`1h`/`1D`) | None (`POB` formula public) | **Category 1** | Positional / Trend Filter |
| **S-15** | POB Swing & Macro (`ZigZag++` `50/50` / `100/100`) | `session_5_POB.mp4` (`00:25:00`, `01:24:15`) | Swing Expansion | `15m`, `1h`, `1D` | `ZigZag++` (param variance) | **Category 3** | No (positional + subjective outer swing) |
| **S-16** | POB Jackpot Rejection (`15s`/`15m` `FS` Fade) | `session_5_POB.mp4` (`00:32:03`, `00:44:45–00:50:27`) | Mean Reversion | `XAUUSD`, `NIFTY`, `DIXON` | `Fortune Signals` + visual fade | **Category 4** | No (closed `FS` + `15s`/`15m` conflict) |
| **S-18** | `O=H` / `O=L` First `5m`/`15m` & Short-Covering | `Session_6_1hr_TPS.mp4` (`00:02:11–00:13:45`), `trend_change.png` | Opening Price Action | Index / Stocks (`5m`/`15m`) | None | **Category 2** | High (as directional filter + `15m` flip) |
| **S-19** | `1Hr TPS` Spot-Based (`1h` RTH + `POB` / `5m FS`) | `Session_6_1hr_TPS.mp4` (`00:13:45–00:39:40`, `01:13:09`) | Proprietary Time-Price | `NIFTY`, `DIXON`, `BSE`, `XAUUSD` (`1h`) | `1Hr TPS 2` (private timestamp algo) | **Category 4** | No (closed TPS formula) |
| **S-20** | `1Hr TPS` Directly on Monthly Option Charts | `Session_6_1hr_TPS.mp4` (`00:40:26–00:52:11`, `01:03:05`) | Proprietary Time-Price | Rounded Monthly ATM Options (`1h`) | `1Hr TPS 2` (private timestamp algo) | **Category 4** | No (closed TPS formula + positional) |
| **S-21** | FX Session-Open `1m` God (`03:30/06:30/12:30/19:00` + 50%) | `session_7_FOREX.mp4` (`01:26:10–01:30:31`), `session_8` (`00:00:53`) | Session `1m` Breakout | `XAUUSD`, `EURUSD`, `NAS100` (`1m`) | `ICT Killzones` (optional) | **Category 4** | No (FX session hours; concept = `S-10`) |
| **S-22** | `09:30` IST Gold `5m` Timing / Guru Candle | `session_7_FOREX.mp4` (`02:49:09–03:10:53`) | Fixed `5m` Breakout | `XAUUSD`, `BTCUSD`, `XAGUSD` (`5m`) | None | **Category 4** | No (`XAUUSD`/`BTC` scope) |
| **S-23** | `03:30` IST `1h` Monthly 1st-Day "Magical Candle" | `session_7_FOREX.mp4` (`02:12:43–02:29:46`) | Positional `1h` | `XAUUSD`, US Stocks (`1h`) | None | **Category 4** | No (FX/US `03:30`; Nifty analog = `S-14`) |
| **S-24** | Silver (`XAGUSD`) `1m` `144`-Candle Cycle | `session_7_FOREX.mp4` (`02:35:48–02:44:34`) | Fixed Time Cycle | `XAGUSD` (`1m`) | Exact derivation omitted | **Category 4** | No (`XAGUSD` only) |
| **S-25** | Anniversary Date (`IPO / Listing / ATH 1D` + 50%) | `session_8_FOREX.mp4` (`00:02:30–00:46:48`) | Annual Cycle (`1D`) | Equities, `NIFTY`, `BNF` (`1D`) | Launch date lookup | **Category 2** | No (1-year positional horizon) |
| **S-26** | Whole Day Concept (`WDC = Year_2d - Month`, skip Sat/Sun) | `session_8_FOREX.mp4` (`00:46:51–01:00:15`) | Monthly Calendar Cycle | `NIFTY`, Stocks (`1D`) | None | **Category 2** | Positional filter only (monthly cycle) |
| **S-27a** | Gann Solstice / Equinox (`21 Mar/Jun/Sep/Dec`) | `session_8_FOREX.mp4` (`01:00:15–01:04:16`) | Seasonal Cycle (`1D`) | Indices (`1D`) | None | **Category 2** | No (quarterly `1D` macro) |
| **S-27b** | Static Dates, Emblem `360°`, `GANN DATES` Spiral & "Sixer Ball" | `session_8_FOREX.mp4` (`01:02:00–01:20:44`) | Gann Wheel + Reversal | Indices (`1D`) | Missing `TIME CYCLE EXCEL SHEET 2` | **Category 4** | No (missing Excel + discretionary Sixer) |
| **S-28** | Price-to-Time `%` (`10% -> 10% -> ÷2` Calendar Days) | `session_8_FOREX.mp4` (`01:20:44–01:28:41`) | Arithmetic Date Cycle | `NIFTY`, Equities (`1D`) | None (formula from `frame_033`) | **Category 2** | Positional timing date filter |
| **S-29** | Gann Square of 9 Static (`9..225 × 10^k`) & Dynamic | `session_8_FOREX.mp4` (`01:28:41–02:09:04`) | Price Level Grid | Universal (`1D`) | Dynamic formula known; $10^k$ discretionary | **Category 3** | Support/Resistance reference only |
| **S-30a** | Custom Gann/Numerology MAs (`432 1H`, `27/7`, `113/31`, `183/50`, `36/16/135`) | `session_8_FOREX.mp4` (`02:15:11–02:24:27`) | Moving Average Filter | Multi-TF (`1D`, `1h`, `30m`, `15m`, `1m`/`3m`) | None | **Category 2** | Trend bias filter (verify `183/50` & `36/16/135`) |
| **S-30b** | Intraday Gann Degree Cyclic Lines (`90, 120, 144, 180, 360`) | `session_8_FOREX.mp4` (`02:24:27–02:26:05`) | Intraday Bar Cycle | `1m` / `2m` / `3m` | None | **Category 2** | Timing-bar alert (note `72`nd `"930"` slip) |
| **S-31** | **Yearly Volatility Contraction Filter (`VIX / sqrt(365)`)** | `Session_9_options_part1.mp4` (`00:02:45–00:08:05`), `VOLATALITY CALCULATOR` | Volatility Pre-Filter | Index `1D` Spot | None (Excel formula read) | **Category 1** | **Yes (Daily Expansion Regime Filter)** |
| **S-32** | Mechanical Strike Selection (`Closing-Price Division`) | `Session_9_options_part1.mp4` (`00:08:13–00:17:39`), `part2` (`00:42:05`) | Strike Selection | `NIFTY`, `BNF`, High Stocks | None (needs label/divisor fix) | **Category 2** | Strike selector (verify `/5` vs `/10`) |
| **S-33** | **Monthly Option Buying (`1H` + `(3n)^2` 3-Lot + Cross-Check)** | `Session_9_options_part1.mp4` (`00:17:43–00:58:52`), `Session_10` (`01:28:48`) | Option Ladder Buying | Monthly Index Options (`1H`) | Optional `15m FS` | **Category 1** | Positional monthly (not single-day intraday) |
| **S-34** | Weekly Option Buying (`30m` Mon + Shifted `81/36/9`) | `Session_9_options_part1.mp4` (`01:10:59–01:22:14`), `part2` (`00:15:46`) | Weekly Option Buying | Weekly `100`-strikes (`30m`) | None | **Category 2** | Weekly positional (resolve SL conflict) |
| **S-35** | Option Selling "Brahmastra" (`15m FS` + `(3n)^2`) | `Session_9_options_part1.mp4` (`01:22:14–01:29:49`) | Option Selling | Index CE/PE (`15m`) | `Fortune Signals` `G-Sell` | **Category 4** | No (closed `FS` signal) |
| **S-36** | **Expected Move Range Calculation (`range_calc_scripts`)** | `Session_9_options_part1.mp4` (`01:00:24–01:10:44`), `range_calc_scripts` | Volatility Range | Index (`DTE=5` Wk, `DTE=30` Mo) | None (Pine script provided) | **Category 1** | **Yes (Weekly/Monthly Range Bounds)** |
| **S-37** | **Intraday Square Number Options (`n^2` + 3-Step Midpoint SL)** | `session_9_option_part2.mp4` (`00:01:07–00:15:55`, `00:29:00`), `Session_10` (`01:29:41`) | Option Ladder Intraday | Nearest `50`/`100` Nifty Opt (`5m`/`15m`) | None (Excel formula read) | **Category 1** | **Yes (Prime Option-Chart Engine)** |
| **S-38** | Degree Gann Options/Stocks (`<= ₹144`, `-2/+2` Grid) | `session_9_option_part2.mp4` (`00:54:06–01:08:28`) | Option/Stock Grid | Premiums `<= ₹144`, Stocks `< ₹500–1k` | Optional `15m FS`; `#REF!` >38 | **Category 2** | Moderate (fix `#REF!` & `FS` dep.) |
| **S-39** | "Coma" (`₹3`) Zero-to-Hero (`₹0.80` Hard SL) | `session_9_option_part2.mp4` (`01:03:26–01:10:39`) | Expiry Contrarian | Month/Quarter-End Expiry Options | `15m FS` + discretion | **Category 4** | No (~1–4x/yr rare discretionary) |
| **S-40** | "Five Imp Numbers" (`432`-Multiples from `144`, 50% SL) | `session_9_option_part2.mp4` (`01:10:42–01:39:25`) | Universal Price Levels | `SENSEX`, Stocks, Options | Other 4 numbers withheld | **Category 2** | S/R overlay only (4 bases withheld) |
| **S-41** | Cube Number Macro Levels (`(3k)^3`) | `session_9_option_part2.mp4` (`01:23:00–01:24:35`, `01:35:40`) | Macro Level Grid | `NIFTY`, Mutual Funds, `BTCUSDT` | None | **Category 4** | **Explicitly Forbidden** for routine options |
| **S-42** | Planetary Revolution Bar Cycles (`88`, `225`, `84` bars) | `session_10_Astro.mp4` (`00:10:11–00:19:34`) | Astro Bar Cycle | Sector-matched `1D`/`1W`/`1m` | `ZigZag` discretion | **Category 3** | Low (`84`-bar `1m` unvalidated edge) |
| **S-43** | Solar & Lunar Eclipse `1D` Breakout (Last 3 H/L, `±1d`) | `session_10_Astro.mp4` (`00:19:35–00:26:12`) | Astro Index Event | Indices only (`1D`) | Ephemeris calendar | **Category 2** | Macro/Event Day (`O=H`/`O=L` intraday) |
| **S-44a** | Retrograde/Direct, Planetary Aspects & Double/Triple Ingress | `session_10_Astro.mp4` (`00:26:43–00:45:25`) | Astro Event Cycle | Indices & Sectors (`1D`) | Missing `Astro dates for 2026` | **Category 4** | No (missing full workbook) |
| **S-44b** | Moon Harmonic Combination Dates (`27.3 / 13.65` Top+Bottom) | `session_10_Astro.mp4` (`00:45:52–00:51:03`) | Arithmetic Lunar Cycle | `NIFTY` (`1D`, `01-12-22` & `20-03-23`) | None (anchors & `27.3` known) | **Category 2** | Macro date-filter (~2 dates/mo) |
| **S-44c** | Gold Mars Retrograde & `Amavasya/Ekadasi` Weekday Inferences | `session_10_Astro.mp4` (`00:52:40–01:04:22`) | Astro Bias Filter | `XAUUSD`, `NIFTY` (`15m`/`30m` confirm) | Ephemeris + `inference` hidden | **Category 2** | Event filter (`15m`/`30m` price confirm) |
| **S-45** | Panchak (`Panchag`) 5-Day Breakout + Fib POB Ladder | `session_10_Astro.mp4` (`01:06:44–01:11:44`) | Lunar 5-Day Range | `NIFTY`, `BANKNIFTY` (`1D`) | Ephemeris (`Aquarius–Pisces`), no SL | **Category 2** | Positional filter (avoid new positional during 5d) |
| **S-46** | Double Williams Fractal (`5`-Bar High+Low Candle) | `session_10_Astro.mp4` (`01:21:34–01:24:53`) | Price Pattern | Multi-TF (`15m`+ preferred) | Deprecated by instructor | **Category 4** | No (deprecated, sparse, no SL) |
| **S-47a** | **Intraday Opening-Price Digit-Sum "Combo Candle" (`09:07` -> `5m`)** | `Session_11_Combo.mp4` (`00:00:44–00:39:59`), `intraday timing...xlsx` | Algorithmic Timing Candle | `NIFTY`, `BNF`, Momentum F&O (`5m`) | None (Excel `=SUM(MID)` read) | **Category 1** | **Yes (Prime Timing-Candle Generator)** |
| **S-47b** | Mega Combo (Opening Digit-Sum + Secret `Adv Gann` Window) | `Session_11_Combo.mp4` (`00:30:12–00:32:32`) | Proprietary Timing | `NIFTY`, `BNF` (`5m`) | Secret evening Gann formula | **Category 4** | No (`Advanced Gann` refused `"1 lakh"`) |
| **S-48** | Positional BankNifty `9`-Day Combo Cyclic (`17 Jul` / `27 Jul`) | `Session_11_Combo.mp4` (`00:40:00–00:42:51`), `session_5` (`00:00:00`) | Fixed Cyclic Lines | `BANKNIFTY` (`5m` anchors) | None (scoped to `BNF` only) | **Category 2** | No (`BANKNIFTY` only; "4th cycle" unclear) |
| **S-49** | Positional Nifty `369` (`1D`) & Gold `21/42/63 -> 126` Cyclic Lines | `Session_11_Combo.mp4` (`00:42:56–00:47:01`) | Multi-Anchor Cyclic | `NIFTY` (`1D`), `XAUUSD` (`1D`) | Missing `Advanced Cyclic Line` video | **Category 4** | No (missing 3-point cyclic tutorial) |

---

## 2. Category Breakdown Summary

- **Category 1 – Automation Ready (7 Strategies / Modules):**
  1. **S-12**: POB Trend-Filter + Intraday Breakout (`1m` God / `5m` / `15m` -> `3m`) + `pob_trading_view_Scriipts`
  2. **S-37**: Intraday Square Number Options Engine ($n^2$ ladder + 3-step midpoint closing SL + `15:15` exit)
  3. **S-47a**: Intraday Opening-Price Digit-Sum Combo Timing Candle (`09:07` -> `5m` bar `K`)
  4. **S-08**: Gap-Up / Gap-Down Strategy (`>=0.5%` index gap + `O=H`/`O=L` block + 2nd Inside Bar / `30m <= 150pt`)
  5. **S-36**: Expected Move Range Calculator (`range_calc_scripts`: Weekly `DTE=5`, Monthly `DTE=30`)
  6. **S-31**: Yearly VIX Contraction Pre-Filter (`Close * VIX / sqrt(365) / 100`)
  7. **S-14** & **S-33** *(Positional Category 1)*: Monthly/Weekly POB & Monthly `1H` `(3n)^2` 3-Lot Option Buying
- **Category 2 – Requires Rule Clarification (19 Strategies):** `S-07`, `S-09a`, `S-10`, `S-11`, `S-13`, `S-18`, `S-25`, `S-26`, `S-27a`, `S-28`, `S-30a`, `S-30b`, `S-32`, `S-34`, `S-38`, `S-40`, `S-43`, `S-44b`, `S-44c`, `S-45`, `S-48`.
- **Category 3 – Discretionary Strategy (2 Strategies):** `S-15` (ZigZag++ Predominant Swing POB), `S-29` (Gann Square of 9 dynamic scale & repeated-test reading), `S-42` (Astro planetary ZigZag).
- **Category 4 – Not Suitable / Insufficient Evidence (20 Strategies):** `S-01`–`S-06`, `S-09b`, `S-16`, `S-19`, `S-20`, `S-21`–`S-24` (FX/Gold), `S-27b`, `S-35`, `S-39`, `S-41`, `S-44a`, `S-46`, `S-47b`, `S-49`.

---

## 3. Source Cross-Reference Links

- [INDIVIDUAL_STRATEGIES.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/strategies/INDIVIDUAL_STRATEGIES.md) — Complete rule specs & 10-criteria Nifty Options Suitability Matrix
- [STRATEGY_COMPARISON.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/strategies/STRATEGY_COMPARISON.md) — Repetitions, extensions, complementary stacks, and conflicts
- [TRADING_CONCEPTS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/concepts/TRADING_CONCEPTS.md) — Core concepts, formulas, risk management, and terminology
- [KNOWLEDGE_GAPS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/analysis/quality/KNOWLEDGE_GAPS.md) — Proprietary locks, missing files, and unresolved discrepancies
