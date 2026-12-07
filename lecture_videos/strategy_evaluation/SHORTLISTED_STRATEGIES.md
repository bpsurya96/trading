# Shortlisted Strategies — Primary, Secondary & Deferred Analysis

This report isolates the **Tier 1 (Primary)**, **Tier 2 (Secondary / Clarification Required)**, **Filter Modules**, and **Deferred / Rejected** strategies under your exact Nifty Intraday Options (`₹50,000–₹1,00,000`, Moderate Risk, Rule-Based CE/PE Buying) profile.

---

## 1. Tier 1 — Primary Research Shortlist (No Proprietary Locks)

| Strategy | Core Mechanism | Why Selected | Key Risk / Watchpoint Before Phase 3 |
|----------|---------------|--------------|--------------------------------------|
| **Strategy A: `S-12` POB Intraday Breakout** (`session_5_POB.mp4`, `pob_trading_view_Scriipts`) | `1D` POB regime filter -> First `5m`/`15m` (or `1m`) candle -> Exact `ONM (±0.146R)`, `Decider (±0.236R)`, `SL (∓0.236R)`, `T1..T8` -> `3m` retest -> `15:15` exit. | 100% open mathematical formulas verified in Pine Script; native NSE `09:15` OHLC; works purely from Spot with ATM/ITM option execution. | `T2 (1.460R) > T3 (1.416R)` & `T4 (2.360R) > T5 (2.190R)` non-monotonic order; Spot-to-Option premium translation & `3m` vs `5m` close latency; `3`-lot affordability. |
| **Strategy B: `S-08` Gap-Up / Gap-Down (Option Buying Branch)** (`session_4.mp4`, `trend_change.png`) | Gap `>= 0.5%` -> First `5m` `O=H`/`O=L` directional block -> `2nd`-bar Inside Bar OR `30m` range `<= 150` pts -> breakout close + retest -> `15:15` exit. | Fully deterministic OHLC logic; handles volatile gap days opportunistically (~4 days/mo) while avoiding opening FOMO traps. | Only **CE/PE buying** is retained in initial scope (seller branch evaluated separately & excluded for `₹50k–₹1L` margin); `O=H` zero-wick vs `1–2` pt tolerance (`C-04`); half-candle vs full-candle SL option. |
| **Strategy C: `S-37` Intraday Options Square Numbers** (`session_9_option_part2.mp4`, `intraday s & c`) | Select nearest `50`/`100` Nifty strike -> First `15m`/`5m` breakout on Spot & Option -> Buy Option at integer square $S_k = k^2$ -> Closing SL $(S_k + S_{k-3})/2$ -> `3` consecutive square targets -> `15:15`. | Only standalone **option-chart native** strategy with open math (`intraday s & c`); explicitly accounts for option premium scaling without Spot-point confusion. | Requires historical Nifty Options `5m`/`15m` OHLC; `3`-lot partial exit unaffordable at `₹50k` (`65`-lot); low-premium edge case when entry $< 16$ (`3` steps back hits $0$). |
| **Strategy D: `S-47a` Intraday Combo Timing Candle** (`Session_11_Combo.mp4`, `intraday timing...xlsx`) | `09:07` pre-open digits -> $N_{\text{int}}, N_{\text{dec}}$ -> `.00` / `2×` Combo flag -> scale $K \in [30..40]$ (`5m`) -> Mark Bar `K` H/L -> `5m` close + retest -> swing SL / `POB` targets -> `15:15`. | Objective arithmetic pre-market timing algorithm (`=SUM(MID(...))`); opportunistic midday trade design (waits calmly till bar `30–40`). | **Hard data blocker:** historical NSE **`09:07` pre-open** ticks are absent from standard OHLC datasets; `"recent swing"` SL needs formal definition; `AMBER` live display discrepancy noted (fixed in distributed `.xlsx`). |

---

## 2. Volatility & Context Filter Modules (`Strategy E`)

- **`S-31` Yearly Volatility Contraction Filter (`VOLATATLITY CAL`):** Computes daily range threshold $P_{\text{Dec31}} \times (\text{INDIAVIX}/\sqrt{365})/100$ (~`129.6` pts at VIX `9.475`) to detect 2–3 tight contraction days before expansion. **Evaluated strictly as an optional regime gate**, not an entry trigger.
- **`S-36` Expected Move Range (`range_calc_scripts`):** Computes $\text{Close} \times (\text{VIX}/100) \times \sqrt{\text{DTE}/360}$ (`DTE=30` monthly default; `DTE=5` weekly adaptation in lecture). **Evaluated strictly as an intraday exhaustion/range context gate** — not a guaranteed profit target, and note script defaults (`1M`, `use_prev_month=true`) require explicit adaptation for intraday use.

---

## 3. Tier 2 — Secondary Candidates Reviewed (`Section 5`)

These strategies contain no proprietary code locks, **but are NOT promoted automatically to Tier 1** until their unresolved ambiguities or missing Session 3 context are settled:

1. **`S-07` "No-Loss" Fixed `5m` Timing Candle (`09:45–12:30`):** Clean intraday exclusion of opening `30m` ("mentals") & closing `30m` ("donkeys"), max `3` trades/day, `15:15` exit. *Blocked from Tier 1 because:* (a) no criterion selects which of the 33 candles (`09:45–12:30`) to lock without look-ahead bias, (b) `"recent swing H/L"` SL lacks an algorithmic pivot rule, and (c) standalone targets are omitted. Structurally superseded by **`S-47a`** (algorithmic timing bar selection) + **`S-13`** (POB targets).
2. **`S-10` God Strategy NSE (`09:15–09:16` `1m`, `<= 70 pts`):** Objective `09:15` `1m` anchor & `<= 70 pt` range cap. *Blocked from Tier 1 because:* original **Session 3** is missing from the repo; official `"recent swing H/L"` SL conflicts with student `1m`-box SL (`C-10`); gap-day handling (`"ignore gap-up/down"`, `session_4 01:24:36`) is ambiguous; `1m` spread/whipsaw risk on Nifty options is high.
3. **`S-11` Guru Strategy NSE (`11:39–11:40` `1m`):** Fixed `11:39` `1m` bar. *Blocked from Tier 1 because:* original **Session 3** is missing; zero max-range filter, SL conflict (`C-10`), and no standalone profit target rule.
4. **`S-13` POB Timing Candle + Prior Swing Expansion:** Feeds `(Timing H/L, Recent Meaningful Swing L/H)` into `POB` whenever a timing candle is too narrow (`session_5 00:37:06`, `Session_11 00:34:10`). *Role:* Promoted solely as an **optional target-calculation sub-module inside Configuration 4 (`S-47a`)** once `"Recent Meaningful Swing"` is coded via an objective $N$-bar lookback or prior-session extreme.
5. **`S-18` `O=H` / `O=L` First `5m`/`15m` Standalone:** Non-gap directional filter + `15m` close short-covering flip (`Session_6 00:02:11`). *Role:* Retained only as an **optional overlay** inside `S-08` (`Config 3`) because standalone target/SL distances are undefined and `0`-wick vs `1–2` pt index tolerance (`C-04`) must be fixed.
6. **`S-32` Mechanical Strike Selection (`how to select strike prices`):** Positional `100`-pt rounding (`Session_2/6/9`) vs intraday `50`-pt nearest ATM (`Session_9_p2 00:03:01`, `C-07`) is clear. However, the OTM `AGGRESSIVE`/`CONSERVATIVE` vs `MEDIAM`/`HERO ZERO` formula swap (`/2, /10, /2, /2` vs `/2, /10, /2` vs `/5`, `C-03`) makes the OTM part unusable until resolved. Only **nearest ATM / 1-step ITM (`50`-pt grid)** is recommended for Tier 1 testing.

---

## 4. Deferred & Rejected Categories — Justification

- **Proprietary Closed-Source Indicators (`S-01`–`S-06`, `S-16`, `S-19`, `S-20`, `S-35`, `S-39`):** `Fortune Signals v3/v6` (`Buy`, `Sell`, `Blue Line`, `MGC`, `FSB`) and `1Hr TPS 2` are private TradingView scripts whose underlying mathematical equations are never disclosed (`KNOWLEDGE_GAPS.md` §2). They cannot be independently audited, coded, or backtested in Python.
- **Explicitly Withheld Formulas (`S-09b`, `S-40`, `S-47b`):** Static monthly stock `ONM & Decider` (`"this number i will not teach"`), evening `Advanced Gann` timing windows (`"even if you give me 1 lakh"`), and 4 of the "5 Imp Numbers" are incomplete by design.
- **Subjective Discretionary Visual Rules (`S-15`, `S-29`, `S-42`):** Selecting "predominant outer vs internal ZigZag++ swings" (`S-15`, `C-09`), dynamic `10^k` Gann scaling + "3–4 retest exhaustion" (`S-29`), or planetary ZigZag swings (`S-42`) cannot be executed deterministically without subjective discretion.
- **Incomplete Files & Deprecated/Corrupt Rules (`S-27b`, `S-44a/c`, `S-46`, `S-38`, `S-49`):** `TIME CYCLE EXCEL SHEET 2 (1).xlsx`, `Astro dates for 2026.xlsx`, and `Advanced Cyclic Line` are absent from `lecture_videos/`; `DEGREE GANN` has `#REF!` errors after row 38; `S-46` (Double Fractal) is deprecated by the instructor.
- **Non-Nifty / Non-Intraday / Capital-Incompatible Strategies (`S-14`, `S-21`–`S-28`, `S-33`, `S-34`, `S-41`, `S-43`, `S-45`, `S-48`):** FX/Gold/Silver market hours (`03:30/06:30/12:30/19:00` IST) do not exist on NSE; macro `1D`/monthly/annual strategies require forbidden overnight holds; naked option selling (`S-08 sell`, `S-35`) violates `₹50,000–₹1,00,000` capital & moderate risk constraints; Cube numbers (`S-41`) are explicitly forbidden for routine options.
