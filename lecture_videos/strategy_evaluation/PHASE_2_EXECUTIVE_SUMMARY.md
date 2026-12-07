# Phase 2 Executive Summary — Nifty Intraday Options Research & Formalisation

**Project:** Automated Nifty Intraday Options Trading System (`https://github.com/bpsurya96/trading`)  
**Scope:** Phase 2 Strategy Evaluation, Mathematical Validation, Options Execution Audit & Formalisation  
**Status:** Strictly research & documentation — **zero** trading bot code, broker connections, live trades, or historical backtests executed.  
**User Profile Constraints:** Nifty Options | Intraday (`15:15` exit, zero overnight) | Capital **₹50,000–₹1,00,000** | Moderate Risk | Opportunistic (no forced daily trades) | Rule-Based CE/PE Buying Primary Scope.

---

## 1. Key Findings of Phase 2 Evaluation

1. **A Small, Auditable Core Exists Inside the 49-Variant Curriculum:**
   Out of 49 Phase 1 strategy variants across 10 lectures, only **4 standalone intraday strategies** (`S-12` POB Intraday Breakout, `S-37` Intraday Square Numbers, `S-08` Gap-Up/Gap-Down Inside Bar / `30m` Range, `S-47a` `09:07` Opening-Price Digit-Sum Combo) and **2 volatility/range context filters** (`S-31` Yearly VIX Daily Contraction, `S-36` Expected Move Range) are completely free of private indicators, missing Excel workbooks, or undisclosed rules.
2. **Option Buying vs. Option Selling Separation (`₹50k–₹1L` Reality):**
   Naked option selling (`S-08` `Sell Call`/`Sell Put`, `S-35` Brahmastra) requires full SPAN + exposure margin per lot (`>₹60,000–₹1,00,000+` per single Nifty lot dynamically) and carries tail/gap-risk incompatible with a moderate `₹50,000–₹1,00,000` intraday account. Defined-risk **CE/PE buying** is therefore the correct primary research track; selling should only be revisited separately using hedged spreads if ever pursued later.
3. **Critical Lot-Size & 3-Lot Sizing Constraint Found:**
   The instructor's universal **"minimum 3 lots"** scaling rule (`POB_4.png`, `Session_9_p2`) breaks moderate risk controls on ₹50,000–₹1,00,000 capital. Using the `65`-unit lot size present in the instructor's `VOLATALITY CALCULATOR` workbooks (`144 × 65 = ₹9,360` per lot; `225 × 65 = ₹14,625` per lot), buying `3 lots` deploys `₹28,080–₹43,875+`, and a standard 3-step midpoint SL at `144 -> 112.5` (`31.5 pts`) risks **`₹6,142.50` (`12.3%` of ₹50k / `6.1%` of ₹1L)**. Phase 3 backtesting must evaluate `1`-lot and `2`-lot adaptive sizing (`<= 1%–2%` planned risk), and look up historical contract lot sizes per date.
4. **Two Structural Math / Data Findings Verified Independently:**
   - **`POB` Non-Monotonic Targets (`pob_trading_view_Scriipts`):** `T2 = 1.460R > T3 = 1.416R` and `T4 = 2.360R > T5 = 2.190R` arise from interleaving two base-factor ladders (`0.146` `ONM` vs `0.236` `Decider` multiplied by `6, 10, 15, 19`). Both raw script order and ascending price order must be preserved/tested explicitly so automation does not misfire limit exits.
   - **`S-47a` (`09:07` Pre-Open Data Bottleneck):** Historical Nifty Spot **`09:07` pre-open tick** is rarely stored in standard `1m`/`5m` OHLC vendor feeds (which begin at `09:15`). `S-47a` therefore cannot be accurately backtested on standard `09:15` bars unless a dedicated NSE pre-open/bhavcopy-open archive is verified; a fallback research track can examine whether `09:15` Open produces different digit sums (explicitly logged as a strategy deviation, not claimed equivalent).
   - **Spot-Signal to Option-Premium Translation (`S-12` / `S-08` / `S-47a` vs. `S-37`):** Spot point targets (`POB T1..T8`) do **not** map 1:1 to option premiums due to Delta (`0.35–0.65`), Gamma, Theta decay, and IV shifts; Option-chart confirmation (`S-37`) vs direct ATM/ITM buying require separate backtests.

---

## 2. Final Recommendations (Section 12 Summary)

1. **Strongest Standalone Strategy for Initial Nifty Research:** **Strategy A — `S-12` POB Intraday Breakout (`5m`/`15m` -> `3m` retest)** using the exact [pob_trading_view_Scriipts](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/pob_trading_view_Scriipts) formula. It has 100% open math, clear invalidation (`Decider` + `SL`), builds cleanly on NSE `09:15` OHLC data without requiring special `09:07` pre-open archives, and aligns cleanly with ATM/ITM intraday CE/PE execution.
2. **Strongest Alternative Strategy:** **Strategy B — `S-08` Gap-Up/Gap-Down (`>= 0.5%`, `O=H`/`O=L`, 2nd Inside Bar or `30m <= 150pt`)** (specifically the Option-Buying breakout branch) as a specialist low-frequency module (~4 sessions/month) with defined risk, followed closely by **Strategy C — `S-37` Intraday Options Square Numbers** for option-chart level management (once historical option OHLC is sourced).
3. **Best Option Execution Methodology to Investigate:** **Compare Two Isolated Execution Modes on `S-12`/`S-08`:** (a) **Direct Spot-Signal -> Slight-ITM/ATM Liquid Option** (`Delta ~0.50–0.65`, nearest `50`-multiple intraday strike with `1–2` days+ to expiry or rolling to next weekly on expiry afternoon), vs. (b) **Spot Trigger + `S-37` Option-Chart Square Level & Midpoint Closing SL**, capturing bid-ask spread and `5m` vs `1m` close-basis execution slippage.
4. **Do `S-31` and `S-36` Add Measurable Value as Filters?** Neither has proven statistical value yet — both must be treated strictly as **optional Phase 3 A/B test hypotheses** (e.g., does `S-31` contraction filtering improve `S-12` win-rate, or does it over-filter good trend days? Does `range_calc_scripts` `DTE=5` weekly Expected Move help flag exhausted trend legs when adapted from its default `1M`/`DTE=30` inputs?).
5. **Does `S-47a` (Combo Timing Candle) Deserve Inclusion?** **Yes — in Tier 2 / Configuration 4**, contingent purely on whether reliable historical **`09:07` pre-open quotes** are verified first. Its digit-sum and `30–40` bar scaling math are objective (and the live `AMBER` display bug is resolved in [intraday timing cabdle for members.xlsx](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/intraday%20timing%20cabdle%20for%20members.xlsx)), but `"must-trade Combo day"` claims remain unproven.
6. **Is a Regime-Based Strategy Selector (`Configuration 5`) Justified Right Now?** **Premature as a live rule; valid only AFTER Phases 3A/3B single-strategy baselines.** Each configuration (`Configs 1–4`) must first show standalone robustness before adding regime switching (`S-31` / `1D POB` / `0.5% Gap`).
7. **Minimum Historical Data Required:** Minimum `2–3+` years of aligned **Nifty Spot `1m`/`5m`/`15m`/`1D` OHLC**, **Daily India VIX**, and **Nifty Weekly/Monthly Options `1m`/`5m` OHLC** across ATM `±5` strikes (`50`-pt step) + historical contract lot sizes (plus `09:07` pre-open quotes if testing `S-47a`).
8. **Most Important Unresolved Questions Before Phase 3:** See Section 3 below and [CONTRADICTIONS_RESOLUTION.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/CONTRADICTIONS_RESOLUTION.md) — chiefly: (1) Spot-only SL vs Option-chart SL (`C-01`), (2) `POB` `T2/T3` & `T4/T5` ordering handling, (3) `1m`/`3m` vs `5m` candle-close latency, (4) `09:07` data availability for `S-47a`, and (5) `1`-lot vs `2`-lot scaling under `₹50k–₹1L` risk caps.

---

## 3. Phase 2 Document Map (`lecture_videos/strategy_evaluation/`)

1. [PHASE_2_EXECUTIVE_SUMMARY.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/PHASE_2_EXECUTIVE_SUMMARY.md) — Overall findings, ranked recommendations & approval gate
2. [STRATEGY_EVALUATION_MATRIX.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/STRATEGY_EVALUATION_MATRIX.md) — Independent audit of all 49 Phase 1 variants
3. [SHORTLISTED_STRATEGIES.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/SHORTLISTED_STRATEGIES.md) — Primary, secondary & deferred classifications with justifications
4. [FORMALISED_TRADING_RULES.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/FORMALISED_TRADING_RULES.md) — Full 20-section pseudocode & separated parameter specs
5. [STRATEGY_CONFIGURATIONS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/STRATEGY_CONFIGURATIONS.md) — Five isolated research configurations (`Configs 1–5`)
6. [OPTIONS_EXECUTION_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/OPTIONS_EXECUTION_ANALYSIS.md) — Strike, expiry, Greeks, liquidity, slippage & SL latency
7. [MARKET_REGIME_ANALYSIS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/MARKET_REGIME_ANALYSIS.md) — Trending, sideways, contraction, high-vol & gap-day behavior
8. [RISK_MANAGEMENT_FRAMEWORK.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/RISK_MANAGEMENT_FRAMEWORK.md) — Conservative `₹50k–₹1L` sizing, drawdown limits & margin separation
9. [FORMULA_VALIDATION_REPORT.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/FORMULA_VALIDATION_REPORT.md) — Numerical proofs matching Pine Scripts & Excel XMLs
10. [CONTRADICTIONS_RESOLUTION.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/CONTRADICTIONS_RESOLUTION.md) — Prioritized resolution plan for all 15 conflicts (`C-01..C-15`)
11. [HISTORICAL_DATA_REQUIREMENTS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/HISTORICAL_DATA_REQUIREMENTS.md) — Dataset matrix, vendor options & `09:07` fallback analysis
12. [IMPLEMENTATION_READINESS.md](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/strategy_evaluation/IMPLEMENTATION_READINESS.md) — Phase 3 engineering readiness & blocker ledger

> [!IMPORTANT]
> **FINAL APPROVAL GATE:** Phase 2 is complete. Do **not** proceed to Phase 3 (Historical Backtesting & Strategy Validation) until the user reviews these specifications, selects initial configurations (`Configs 1–4`), and approves the open clarifications.
