# Implementation Readiness Report — Phase 3 Pre-Flight Gate

This report summarizes exactly what is **ready for Phase 3 historical backtesting code**, what requires **one explicit decision/clarification**, and what **remains unsuitable/deferred**.

---

## 1. Readiness Matrix by Strategy / Component

| Component | Rule Spec Complete? | Math Verified? | Data Blocker? | Ready for Phase 3 Backtest? | Remaining Action Before Coding |
|-----------|---------------------|----------------|---------------|-----------------------------|--------------------------------|
| **`S-12` POB Intraday Breakout (`Config 1`)** | **Yes** | **Yes (`Pine`)** | Nifty Spot + Options `1m`/`5m`/`1D` | **YES (Primary #1)** | Lock sub-variant flags: (`T2/T3` label vs sorted price order, `5m` vs `15m` anchor, `ATM` vs `1-ITM`, `1`-lot vs `2`-lot). |
| **`S-08` Gap-Up/Down Option Buying (`Config 3`)** | **Yes** | **Yes** | Nifty Spot + Options `5m`/`1D` | **YES (Primary #2)** | Test `0`-tick vs `<= 2`-pt wick tolerance (`C-04`) and full-bar vs half-bar SL as explicit flags; exclude naked seller branch. |
| **`S-37` Intraday Square Numbers (`Config 2`)** | **Yes** | **Yes (`Excel`)** | Requires Options `5m`/`15m` OHLC | **YES (Data-Gated on Opt OHLC)** | Apply `S_k >= 25` floor (`k >= 5`) & `₹50k–₹1L` `1–2` lot cap; test `5m` vs `15m` and pull-limit vs breakout fill. |
| **`S-31` & `S-36` Volatility/Range Filters (`Strategy E`)** | **Yes** | **Yes** | `1D` `INDIAVIX` + Spot | **YES (Filter Ablations)** | Test purely as A/B overlay flags (`Off` vs `S-31` vs `S-36 Weekly DTE=5`). Do not ship enabled by default without uplift proof. |
| **`S-47a` Combo Timing Candle (`Config 4`)** | **Yes** | **Yes (`Excel`)** | **Hard Blocker: `09:07` Open** | **CONDITIONAL (Needs `09:07` data + swing SL def)** | Verify whether chosen data source preserves authentic `09:07` pre-open ticks; formalize `"recent swing"` lookback for SL. |
| **`S-13` Timing + Prior Swing POB** | Partial | Yes (`POB`) | Needs swing def | **Partial (Sub-module in `Config 4`)** | Define prior swing strictly as session high/low prior to Bar `K` (or $N$-bar pivot). |
| **`S-07`, `S-10` (`God`), `S-11` (`Guru`), `S-18`, `S-32` (`OTM`)** | **Incomplete** | Partial | Spot/Opt `1m`/`5m` | **HOLD (Clarification Required)** | Missing Session 3 (`God`/`Guru`), swing SL vs 1m SL conflict (`C-10`), `S-32` OTM divisor swap (`C-03`). Revisit only after Phase 3A Tier 1 results. |
| **Deferred Pool (`Fortune Signals`, `1Hr TPS`, `ONM Sheet`, `ZigZag`, `Astro`, `FX`, `Naked Sell`, `Positional`)** | **Unsuitable** | Hidden/Missing | Proprietary/Ephem | **DO NOT IMPLEMENT** | Permanently excluded from initial automated Nifty intraday CE/PE buying scope. |

---

## 2. Phase 3 Implementation Sequence *(Pending User Approval)*

Should you approve advancing to Phase 3 later, execute in this disciplined order:
1. **Stage 3A — Data Acquisition & Integrity Audit:** Verify Spot `1m`/`5m`/`15m`/`1D`, `INDIAVIX`, historical lot-size table, expired Nifty Options `1m`/`5m` OHLC, and test whether `09:07` Open is reconstructible.
2. **Stage 3B — Core Engine & `Config 1` (`S-12`) + `Config 3` (`S-08`) Spot-to-Option Baseline:** Build clean vectorized/event-driven backtester with realistic costs (STT, brokerage, exchange charges, slippage) and `₹50k–₹1L` `1`–`2` lot risk caps (`<= 2%` trade risk, `15:15` flat).
3. **Stage 3C — `Config 2` (`S-37`) Native Option-Chart Backtest & `S-31`/`S-36` Filter Ablations:** Compare `Config 1` vs `Config 2` vs `Config 3`, plus `Config 4` (`S-47a`) if `09:07` data verified.
4. **Stage 3D — Robustness, Walk-Forward & `Config 5` Evaluation:** Only evaluate regime switching (`Config 5`) if standalone configs justify conditional routing out-of-sample.

---

## 3. Key Questions for User Sign-Off Before Phase 3

1. Which capital baseline should anchor initial simulations: **`₹50,000`** (`1` lot strict, ~`2%–3%` effective single-lot SL risk) or **`₹1,00,000`** (`1–2` lots within `1.5%–2%` risk)?
2. Which **historical market & expired options data source** (e.g., broker API archive or vendor dataset) do you prefer to inspect/use in Phase 3?
3. Should **`Config 1` (`S-12` POB)** and **`Config 3` (`S-08` Gap Buyer)** run first as our Phase 3A baseline before `Config 2` (`S-37`) and `Config 4` (`S-47a`)?
4. Confirm you are ready to proceed once these Phase 2 deliverables are reviewed (**Phase 2 Approval Gate active — awaiting your sign-off**).
