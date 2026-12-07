# Individual Strategy Specifications & Nifty Options Automation Evaluation

This reference provides an implementation-grade breakdown of all distinct strategies taught across the 10 analyzed lecture videos, strictly separating:
- **[Instructor Statement]:** What was explicitly spoken or shown on screen (`video + timestamp`).
- **[Technical Interpretation]:** How rules translate into formal market predicates and where ambiguity exists.
- **[Automation Assessment]:** Evaluation against all 10 criteria of Section 9 for an automated **Nifty intraday options** system.

> [!IMPORTANT]
> **Classification Note:** Category 1–4 ratings assess **technical rule completeness and automatable codability**, NOT profitability or live trading readiness. Zero live trading is recommended without rigorous historical backtesting.

---

## Part 1: Section 9 Evaluation Matrix (Core Strategies & Nifty Candidates)

*Columns correspond to Section 9's 10 criteria: `Nifty`=Nifty Applicable | `Intra`=Intraday Suitable | `Hist`=Historical OHLC Only | `RT`=Real-Time Indicator Needed | `ObjEn`=Objective Entry | `ObjEx`=Objective Exit | `NoDisc`=Discretion-Free | `BT`=Backtestable | `Opt`=Option-Trading Viable | `ExtraData`=Special Data Needed.*

| ID | Strategy | Cat | Nifty | Intra | Hist | RT | ObjEn | ObjEx | NoDisc | BT | Opt | ExtraData |
|----|----------|-----|-------|-------|------|----|-------|-------|--------|----|-----|-----------|
| **S-12** | POB Trend-Filter + Intraday (`1m`/`5m`/`15m`) | **Cat 1** | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes (Spot->ATM) | None (`pob_scripts`) |
| **S-37** | Intraday Square-of-N Options (`n^2`) | **Cat 1** | Yes | Yes | Yes* | No | Yes | Yes | Yes | Yes | Yes (Opt chart) | Hist Option 5m/15m |
| **S-47a** | Intraday Digit-Sum Combo Candle (`09:07`) | **Cat 1** | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes (+POB/Opt) | Exact `09:07` Open |
| **S-08** | Gap-Up/Down (`>=0.5%`, `O=H`/`O=L`, IB/`30m`) | **Cat 1** | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes (CE/PE/Sell) | Clean `09:15` OHLC |
| **S-36** | Expected Move Range (`range_calc_scripts`) | **Cat 1** | Yes | Filter | Yes | No | Filter | Targets | Yes | Yes | Yes (Bounds) | `INDIAVIX` OHLC |
| **S-31** | Yearly VIX Contraction Filter | **Cat 1** | Yes | Filter | Yes | No | Filter | N/A | Yes | Yes | Yes (Regime) | `INDIAVIX` + Dec31 |
| **S-14** | POB Weekly (`30m`) & Monthly (`1H`/`1D`) | **Cat 1** | Yes | Pos | Yes | No | Yes | Yes | Yes | Yes | Monthly/Wkly | None |
| **S-33** | Monthly Option Buying (`1H` + `(3n)^2`) | **Cat 1** | Yes | Pos | Yes* | No | Yes | Yes* | Yes | Yes | Monthly CE/PE | Hist Option `1H` |
| **S-07** | "No-Loss" Fixed `5m` (`09:45–12:30`) | **Cat 2** | Yes | Yes | Yes | No | Yes | SL Gap | Partial | Partial | Yes (Spot->Opt) | Swing-SL definition |
| **S-10** | God Strategy NSE (`09:15–09:16` `1m`) | **Cat 2** | Yes | Yes | Yes | No | Yes | SL Gap | Partial | Partial | Yes (Spot->Opt) | Missing Session 3 |
| **S-11** | Guru Strategy NSE (`11:39–11:40` `1m`) | **Cat 2** | Yes | Yes | Yes | No | Yes | SL/Filt | Partial | Partial | Yes (Spot->Opt) | Missing Session 3 |
| **S-18** | `O=H` / `O=L` First `5m`/`15m` Standalone | **Cat 2** | Yes | Yes | Yes | No | Minor | Gap | Partial | Partial | Yes | Wick tol + target |
| **S-32** | Mechanical Strike Selection | **Cat 2** | Yes | Helper | Yes | No | N/A | N/A | Yes | Helper | Strike Engine | Divisor/label resolve |
| **S-34** | Weekly Option Buying (`30m` + `81/36/9`) | **Cat 2** | Yes | Pos | Yes* | No | Yes | SL Diff | Yes | Partial | Weekly CE/PE | Hist Option `30m` |
| **S-38** | Degree Gann Options (`<= ₹144`) | **Cat 2** | Part | Yes/Pos | Yes* | Opt `FS` | Opt `FS` | Yes | Partial | Partial | OTM / Low prem | Fix `#REF!` > row 38 |
| **S-01..06** | Fortune Signals Family (`FS`, `MGC`, `FSB`) | **Cat 4** | Yes | Yes | No | Closed | Closed | Closed | Yes* | No* | Yes* | Private Pine Script |
| **S-19..20** | `1Hr TPS` (Spot & Option `1h`) | **Cat 4** | Yes | Pos | No | Closed | Closed | Yes | Partial | No | Yes | Private `1Hr TPS 2` |

*\*Historical option backtesting requires intraday/hourly option contract OHLC data (`NIFTY CE/PE`) in addition to Spot OHLC.*

---

## Part 2: Complete Strategy-by-Strategy Specifications

### Group A — Proprietary Signal Strategies (`Session_2.mp4`, `Session_8`, `Session_9`)

#### S-01: Fortune Signals Intraday (`1m` / `3m` RTH, Blue-Line Retracement)
- **Source:** `Session_2.mp4` (`00:05:20–00:13:15`) | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** Set TradingView to `RTH` on `1m` or `3m` (never `5m`, `00:10:18`). Disable `G-Buy`/`G-Sell` (`00:06:02`). Wait for `Buy`/`Sell` signal to turn **"genuine"** (a subsequent candle closes above `Buy` high or below `Sell` low, `00:07:23`), then enter only when price retraces to the indicator's **Blue Line** (`00:07:33`, skip if no retrace `00:09:58`). SL = opposite genuine signal close; intraday exit `15:15` (`00:07:56`, `00:09:26`). Universal across Indices, Stocks, FX, Crypto.
- **[Technical Interpretation]:** Execution logic after signal arrival is well structured, **but** internal `Fortune Signals v3` Pine formulas generating `Buy`/`Sell` and the `Blue Line` (`20,069 20,039...` in `frame_021`) are private.
- **[Automation Assessment]:** Cannot be coded or backtested from raw OHLC without reverse-engineering or TradingView alert webhooks.

#### S-02: Fortune Signals Positional (`ETH`, `G-Buy` / `G-Sell`)
- **Source:** `Session_2.mp4` (`00:05:26–00:06:33`, `00:15:36–00:17:44`) | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** Switch TradingView to **`ETH`**, enable `G-Buy`/`G-Sell`, use `1m`, `3m`, `15m`, or `1h` (avoid `30m`, `00:17:24`). Enter on blue-line retracement after genuine close; hold overnight until opposite genuine signal.
- **[Automation Assessment]:** Same proprietary script dependency (`Fortune Signals v3`) + Indian equities do not actually trade overnight `ETH` sessions (TradingView `ETH` primarily affects 24h FX/US/crypto or NSE pre-open ticks).

#### S-03a: Magical Candle (`B-MGC` / `S-MGC`) Standalone Strategy
- **Source:** `Session_2.mp4` (`00:18:31–00:38:33`, `00:50:00–00:57:50`), `frame_021`, `frame_031` | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** Trade only the special `B-MGC` / `S-MGC` trigger candle flagged by `Fortune Signals` (`00:57:18`). Enter on close beyond `MGC` high/low + retracement to `MGC` boundary (`00:19:10`, `00:24:31`). SL = candle-close beyond opposite side of `MGC`. In `BANKNIFTY`, skip `MGC` candles `> 70–100` pts (`00:36:50–00:37:51`). Intraday exit `15:15` or opposite `MGC`; Daily equity hold to opposite signal (`INDIANB` demo `498.10` / `SL 466.40` -> `815+`).
- **[Automation Assessment]:** Exact `MGC` candle detection logic is private inside `Fortune Signals`. Useful concept (`<= 70–100pt` range cap), uncodable standalone (**REQUIRES MANUAL VERIFICATION**).

#### S-03b: "Sogam Strategy" (`15s` Gold Magical Candle `<= $3`)
- **Source:** `Session_2.mp4` (`01:02:24–01:07:28`) | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** Exclusively for `XAUUSD` on `15s` chart; trade only `MGC` candles with range `<= $3` (or `SL < $2`), aiming `$100/day` or `1:3` R:R.
- **[Automation Assessment]:** Not Nifty options + proprietary `MGC` label.

#### S-04: Fake Buy / Fake Sell (`FSB`) Reversal Strategy
- **Source:** `Session_2.mp4` (`00:13:17–00:17:21`, `00:20:04`, `00:52:26`), `frame_014` | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** A `Buy`/`G-Buy` prints (often at gap-up), no candle closes above its high (never turns genuine), and price closes below its low (`00:13:28–00:15:00`). Short below failed `Buy` candle (or long above failed `Sell` + retest); SL = candle close back beyond the failed signal candle.
- **[Automation Assessment]:** Clear trap-reversal mechanics, blocked by closed `Buy`/`Sell` generator. Note `Session_8` (`02:56:25`) `FS V6` exposes `Buy Fake` as a standalone checkbox.

#### S-05: 4-Lot Fortune Signals Pyramiding
- **Source:** `Session_2.mp4` (`00:18:07–00:21:17`) | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** Lot 1 on genuine signal close -> Lot 2 on blue-line retest -> Lot 3 on `MGC` -> Lot 4 on `FSB` reversal confirmation. Exit all 4 lots if SL hits (`00:20:44`).
- **[Automation Assessment]:** Requires proprietary `FS` labels; position-scaling concept can be adapted to Category 1 breakouts only with custom rules.

#### S-06: Next-Month ATM Option `15m` Magical Candle (20th-of-Month Entry)
- **Source:** `Session_2.mp4` (`01:14:21–01:22:17`), `frame_048` | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** Around the 18th–20th of the month, choose nearest **100-multiple** ATM strike of **next month's monthly expiry** (to cut theta decay; **never `x50` strikes**). Open option `15m` chart and trade `MGC`/`FS` signals (`NIFTY 07 JUL 24000 CE` demo `285->340`). Yet at `01:21:45` instructor warns Spot-chart analysis is preferred over option charts.
- **[Automation Assessment]:** Proprietary `MGC` dependency + Spot-vs-Option internal caution (`01:21:45`). Strike rule (`100`-multiples, next-month on 20th) is reusable and objective.

---

### Group B — Pure Price Action & Opening-Price Timing (`session_4.mp4`, `Session_6`, `Session_11`)

#### S-07: "No-Loss" Fixed `5m` Timing Candle (`09:45–12:30`)
- **Source:** `session_4.mp4` (`00:07:24–00:41:45`, `01:19:20–01:19:27`, `02:08:15`) | **Category:** **2 – Requires Rule Clarification**
- **[Instructor Statement]:**
  - *Timeframe & Filter:* `5m` chart. Exclude opening `09:15–09:45` ("mentals") and closing `15:00–15:30` ("donkeys"); allow >= 3h runway before `15:15`. Pick **one fixed 5m candle between `09:45` and `12:30`** (e.g., `10:45–10:50`) and stick to it for 6 months (`00:18:49`). Trade Nifty, BankNifty, or volatile stocks (`stock_trade.png`: `DIXON`, `HAL`, `MAZDOCK`, `BDL`, `GODFRYPHLP`; avoid `ITC`/`PETRONET`).
  - *Entry:* Wait for 5m close above/below timing candle H/L + **retracement to that H/L** (`00:31:57`).
  - *SL & Limits:* Candle-close beyond **recent swing high/low** (`00:32:05`, `01:33:16`); max **3 trades/day** (`01:19:20`); mandatory **`15:15` EOD exit** (`00:32:47`).
- **[Technical Interpretation]:** Simple, robust time-window breakout; target not fixed standalone (instructor rides to `15:15` or pairs with `POB`). "Recent swing high/low" lacks mathematical lookback/pivot parameter.
- **[Automation Assessment]:** High potential for **Nifty intraday options** once `"recent swing"` is defined (e.g., $k$-bar fractal/pivot or `POB SL`) and retracement tolerance is fixed.

#### S-08: Gap-Up / Gap-Down Strategy (`>= 0.5%`, `O=H`/`O=L`, 2nd Inside Bar or `30m <= 150pt`)
- **Source:** `session_4.mp4` (`00:43:09–01:18:53`, `01:28:13–01:31:52`), `frame_032`, [trend_change.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/trend_change.png) | **Category:** **1 – Automation Ready**
- **[Instructor Statement]:**
  - *Qualification:* Gap `|Open_0915 - Close_prev| / Close_prev >= 0.5%` for Indices (`NIFTY`/`BNF`/`SENSEX`), `>= 1.5%` for stocks (`00:53:43`). Occurs ~4 days/month (`01:08:50`).
  - *First 5m `O=H`/`O=L` Filter (`00:55:22–01:03:48`):* On Gap-Up with exact `Open == High` (no upper wick), **no longs** until breakout above 30m High (or sell Call). On Gap-Down with exact `Open == Low`, **no shorts** until breakdown below 30m Low (or sell Put). Any wick invalidates (`01:00:43`).
  - *Mode A (Inside Bar):* If 2nd 5m bar (`09:20–09:25`) satisfies $H_2 \le H_1$ and $L_2 \ge L_1$, mark $H_2, L_2$; enter on 5m close outside + retracement; SL = beyond 2nd bar opposite edge (or 50% midpoint, `01:11:48`).
  - *Mode B (30m Range):* Otherwise mark first 30m (`09:15–09:45`) H/L; **skip day if `NIFTY` range `> 150` pts (`SENSEX > 250` pts)** (`01:08:31`, `01:31:33`). Enter breakout close + retest.
  - *Exit:* **`15:15` IST**.
- **[Technical Interpretation & Assessment]:** Every predicate (`gap >= 0.5%`, `O == H`, `O == L`, `Inside Bar`, `30m <= 150`, `15:15` exit) is exact OHLC arithmetic. Low frequency (~4x/mo) makes it ideal as an opening module inside a multi-strategy Nifty engine. Fix parameter `use_half_bar_sl: bool` and `wick_tol_pts: float = 0.0` before backtest.

#### S-09a: One Number Magic (`ONM` Raw Opening Price Bias)
- **Source:** `session_4.mp4` (`01:38:07–02:07:41`), `Session_11` (`00:24:47`) | **Category:** **2 – Requires Rule Clarification**
- **[Instructor Statement]:** Opening price of Monday (`1W`), 1st trading day of Month (`1M`), Quarter (`Jan 1 / Apr 1 / Jul 1 / Oct 1`), or Year (`Jan 1`) acts as the trend dictator (`01:41:59`, `01:50:14`). Weekly: sell Put above Monday open / sell Call below Monday open (`02:07:20`). Monthly: wait Day 1, trade Day 2+ on daily close beyond monthly open/Day-1 H-L (`SL = Day 1 H/L`, `01:51:04`).
- **[Automation Assessment]:** Objective as a **directional bias filter** (`price > Mon_open => CE bias`, `< Mon_open => PE bias`), insufficient standalone for intraday option entries/exits.

#### S-09b: Static Monthly `ONM & Decider` Indicator / Sheet
- **Source:** `session_4.mp4` (`01:53:52`, `02:05:20`, `02:15:26`), `frame_050`, `Session_10` (`00:02:09`), [ONM & DECIDER FOR AUG 2026.xlsx](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/ONM%20%26%20DECIDER%20FOR%20AUG%202026.xlsx) | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** Pre-calculated monthly `ONM`, `DECIDER`, and `DIFF` levels per stock (`frame_050` `BSE`: `ONM=3897, Decider=4009`). Formula explicitly refused (`02:15:26`: *"this number i will not teach"*).
- **[Automation Assessment]:** Undisclosed formula -> Category 4. (Distinguish from **POB** where `ONM`/`Decider` formulas ARE known!)

#### S-10: God Strategy NSE (`09:15–09:16` `1m`, `<= 70 pts` / `<= 0.5%`)
- **Source:** `session_4.mp4` (`01:21:00–01:42:25`), `Session_10` (`00:01:16`) | *(Original Session 3 missing)* | **Category:** **2 – Requires Rule Clarification**
- **[Instructor Statement]:** First `1m` candle (`09:15–09:16`) H/L. Ignore gap-up/down days (`01:24:36` — unclear whether "don't skip gap days" or "skip"). Max range filter: **`<= 70 pts`** on index, **`<= 0.5%`** on stocks (`01:24:49`). Enter on `1m` close outside + retracement. Official SL = close beyond **recent swing H/L** (`01:33:16`), though a student backtest profitably used the 1m candle H/L (`01:36:00`).
- **[Automation Assessment]:** Very strong candidate for Nifty `1m` intraday once two ambiguities from missing Session 3 are resolved: (1) formal swing-SL vs `1m`-box SL, (2) gap filter & target rule (pair with `POB` `S-12`).

#### S-11: Guru Strategy NSE (`11:39–11:40` `1m` Timing Candle)
- **Source:** `session_4.mp4` (`00:23:33`, `01:32:36–01:42:25`) | *(Original Session 3 missing)* | **Category:** **2 – Requires Rule Clarification**
- **[Instructor Statement]:** Mark **`11:39–11:40` `1m` candle** H/L; wait for close + retracement; SL = close beyond recent swing H/L.
- **[Automation Assessment]:** Exact time anchor (`11:39–11:40`), lacks max-candle range filter and explicit target rules because Session 3 is missing.

---

### Group C — Purity of Breakout (`POB`) Framework (`session_5_POB.mp4`, `pob_trading_view_Scriipts`)

#### S-12: POB Trend-Filter + Intraday Breakout (`1m` God / `5m` / `15m` -> `3m` Retest)
- **Source:** `session_5_POB.mp4` (`00:07:10–00:24:47`, `00:58:05–01:00:52`, `01:12:18`), `POB_4.png`, [pob_trading_view_Scriipts](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/pob_trading_view_Scriipts) | **Category:** **1 – Automation Ready**
- **[Instructor Statement]:**
  - *Exact Math (`pob_trading_view_Scriipts` & `frame_010`):* Given candle `High (H)`, `Low (L)`, $R = H - L$:
    - Bullish: $\text{ONM} = H + 0.146R$, $\text{Decider} = H + 0.236R$, $\text{SL} = H - 0.236R$, $T_1..T_8 = H + \{0.876, 1.460, 1.416, 2.360, 2.190, 2.774, 3.540, 4.484\}\cdot R$.
    - Bearish: $\text{ONM} = L - 0.146R$, $\text{Decider} = L - 0.236R$, $\text{SL} = L + 0.236R$, $T_1..T_8 = L - \{0.876, 1.460, 1.416, 2.360, 2.190, 2.774, 3.540, 4.484\}\cdot R$.
  - *Regime Filter:* Compute POB on **Previous Daily (`1D`) H/L**; trade intraday only if current price sits outside Daily `Decider` (trending regime); never trade inside the `[L, H]` POB zone (`00:07:36`, `00:20:41`, `01:04:36`).
  - *Entry & Execution:* Mark first `1m` (`God`), `5m` (`09:15–09:20`), or `15m` (`09:15–09:30`) H/L -> POB levels. Wait for candle close beyond `Decider` on signal TF, switch to **`3m`** (or `1m` for God) and enter on **retracement touching `Decider`** (`00:16:21`, `00:23:13`, `01:12:54`).
  - *SL & Scaling (`POB_4.png`, `00:24:28`):* **Candle-close** beyond `SL` on active execution TF (wicks ignored, `00:12:14`). Trade **3 lots**: book 1 at `T1`, 1 at `T2`, trail 3rd to `T3`/`T4` or square off **`15:15`** (`00:24:33`). Analyze Spot ("mother"), buy nearest ATM/OTM CE or PE (`00:01:52`, `00:51:23`).
- **[Technical Interpretation & Automation Assessment]:** **#1 cleanest strategy in the entire curriculum.** Note a minor structural quirk in `pob_trading_view_Scriipts`: $T_3$ (`1.416`) < $T_2$ (`1.460`) and $T_5$ (`2.190`) < $T_4$ (`2.360`), preserved verbatim from the script! Codeable 100% from 1D + 1m/3m/5m/15m OHLC with zero discretion. Parameterize retrace tolerance (`Decider ± tol`) and `T3`/`T4` ordering check.

#### S-13: POB Timing Candle + Prior Swing Expansion
- **Source:** `session_5_POB.mp4` (`00:37:06–00:42:39`), `Session_6` (`00:22:27`), `Session_11` (`00:34:10`), `POB_6.png` | **Category:** **2 – Requires Rule Clarification**
- **[Instructor Statement]:** When a timing candle itself is narrow (producing tiny POB targets), do **not** feed Timing H & L alone into POB (`00:39:06`). On breakdown below Timing Low, feed **`(Timing Candle Low, Recent Meaningful Swing High)`** into POB; on upside breakout, feed **`(Recent Meaningful Swing Low, Timing Candle High)`**. Cutoff: no trades after `15:15` (`POB_6.png`).
- **[Automation Assessment]:** Solves small-candle target starvation for `S-07` and `S-47a`; only requires formalizing `"Recent Meaningful Swing"` (e.g., `N`-bar swing or intraday high/low prior to timing bar).

#### S-14: POB Weekly (`30m` Mon) & Monthly (`1H`/`1D`) Positional
- **Source:** `session_5_POB.mp4` (`00:28:34–00:31:59`, `01:13:45`), `POB_3.png` | **Category:** **1 – Automation Ready**
- **[Instructor Statement]:** Weekly: Monday first `30m` candle H/L + weekly open bias (`01:14:35`). Monthly: 1st trading day first `1h` or first `1D` candle (`00:28:50`). Close beyond `Decider` + retest (`1h` or `3m`/`5m`); book half at `T3`/`T4` (`00:30:01`).
- **[Automation Assessment]:** Objective OHLC calendar anchors + exact `POB` formula -> Category 1 (positional horizon; for options, requires expiry rollover logic).

#### S-15: POB Swing & Macro (`ZigZag++` "Parama Bull/Bear")
- **Source:** `session_5_POB.mp4` (`00:25:00`, `00:52:19`, `01:24:15`), `POB_5.png` | **Category:** **3 – Discretionary Strategy**
- **[Instructor Statement]:** Anchor POB to predominant outer `ZigZag++ [LD]` swing (`50/50`, `100/100` in `frame_042`, or `25/25` in `POB_5.png`), ignoring small internal swings (`01:24:15`).
- **[Automation Assessment]:** Visual "predominant outer swing" + varying ZigZag params + multi-month horizon.

#### S-16: POB Jackpot Rejection Strategy (`15s`/`15m` `FS` Fade)
- **Source:** `session_5_POB.mp4` (`00:32:03–00:37:00`, `00:44:45–00:50:27`, `01:01:14`), `POB_1.png` | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** Fade rejection wicks at POB `Decider` / Asian Killzone extremes using `15s` `Fortune Signals` (`POB_1.png` says `15-SEC ONLY`; audio at `00:46:22`/`00:49:48` says `15m`; `NIFTY 1D` uses `15m`). SL outside Decider; targets = `SL1 -> SL2 -> Opposite Decider`.
- **[Automation Assessment]:** Depends on private `Fortune Signals`, `15s` vs `15m` conflict, and visual rejection judgment.

---

### Group D — `O=H`/`O=L`, `1Hr TPS`, Forex & Risk Rules (`Session_6`, `session_7`, `session_8`)

#### S-18: `O=H` / `O=L` First `5m`/`15m` Directional & Short-Covering Rule
- **Source:** `Session_6_1hr_TPS.mp4` (`00:02:11–00:13:45`), `trend_change.png` | **Category:** **2 – Requires Rule Clarification**
- **[Instructor Statement]:** Check first `5m` (`09:15–09:20`). `O=H` (within `1–2` pts in index `00:11:52`, vs `0` wick strictness in `session_4`) = bearish/Put bias **unless** a `15m` candle closes above `O=H`, triggering sharp short-covering Call (`00:04:14`). `O=L` = bullish unless `15m` closes below `O=L` (`00:04:48`). If neither, trade first `15m` H/L (`trend_change.png` skips if 15m width `> 1.5%`).
- **[Automation Assessment]:** Clean regime & reversal trigger; needs explicit wick tolerance (`0` vs `1–2` pts) and target/SL pairing (e.g., `POB`).

#### S-19: `1Hr TPS` Spot-Based (`1h` RTH + `POB` / `5m FS`)
- **Source:** `Session_6_1hr_TPS.mp4` (`00:13:45–00:39:40`, `01:13:09`), `TPS_1–3.png`, `Session_10` (`00:01:54`) | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** `1h` RTH + `ZigZag++` (`50/50` or `100/100`/`150/150`). Input Previous & Latest swing timestamps into private `1Hr TPS 2` indicator / web calculator -> outputs **Timing Candle** & **`S/R` Candle**. Aim for Timing Candle within first 7 days of month (step down swing manually if pushed into next month `00:55:57`). If post-`15:30`/weekend, use next day first `1h` (`Session_10 00:01:54`). Trade breakout + retest (or `5m FS` if no retrace) toward `POB(Timing + Prior Swing)`.
- **[Automation Assessment]:** Core timestamp projection formula `(T1, T2) -> (Timing, S/R)` is proprietary/undisclosed inside `1Hr TPS 2` (**REQUIRES MANUAL VERIFICATION**), plus manual swing step-down and `5m FS` fallback.

#### S-20: `1Hr TPS` Directly on Monthly Option Charts
- **Source:** `Session_6_1hr_TPS.mp4` (`00:40:26–00:52:11`, `01:03:05`) | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** Select rounded `100`-strike ATM from prior month-end Spot close -> open monthly option `1h` chart -> run `ZigZag++` + `1Hr TPS` directly on option (`₹5–₹35` small SL). Avoid illiquid MCX options (`01:22:38`).
- **[Automation Assessment]:** Same hidden `1Hr TPS 2` timestamp algorithm. Strike-picking rule & option-chart concept carry over to Category 1 `S-33`/`S-37`.

#### S-21..S-24: Forex & Metals Module (`session_7_FOREX.mp4` — Vinayakk V Joshi)
- **S-21 (FX Session-Open `1m` God Strategy, `01:26:10–01:30:31`):** `1m` candle at Daily `03:30`/`03:34`, Asia `06:30`, London `12:30`, NY `19:00` IST + 50% midpoint retest; SL `1–2` pts outside box; hard `1–1.5%` (max `2%`) account risk cap on `0.01` lot; close within session. -> **Cat 4 for Nifty** (FX schedule; India analog = `S-10`), while the **1%–2% system SL risk cap (`01:31:59–01:45:38`)** is directly reusable!
- **S-22 (`09:30` IST `5m` Gold Guru Candle, `02:49:09–03:10:53`):** `XAUUSD`/`BTCUSD` `09:30` `5m` breakout + 50% retest; `$20` target (`~$19–19.90`); beware `18:00` NY news whipsaws -> **Cat 4 for Nifty** (wrong asset class).
- **S-23 (`03:30` IST `1h` Monthly 1st-Day FX/US Magical Candle, `02:12:43–02:29:46`):** `03:30` `1h` 1st-working-day breakout + 50% retest + "No Ego" flip + 2-lot trail (`+$1` cost-to-cost) -> **Cat 4 for Nifty** (Nifty analog = `S-14`).
- **S-24 (`XAGUSD` `1m` `144`-Candle Cycle, `02:35:48–02:44:34`):** Count `144` `1m` bars (`72` `2m`) from `29 Jan` top -> daily time (`20:45` IST on `15 Jul`) + 50% retest -> **Cat 4** (`XAGUSD`-specific; `20:45` derivation from `29 Jan` unshown).

#### S-25..S-30: Advanced Time Cycles, Square of 9 & MAs (`session_8_FOREX.mp4` — Vinayakk V Joshi)
- **S-25 (Anniversary Date `1D` + 50%, `00:02:30–00:46:48`):** IPO/Listing/Index-launch/ATH date on `1D` (holiday -> next trading day) + 50% midpoint retrace + hold up to 1 year or `POB` -> **Cat 2** (positional stock/index date catalyst; too sparse for daily Nifty intraday).
- **S-26 (Whole Day Concept `WDC = Year_2digit - Month`, `00:46:51–01:00:15`):** E.g., 2026: May=`21`, Jun=`20`, Jul=`19`, Aug=`18`. **If Sat/Sun, IGNORE/SKIP** (do not shift to Monday!). Mark `1D` H/L -> **Cat 2** (positional monthly turning-date filter; lacks standalone intraday option execution).
- **S-27a (Gann Solstice/Equinox `1D`, `01:00:15–01:04:16`):** `21 Mar`, `21 Jun`, `21/22 Sep`, `21 Dec` (`+ 29 Feb`) on Indices `1D` -> **Cat 2** (4 dates/yr macro bias).
- **S-27b (`static dates`, Gann Emblem `360°`, `GANN DATES` Spiral & "Sixer Ball" Reversal, `01:02:00–01:20:44`):** -> **Cat 4** (`TIME CYCLE EXCEL SHEET 2 (1).xlsx` missing from `lecture_videos/`; Sixer Ball 2× trap reversal is discretionary).
- **S-28 (Price-to-Time `%` Formula `frame_033`, `01:20:44–01:28:41`):** From Anchor `(D0, P0)` e.g. `27-09-2024, 26277.35`: $N_1 = \text{round}(0.10 P_0) = 2628$, $N_2 = \text{round}(0.10 N_1) = 263$, then halve (`131, 66, 33, 16, 8, 4`) calendar days forward -> **Cat 2** (exact calendar math known, positional date predictor only).
- **S-29 (Gann Square of 9 `9..225 × 10^k` & $(\sqrt{P} \pm 2)^2$, `01:28:41–02:09:04`):** -> **Cat 3** (1D static grid levels; scaling $10^k$ & "3–4 touches weaken defense" visual).
- **S-30a (Custom Gann/Numerology MAs, `02:15:11–02:24:27`):** `183/50` (`1D`), `432` SMA (`1H`, `frame_045`), `113/31` (`30m`), `27/7` (`15m`), `36/16/135` (`1m`/`3m`) -> **Cat 2** (useful directional filter; discrepancies `183+50=233` vs sum-9 & student `90 MA` need resolution).
- **S-30b (Intraday Gann Degree Cyclic Bars `90, 120, 144, 180, 360`, `02:24:27–02:26:05`):** Vertical bars from NSE open on `1m`/`2m`/`3m` -> **Cat 2** (`72`nd spoken `"930"` vs math `10:27` discrepancy).

---

### Group E — Nifty & Index Options Framework (`Session_9_options_part1.mp4`, `session_9_option_part2.mp4`)

#### S-31: Yearly Volatility Calculator (Contraction-to-Expansion Regime Filter)
- **Source:** `Session_9_options_part1.mp4` (`00:02:45–00:08:05`), `frame_005`, [VOLATALITY CALCULATOR](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/VOLATALITY%20CALCULATOR%20FOR%20BATCH%20STUDENTS.xlsx) (`VOLATATLITY CAL` sheet) | **Category:** **1 – Automation Ready** (Filter Module)
- **[Instructor Statement]:** Compute $D = \text{VIX} / \sqrt{365}$ (`9.475 / 19.105 = 0.4959%`) and Expected Daily Range $= P_{\text{Dec31}} \times D / 100$ (`NIFTY ~130 pts`, `BNF ~295.5 pts`). Watch `1D` Spot: when **2–3 consecutive daily bars** have $H_i - L_i < \text{Daily Range}$ (contraction), anticipate a sharp expansion breakout on Day 3 or 4 (`00:04:32`).
- **[Automation Assessment]:** Pure OHLC+VIX math. Excellent binary gate to throttle Nifty option-buying strategies vs low-momentum chop. (Note: Excel sheet divides by `365` whereas `range_calc_scripts` divides by `360`; `MIDCP`/`SENSEX` cells carry copy-pasted `"FINNIFTY"` text label only, formulas themselves use correct index cells.)

#### S-32: Mechanical Strike Selection (`how to select strike prices`)
- **Source:** `Session_9_options_part1.mp4` (`00:08:13–00:17:39`, `00:58:52`), `part2` (`00:42:05–00:44:35`), `frame_007`, `VOLATALITY CALCULATOR` | **Category:** **2 – Requires Rule Clarification**
- **[Instructor Statement]:** Start with prior-period Spot close $P$: Monthly/Weekly ATM = nearest **`100`-multiple** (mid-month roll after 15th if Spot shifted, `00:58:52`); Intraday or `<= 2 DTE` allows **`x50` strikes** (`part2 00:03:01`, `Session_10 01:27:57`). OTM offsets derived iteratively via `/2, /10, /2` (or `/5`).
- **[Automation Assessment]:** ATM rounding rule (`100`-multiple positional, `50`-multiple intraday) is **Category 1 ready**. OTM `AGGRESSIVE`/`CONSERVATIVE` vs saved Excel `MEDIAM`/`HERO ZERO` divisor swap (`/5` vs `/10` & row swap between Weekly/Monthly) **REQUIRES MANUAL VERIFICATION** (`C-03`).

#### S-33: Monthly Positional Option Buying (`1H` Opening Candle + `(3n)^2` 3-Lot Ladder)
- **Source:** `Session_9_options_part1.mp4` (`00:17:43–00:58:52`, `01:28:25`), `Session_10` (`01:29:12`), `monthly s & c` | **Category:** **1 – Automation Ready** (Positional Monthly)
- **[Instructor Statement]:**
  - *Setup:* `1H` RTH on 1st trading day of month on Spot, Call, and Put (optional `15m FS` assist). Number grid: `(3n)^2` = `9, 36, 81, 144, 225, 324, 441, 576, 729, 900, 1089, 1296...`. Zones: `144` Home, `81` Ward, `36` ICU, `9` Coma, `<9` Mortuary.
  - *Spot/Option Cross-Check (`00:41:10`):* If Spot `1H` closes bullish, stay Call-biased even if Call dips via theta **unless Spot breaks 1H Low OR Put closes above Put 1H High**.
  - *SL & 3-Lot Scaling (`00:28:37`):* Closing-basis SL = **1 yellow square below** entry (`441 -> SL 324`; `144 -> SL 81`; `36 -> SL 9`; deep-OTM `9 -> SL 6` edge rule). Exit 1 lot at `T1`, 1 at `T2`, trail 3rd lot SL to `T1` after close above `T2`. **Never average losers** (`01:45:57`).
- **[Automation Assessment]:** Requires historical hourly option OHLC. Positional monthly horizon (not pure intraday), otherwise completely objective except optional `15m FS` assist & `9 -> SL 6` boundary.

#### S-34: Weekly Positional Option Buying (`30m` Monday + `81/36/9`)
- **Source:** `Session_9_options_part1.mp4` (`01:10:59–01:22:14`), `part2` (`00:15:46–00:29:56`) | **Category:** **2 – Requires Rule Clarification**
- **[Instructor Statement]:** Rounded `100`-multiple strike nearest Tuesday close (roll Wednesday if needed, `part2 00:16:00`). First **`30m`** candle Monday with Spot+CE+PE cross-check (`part2 00:18:29`). Shifted Hospital thresholds (`81` bull, `36–39` Ward, `9` ICU): buy `144` (`SL 81` or `184.5`?) -> `225, 324`; or reversal at `36` (`SL 9`).
- **[Automation Assessment]:** Contradiction `C-02` on Weekly SL (`81`/`144` full yellow square vs `(225+144)/2 = 184.5` midpoint at `part2 00:27:19`) must be locked before coding.

#### S-35: Option Selling "Brahmastra" (`15m FS` + `(3n)^2`)
- **Source:** `Session_9_options_part1.mp4` (`00:39:25`, `01:22:14–01:29:49`), `frame_042` | **Category:** **4 – Not Suitable / Insufficient Evidence**
- **[Instructor Statement]:** `15m` option chart with `Fortune Signals` (`G-Sell` enabled). Short broken square (e.g., `225` under `324`) when `15m FS` confirms sell; `15m`-close SL 1 yellow square above (`324`); ride decay down `144 -> 81 -> 36 -> 9 -> 0`.
- **[Automation Assessment]:** Blocked by private `Fortune Signals G-Sell`.

#### S-36: Expected Move Range Calculation (`range_calc_scripts`)
- **Source:** `Session_9_options_part1.mp4` (`01:00:24–01:10:44`, `01:41:04`), [range_calc_scripts](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/range_calc_scripts) | **Category:** **1 – Automation Ready** (Range / Target Module)
- **[Instructor Statement]:** $\text{EM} = P_{\text{close}} \cdot \frac{\text{INDIAVIX}}{100} \cdot \sqrt{\frac{\text{DTE}}{360}}$ (`DTE = 5` Weekly, `DTE = 30` Monthly). $\text{High Range} = P + \text{EM}$, $\text{Low Range} = P - \text{EM}$, $\text{Step} = \text{round}(\text{EM})$, $\text{Bull T1..T3} = \text{round}(\text{High Range}) + \{1,2,3\}\cdot \text{Step}$, $\text{Bear T1..T3} = \text{round}(\text{Low Range}) - \{1,2,3\}\cdot \text{Step}$. Weekly claimed to touch High or Low Range ~95% of weeks (`01:43:02`).
- **[Automation Assessment]:** Complete verified Pine Script v5 source code is in `lecture_videos/range_calc_scripts`. Ideal boundary/regime filter for weekly & monthly Nifty options.

#### S-37: Intraday Square Number Options Strategy (`n^2` Table + 3-Step Midpoint Closing SL)
- **Source:** `session_9_option_part2.mp4` (`00:01:07–00:15:55`, `00:29:00–00:41:50`), `Session_10` (`01:29:41`), `frame_011`, `intraday s & c` | **Category:** **1 – Automation Ready**
- **[Instructor Statement]:**
  - *Strike Selection:* Nearest strike to Day Open (`x50` strikes explicitly **allowed** intraday, `00:03:01`, e.g., `24,128 -> 24,150`).
  - *Entry:* Mark first `15m` (or `5m`) candle H/L on Spot & Option. On breakout close beyond range, enter on Option chart at nearest integer square $S_k = k^2$ (`9, 16, 25, ..., 81, 100, 121, 144, 169, 196, 225...`, `00:04:30`, `00:08:44`).
  - *Exact SL Formula (`frame_011` col M):*
    $$\text{SL} = \frac{S_k + S_{k-3}}{2} \quad (\text{long}), \qquad \text{SL} = \frac{S_k + S_{k+3}}{2} \quad (\text{short})$$
    E.g., buy at `144` ($12^2$) -> 3 steps back = `81` ($9^2$) -> $\text{SL} = (144+81)/2 = 112.5$. Strictly **candle-close basis** on execution TF (`00:30:26`, *never hard broker touch-SL*).
  - *Targets & Exit:* Next **3 consecutive squares** $S_{k+1}, S_{k+2}, S_{k+3}$ (limit exits `1` lot per target, `00:08:33`, `00:40:28`), hard intraday exit at **`15:15`** (`00:40:00`).
- **[Automation Assessment]:** **#1 Prime Option-Chart Intraday Engine.** 100% deterministic math verified directly from `VOLATALITY CALCULATOR` Excel formulas + live demo (`NIFTY 24,150 CE`/`PE`). Needs historical Nifty Options `5m`/`15m` OHLC + Spot `5m`/`15m` OHLC to backtest.

#### S-38..S-41: Degree Gann, Coma, `432` & Cube Numbers (`session_9_option_part2.mp4`)
- **S-38 (Degree Gann `<= ₹144` / Stocks `< ₹500–₹1,000`, `00:54:06–01:08:28`, `frame_031`):** Grid `1,1,1,1 | 2,3,4,5 | 6,7,8,9 | 11,13,15,17 | 19,21,23,25 | 28,31,34,37...` up to `145` (`45°/90°/135°/180°` increments). Buy level $i$ -> SL $= L_{i-2}$ (`15 -> 11`), Targets $= L_{i+2}, L_{i+4}, L_{i+6}$ (`15 -> 19, 23, 28`). Above `144`, switch to Squares (`S-37`/`S-33`). -> **Cat 2** (`DEGREE GANN` Excel sheet has `#REF!` from row 38; relies partly on `15m FS`).
- **S-39 ("Coma" `₹3` Zero-to-Hero `₹0.80` Hard SL, `01:03:26–01:10:39`):** Contrarian expiry buy at `₹3` when monthly expiry = month/quarter-end + `15m FS` confirm; hard broker SL `₹0.80` (`"Rs.80"` ASR corrected); targets `9, 23, 29–33, 36` -> **Cat 4** (~once/year + `FS` + discretion).
- **S-40 ("Five Imp Numbers" `432`-Multiples from `144`, `01:10:42–01:39:25`, `frame_048`):** Origin `144` (`72`, `288`), then `432, 864, 1296, 1728, 2160...` (`+432`). Target next level $L_{k+1}$; SL = $(L_k + L_{k-1})/2$. -> **Cat 2** (exact `432` grid clear, other 4 "Imp Numbers" withheld and no standalone TF/trigger specified).
- **S-41 (Cube Numbers `(3k)^3`: `27, 216, 729...`, `01:23:00`):** -> **Cat 4** (instructor explicitly forbids using Cubes for routine options `01:23:25`).

---

### Group F — Financial Astrology (`session_10_Astro.mp4`) & Intraday Digit-Sum Combo (`Session_11_Combo.mp4`)

#### S-42..S-46: Financial Astrology & Fractals (`session_10_Astro.mp4`)
- **S-42 (Planetary Revolution Bar Cycles `88`/`225`/`84` via ZigZag, `00:10:11–00:19:34`):** -> **Cat 3** (`ZigZag` swing choice subjective; bar-vs-day `C-13` & `Jupiter 144` unexplained).
- **S-43 (Solar/Lunar Eclipse `1D` Breakout, Last 3 H/L, `±1d`, `00:19:35–00:26:12`):** -> **Cat 2** (event-day `O=H`/`O=L` intraday useful, requires ephemeris list & positional SL spec).
- **S-44a (Retrograde/Direct, Aspects & Double/Triple Ingress, `00:26:43–00:45:25`):** -> **Cat 4** (missing `Astro dates for 2026` workbook).
- **S-44b (Moon `27.3`-Day Harmonic Dates from `01-12-22` Top & `20-03-23` Bottom, `00:45:52–00:51:03`):** -> **Cat 2** (arithmetic calendar date generator `n * 13.65d`, ~2 convergence dates/mo on `NIFTY`, macro date-filter only).
- **S-44c (Gold Mars Retrograde & `Amavasya/Ekadasi` Tue/Fri Filter, `00:52:40–01:04:22`):** -> **Cat 2** (never trade blind; requires `15m` or `30m` gap-day price breakout; `Mercury R` `C-12` contradiction).
- **S-45 (Panchak `Aquarius–Pisces` 5-Day Breakout + Exact Fib Ladder, `01:06:44–01:11:44`, `frame_051`):** Wait out 5 Panchak days -> mark `[L, H]` (`DIFF = H - L`) -> breakout close targets $H \pm \{1.000, 1.272, 1.618, 2.058, 2.618\} \times \text{DIFF}$ valid until next Panchak -> **Cat 2** (exact Fibonacci target math, requires lunar ephemeris & explicit SL rule).
- **S-46 (Double Williams Fractal `5`-Bar Candle, `01:21:34–01:24:53`):** -> **Cat 4** (explicitly deprecated by instructor *"nowadays we are not using"*).

#### S-47a: Intraday Opening-Price Digit-Sum Timing Candle ("Combo Candle")
- **Source:** `Session_11_Combo.mp4` (`00:00:44–00:39:59`), `frame_007`, `frame_018`, `frame_020`, [intraday timing cabdle for members.xlsx](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/intraday%20timing%20cabdle%20for%20members.xlsx) | **Category:** **1 – Automation Ready**
- **[Instructor Statement]:**
  - *Timeframe & Assets:* Strictly **`5m` chart ONLY**. Valid on `NIFTY`, `BANKNIFTY`, `FINNIFTY`, and high-momentum F&O stocks (`DIXON`, `AMBER`, `ABB`, `ULTRACEMCO`); avoid slow stocks (`DABUR`, `ITC`, `HINDUNILVR`, `RELIANCE`, `HDFCBANK`, `00:19:54`).
  - *Digit-Sum Step (`09:07` IST pre-open):* Compute integer-part digit sum $N_{\text{int}}$ and full decimal digit sum $N_{\text{dec}}$.
    - **Combo Type 1 (`.00` / No Decimal):** $N_{\text{int}} = N_{\text{dec}}$ -> **"Must-trade day"** (~2–3x/mo `NIFTY`, ~16/20 days stocks).
    - **Combo Type 2 (Double):** $N_{\text{dec}} = 2 N_{\text{int}}$ -> use $N_{\text{dec}}$.
    - **Non-Combo:** Ignore $N_{\text{int}}$, use **only $N_{\text{dec}}$** (`00:18:24`, `00:36:59`).
  - *Mid-Day Single-Bar Scaling (`[30..40]` of 75 bars):* Scale to pick **1 bar** leaving >= 2.5h before `15:15`: $<10 \Rightarrow \times 4$ (or $\times 5/\times 6$ if `6`), $<15 \Rightarrow \times 3$, `16–25` $\Rightarrow \times 2$ (or `25` direct / `50`). Count `K` bars from `09:15` (`frame_007`: `09:15 + 25 bars = 11:20`; `frame_020`: `+32 bars = 11:55`).
  - *Execution:* Mark Bar `K` H/L -> 5m close beyond + **retracement** -> `Buy Call` / `Buy Put`; SL = recent swing H/L; if SL hits, allow reverse on opposite breakout of **Bar `K` only** (`00:26:11`). Targets via `POB` (if Bar `K` tiny, pair with prior swing `S-13` or hold to `15:15`, `00:34:10`). Optionally exit/reverse at `2K` cyclic line (`50th` bar, `00:03:23`).
- **[Automation Assessment]:** **100% deterministic timing-candle engine.** Best paired with `POB` (`S-12`/`S-13`) for targets + `S-37` (`n^2`) or Spot ATM execution for Nifty intraday options.

#### S-47b..S-49: Secret Mega Combo & Positional Cyclic Lines (`Session_11_Combo.mp4`)
- **S-47b (Mega Combo `S-47a` + Secret Evening `Advanced Gann` Window, `00:30:12–00:32:32`, `frame_040`):** -> **Cat 4** (evening window derivation explicitly withheld: *"even if you give me 1 lakh, I will not teach"*).
- **S-48 (Positional BankNifty `9`-Day Combo Cyclic `17 Jul 13:05–13:10` & `27 Jul 15:20–15:25`, `00:40:00–00:42:51`):** -> **Cat 2** (`BANKNIFTY` only, fixed 5m anchors given, lacks SL/target rules & `"4th cycle"` phrase unclear).
- **S-49 (Positional Nifty `369` `1D` `19 Oct 21 / 20 Dec 21 / 18 Jan 22` & Gold `126`-Bar God Cyclic Lines, `00:42:56–00:47:01`):** -> **Cat 4** (missing `"Advanced Cyclic Line"` 3-point tutorial video + `XAUUSD` out of scope for Nifty).
