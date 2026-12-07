# Trading Concepts Knowledge Base

This knowledge base consolidates every non-standalone technical concept, mathematical model, market-structure rule, option mechanic, and risk principle taught across the 10 analyzed lecture videos (`Session_2` through `Session_11`). Only concepts explicitly taught in the curriculum are included, with exact `video + timestamp` citations.

---

## 1. Price Action & Market Structure Concepts

### 1.1 "Genuine" Close vs. Wick Fakeouts (`Session_2`, `session_5_POB`)
- **Genuine Confirmation:** A breakout or indicator signal is **never acted upon on touch or intrabar pierce alone**; a candle on the observation timeframe must **close** beyond the trigger level (`Session_2 00:07:23`, `session_5_POB 00:11:48`, `Session_11_Combo 00:03:11`).
- **Trap Reversal (`FSB` / "Sixer Ball"):** When a directional breakout prints a signal without achieving a genuine close and instead closes back beyond the opposite side of the trigger candle (`Session_2 00:13:28`), or gaps/snaps sharply through an S/R box (`session_8_FOREX 01:13:21`), trend-failure momentum triggers an immediate counter-trade.

### 1.2 Mandatory Retracement ("Purity" Principle)
- **Rule:** After a candle closes beyond a Timing Candle High/Low, `POB Decider`, Blue Line, or `50%` Cycle Midpoint, wait for price to **retrace back into the breakout boundary** before entering (`Session_2 00:07:33`, `session_4 00:31:57`, `session_5_POB 00:16:02`, `session_7 01:27:35`, `session_8 00:13:08`).
- **Purpose:** Dramatically compresses stop-loss distance and filters false chase entries; if no retracement occurs, skip the entry (or, in discrete setups like `1Hr TPS`, fall back only via lower-TF `5m` trigger `Session_6 00:24:08`).

### 1.3 Candle-Close Stop-Loss vs. Touch Stop-Loss
- **Indian Indices & Options Rule:** Both `POB` (`session_5_POB 00:12:14`, `00:36:44`; `session_8 02:38:16`) and Option Square numbers (`session_9_option_part2 00:30:26`) evaluate SLs strictly on **candle close beyond SL** on the active execution timeframe. Do *not* place hard touch-SLs in the broker on `n^2` options (exceptions: `₹0.80` hard SL on `₹3` "Coma" expiry trades `session_9_p2 01:05:40`, and mandatory **system SLs** on leveraged Forex in `session_7_FOREX 01:31:59`).

### 1.4 `Open = High` (`O=H`) and `Open = Low` (`O=L`)
- **Interpretation:** On opening `5m` candles (`09:15–09:20`), 1st day of a month, or major Astro dates (`session_4 00:55:22`, `Session_6 00:02:11`, `session_10 00:43:27`), `O = H` (zero or tiny `1–2` pt upper wick in Index, `Session_6 00:11:52`) implies sellers controlled from tick 1 ("top made" — forbid longs / allow Call selling); `O = L` implies "bottom made".
- **Short-Covering Flip (`Session_6 00:04:14–00:05:21`):** If a later `15m` candle decisively **closes above an `O=H` high** (or below `O=L`), trapped sellers cover and drive a strong breakout move.

### 1.5 Inside Bar ("Mother & Child") & 30m Range Exhaustion
- **Inside Bar Compression (`session_4 01:06:48`):** When Candle 2 lies completely inside Candle 1 ($H_2 \le H_1$ and $L_2 \ge L_1$), risk shrinks from `60–150` pts to `~20` pts.
- **Exhaustion Filter (`session_4 01:08:31`, `trend_change.png`):** On NSE gap days, if the first `30m` range exceeds **`150 pts` (`NIFTY`)** or **`250 pts` (`SENSEX`)** (or `> 1.5%` on `15m` per `trend_change.png`), intraday fuel is exhausted -> **skip trading**.

### 1.6 Opening Price as Temporal Dictator & `RTH` vs. `ETH`
- **Opening Price Energy (`session_4 01:41:59`, `Session_11 00:24:47`):** Period opens (Year Jan 1, Quarter Jan/Apr/Jul/Oct 1, Month Day 1, Week Mon, Intraday `09:07` pre-open) act as equilibrium pivots (bullish above, bearish below) and dictate `Session_11`'s digit-sum timing bar.
- **Note on `"ONM"` Ambiguity:** The acronym **`ONM`** means three distinct things across lectures: (1) Raw Period Opening Price (`session_4 01:41:59`), (2) `POB` level $H + 0.146R$ (`pob_trading_view_Scriipts`), and (3) a proprietary pre-computed stock monthly level (`ONM & DECIDER FOR AUG 2026.xlsx`, `session_4 02:15:26`).
- **Chart Session Mode (`RTH` vs. `ETH`):** `Session_2` (`00:05:20`, `00:15:36`) uses **`RTH`** for intraday `FS` and **`ETH`** for positional `FS`, whereas `Session_6` (`00:14:52`) and `Session_9` mandate **`RTH`** for `1Hr TPS` and `1H` / `30m` options.

---

## 2. Volatility, Mathematical Grids & Quantitative Models

### 2.1 Daily Contraction-to-Expansion (`VOLATATLITY CAL`)
- **Formula (`Session_9_options_part1 00:02:45`, `VOLATALITY CALCULATOR` XML):**
  $$D_{\%} = \frac{\text{INDIAVIX}}{\sqrt{365}}, \qquad \text{Expected Daily Range} = P_{\text{yr}} \times \frac{D_{\%}}{100}$$
- **Concept:** Option buyers lose in contraction. Only deploy aggressive directional buying after **2–3 consecutive daily candles** print `High - Low < Expected Daily Range` (`~130 pts` for `NIFTY` at `VIX=9.475`), anticipating expansion on Day 3–4 (`00:04:32`).

### 2.2 Expected Move (`range_calc_scripts`)
- **Formula (`Session_9_options_part1 01:00:24`, `range_calc_scripts`):**
  $$\text{EM} = \text{Close} \times \frac{\text{INDIAVIX}}{100} \times \sqrt{\frac{\text{DTE}}{360}} \quad (\text{DTE}=5 \text{ Weekly},\; 30 \text{ Monthly})$$
  - $\text{Range} = [\text{Close} - \text{EM},\; \text{Close} + \text{EM}]$; $\text{Step} = \text{round}(\text{EM})$; targets extend $\pm 1, 2, 3 \times \text{Step}$.
  - Instructor states Weekly hits `High` or `Low Range` **~95%** of the time, while Monthly tends to oscillate inside `High/Low Range` unless an outsized trend breaks it (`01:43:02`). *(Note `365` in `2.1` vs `360` here.)*

### 2.3 Purity of Breakout (`POB`) Ratio Scale (`pob_trading_view_Scriipts`)
For any validated anchor `[L, H]` with $R = H - L$:
- **Breakout Gates:** $\text{ONM} = \pm 0.146R$, $\text{Decider} = \pm 0.236R$, $\text{SL} = \mp 0.236R$ (symmetric inside anchor).
- **8 Targets (`T1..T8`):** Exact code coefficients `+0.876, +1.460, +1.416, +2.360, +2.190, +2.774, +3.540, +4.484 × R` (`T3 < T2` and `T5 < T4` anomaly preserved from Pine Script). `T3`/`T4` emphasized for intraday profit-booking.

### 2.4 Hierarchy of Number Grids (`Session_8`, `Session_9 Part 1 & 2`)
| Grid | Exact Numbers | Primary Scope | SL & Target Mechanism |
|------|---------------|---------------|-----------------------|
| **Intraday Squares** | $n^2$: `9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225...` | Intraday Option premiums `5m`/`15m` | SL = `(Entry + Sq 3 steps opposite)/2`; Targets = next 3 squares (`S-37`) |
| **Yellow Squares (Square-of-3)** | $(3n)^2$: `9, 36, 81, 144, 225, 324, 441, 576, 729, 900, 1089, 1296...` | Monthly `1H` & Weekly `30m` options; High Stocks (`> ₹3,000`) | "Hospital Zones": `144` Home, `81` Ward, `36` ICU, `9` Coma, `<9` Mortuary (shifted in Weekly: `81` Bull, `36` Ward, `9` ICU) |
| **Static Gann Square of 9** | `9, 25, 49, 64, 81, 121, 169, 225` × $10^k$; Dynamic $(\sqrt{P}\pm 2)^2$ | `1D` Equities, Crypto, `XAUUSD`, Index | Level-to-level S/R; 3–4 retests weaken defense (`session_8`) |
| **Degree Gann (`45°/90°/135°/180°`)** | `1,1,1,1 | 2,3,4,5 | 6,7,8,9 | 11,13,15,17 | 19,21,23,25 | 28,31,34,37...145` | Options `<= ₹144`, Stocks `< ₹500–₹1,000` | `-2` steps SL / `+2, +4, +6` targets (`session_9_p2`) |
| **432 Multiples (`Five Imp`)** | `144` (`72`/`288`), then `432, 864, 1296, 1728, 2160...` | Universal Index (`SENSEX`), Gold, Stocks | 50% midpoint SL; next `+432` target (`session_9_p2`) |
| **Cube Numbers** | $(3k)^3$: `27, 216, 729, 1728, 3375... 59319... 157464` | Macro Index / Mutual Funds / `BTCUSD` bottoms & tops | **Forbidden** for routine options (`session_9_p2 01:23:25`) |

---

## 3. Options Trading Mechanics (Instructors' Framework)

1. **Rejection of Classical Option Metrics (`Session_9 Part 1 00:00:16`, `Part 2 01:02:32`):**
   - Curriculum deliberately **does NOT teach Option Chain OI, PCR, IV percentiles, Greeks (Delta/Gamma/Theta modeling), spreads, iron condors, or straddles/strangles**. Instead, option premiums are traded via Spot breakouts + fixed numerical premium grids ($n^2$, $(3n)^2$, Degree Gann).
2. **Strike Selection by Horizon:**
   - **Positional (Weekly / Monthly):** Strictly **`100`-increment rounded strikes** (`24,000`, `24,200`) nearest prior close; **avoid `x50` strikes** (`Session_2 01:14:30`, `Session_6 00:45:04`, `session_9_p2 00:03:28`). Re-center strike after the **15th of the month** (`Session_9_p1 00:58:52`), or roll to next-month ATM around the **18th–20th** (`Session_2 01:18:41`).
   - **Intraday / Near-Expiry (`<= 2 DTE`):** **`x50` strikes ARE permitted** (`24,150`, `23,950`) (`session_9_p2 00:03:01`, `Session_10 01:27:57`).
3. **Spot ("Mother") vs. Option ("Baby") Cross-Check (`Session_9_p1 00:41:10`, `part2 00:18:29`, `Session_10 01:27:24`):**
   - Theta decay frequently causes an ATM Call to dip below its own opening candle even while Spot stays bullish. Rule: **never switch to buying the Put unless Spot breaks bearish AND the Put option breaks above its own trigger candle** (prefer shorting the weak Call or waiting).
4. **Liquidity Exclusion (`Session_6 01:22:38`, `session_4 00:29:14`):**
   - Avoid illiquid commodity options (MCX Crude/Gold options) and low-volatility defensives (`ITC`, `DABUR`, `HINDUNILVR`, `RELIANCE`, `HDFCBANK`, `PETRONET`); focus on `NIFTY`, `BANKNIFTY`, and high-beta F&O names (`DIXON`, `BSE`, `HAL`, `MAZDOCK`, `ABB`).

---

## 4. Time Cycles, Financial Astrology & Seasonality

1. **Asset Priority Hierarchy (`session_8_FOREX 00:03:49`):**
   - **Equities:** #1 = IPO / Listing Anniversary Date -> #2 = Price-to-Time `%` / Static Gann.
   - **Indices (`NIFTY`, `BANKNIFTY`):** #1 = **Astro Time Cycles** -> #2 = Gann Static / `WDC` / Solstice (`21 Mar/Jun/Sep/Dec`) / Anniversary.
2. **Astrological Principles Taught (`session_10_Astro`):**
   - **Outer > Inner Planets:** Jupiter, Saturn, Uranus, Neptune, Pluto drive sustained trends vs. short reversals from Mercury/Venus/Mars (`00:04:46`).
   - **Calendar & Day Rules:**
     - **Anniversary / Eclipse / Retrograde / Lunar Panchak:** Holiday dates shift to the **next trading day** (`session_8 00:20:57`, `session_10 00:22:51`, `01:08:19`).
     - **`WDC` (`Year_2d - Month`):** Opposite rule — **weekend `WDC` dates are skipped completely** (`session_8 00:50:29`).
     - **Trading Bars vs. Calendar Days:** Planetary `84` / `88` / `225` projections on TradingView measure **trading bars**, whereas `Moon Cycle 27.3` (`13.65d`) & `Price-to-Time %` (`10% -> 10% -> ÷2`) use **calendar days**.
   - **Never Pre-Position Blindly on Astro (`00:03:43`, `00:56:23`, `01:15:18`):** Astro provides ~`70%` historical edge only; confirm direction with `15m` open range (or `30m` on gap days).
3. **Market Seasonality (`session_4 01:58:36`, `session_10 01:12:00`):**
   - Post-2020 `NIFTY` seasonality: March tends toward annual low, December toward annual peak (`session_4`); instructor values historical seasonal pattern analogs (e.g., `Dec 2022 -10.28%` analog -> `Dec 2025 -10.35%`) **higher than standalone Astrology** (`session_10 01:12:13`).

---

## 5. Risk Management, Position Sizing & Trading Psychology

- **Per-Trade Capital Cap (`session_7_FOREX 01:31:59–01:45:38`):** Risk **`1%–1.5%`** per trade (**`2%` hard ceiling**). Explicit drawdown math taught: a `-50%` account loss requires `+100%` return to recover (`01:47:00`).
- **Standard 3-Lot Scaling (`POB_4.png`, `Session_9_p1 00:28:37`, `part2 00:08:33`):** Exit Lot 1 at `T1`, Lot 2 at `T2`, trail Lot 3 SL to `T1` or cost-to-cost (`+$1` FX / entry Indian) until `T3`/`T4` or `15:15` EOD. *(2-lot trail taught in `session_7` FX & `session_8` POB Q&A; 4-lot pyramid taught in `Session_2 FS`.)*
- **Trade-Frequency & Cutoff Caps:** Maximum **3 trades/day** in Timing Candle (`session_4 01:19:20`); **no new entries after `15:15` IST** (`POB_6.png`); intraday square-off by `15:15`.
- **Golden Behavioral Rules:**
  1. **"Never average a losing option"** (`Session_9_options_part1 01:45:57`).
  2. **"One wife, one life"** — commit to one instrument & one strategy for `3–6` months (`Session_2 00:26:22`, `session_4 00:26:00`, `session_8 03:00:03`).
  3. **"No Ego" Reversal** — if candle close violates your side of a timing candle / Sixer Ball, flip immediately instead of hoping (`session_7 02:18:30`, `Session_11 00:26:11`).
