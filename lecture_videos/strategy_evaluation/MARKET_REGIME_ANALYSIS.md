# Market Regime Analysis — Conditional Behavior & Hypotheses

This document examines how each shortlisted module responds across distinct Nifty intraday market regimes and frames **Configuration 5** strictly as a testable hypothesis after individual baselines are measured.

---

## 1. Regime Taxonomy Derived from Curriculum Rules

| Regime | Quantitative Definition (Pre-Trade / Observable) | Source Reference | Expected Behavior for Option Buying (`CE`/`PE`) |
|--------|--------------------------------------------------|------------------|-------------------------------------------------|
| **1. Volatility Contraction (Coiled Breakout)** | `>= 2` consecutive completed `1D` Spot bars satisfy $(H_i - L_i) < \text{DR}$ (`VOLATATLITY CAL`: `P_yr * VIX / sqrt(365) / 100`). | `S-31` (`Session_9_p1 00:02:45`) | Instructor thesis: compressed daily ranges precede multi-day/intraday range expansion (`Day 3–4`). Prime hypothesis for **boosting `S-12` (`Config 1`) & `S-37` (`Config 2`)** breakout follow-through and option Vega expansion. |
| **2. Trending / Outside Prior Day Range** | Spot opens or closes outside Previous Day `[L_prev, H_prev]` (or strictly beyond `Daily Decider` `±0.236R_daily`), while still inside Weekly `S-36` EM bounds. | `S-12` (`session_5_POB 00:20:41`), `S-36` | Momentum continuation favors directional breakouts (`S-12`, `S-37`, `S-47a`) reaching `T1–T3` before theta erodes premiums. |
| **3. Sideways / Inside Prior Day Range** | Spot remains trapped inside `[L_prev, H_prev]` (or inside anchor `[L_anchor, H_anchor]`) after `09:30`. | `S-12` (`00:07:36`, `01:04:36`) | Highest theta decay & whipsaw hazard for option buyers (`S-12` fake breakouts, `S-47a` mean-reverting choppy bars). **System should remain inactive (`Cash`)** rather than forcing trades. |
| **4. High-Volatility / Already-Exhausted Range** | (a) Gap-day `30m` range `> 150 pts` (`15m > 1.5%` `trend_change.png`), OR (b) Spot already trades beyond Weekly `S-36` High/Low Range (`±1 EM`), OR (c) abnormally wide anchor bar makes `Bull SL` > risk cap. | `S-08` (`01:08:31`), `S-36` (`01:43:02`) | Mean-reversion risk + elevated option `IV` mean-reversion (`IV crush`) + wide SL distances incompatible with `₹50k–₹1L` 1%–2% budget -> **Skip directional option buying (`Cash`)**. |
| **5. Significant Opening Gap Day** | `|O_0915 - C_prev| / C_prev >= 0.5%` (`~120–130+` pts at Nifty `24k–26k`). | `S-08` (`session_4 00:53:43`) | Opening `POB` anchors (`5m`/`15m`) are skewed by overnight gap; `S-08` specifically isolates `O=H`/`O=L` exhaustion and Inside Bar compression (`H_2 <= H_1, L_2 >= L_1`). |

---

## 2. Regime-by-Strategy Failure & Edge Matrix

| Strategy | Trending | Sideways / Inside `1D` | Post-Contraction (`S-31`) | Exhausted (`>150pt` / `>EM`) | Gap `>= 0.5%` |
|----------|----------|------------------------|---------------------------|-----------------------------|---------------|
| **S-12 (`POB`)** | **Optimal fit** (especially if `1D` filter enforced) | Poor if `1D` filter disabled; skips cleanly if `1D` filter enabled | Hypothesized highest expectancy | Poor (wide $R$, distant `Decider`, late-day revert) | Skewed initial `5m` bar unless filtered by `S-08` |
| **S-37 (`n^2` Options)** | **Strong fit** (Spot+Option dual breakouts trend past $S_{k+1}..S_{k+3}$) | Moderate protection via Option H/L confirmation (theta filter) | Strong expansion candidate | High IV-crush risk -> midpoint SL whipsaw | Valid only if post-open `15m` expands cleanly |
| **S-08 (`Gap` Buyer)** | N/A (requires gap) | Inactive cleanly | Rare dual trigger (gap out of tight coil) | **Explicitly Skipped** (`>150pt` skip rule prevents buying tops) | **Purpose-built** (`O=H`/`O=L` blocks trap entries) |
| **S-47a (`Combo` `5m`)** | Midday Bar `K` (`30–40`) catches afternoon legs (`13:25`) | Mixed — narrow midday candles need `S-13` prior swing context | Useful midday continuation trigger | Late entry risk (`<2.5h` before `15:15`) | Useful only if morning gap consolidates into midday break |

---

## 3. Critical Research Warning on `S-31` & `S-36` Over-Filtering

- **Over-Filtering Risk (`S-31`):** Requiring `>= 2–3` strict contraction daily bars could suppress 60%–80% of valid trending days in sustained bull/bear swings where daily ranges exceed `DR` (`~130` pts) every session. Phase 3 must measure **both win-rate lift and total opportunity shrinkage (`N` trades)** before enforcing `S-31`.
- **Intraday Scale Mismatch (`S-36`):** `range_calc_scripts` computes Monthly (`DTE=30`) bounds by default (`±800–1,000+` pts), which rarely restrict intraday Nifty moves unless near month-end. Adapting `S-36` to **Weekly (`DTE=5`, prior Friday Close & VIX)** yields actionable weekly envelopes (~`±350–400` pts), **still requiring empirical verification** rather than relying on the instructor's `95%` hit-rate claim (`Session_9_p1 01:43:02`).
- **Conditional Selector Justification (`Config 5`):** Only build a regime router (`Config 5`) if isolated baselines confirm that `S-08` outperforms `S-12` on Gap days and `S-12`/`S-37` underperform inside Prior-Day `[L_prev, H_prev]`.
