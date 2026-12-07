# Five Independent Strategy Research Configurations

Per **Section 6 (Do Not Blindly Combine Strategies)**, all shortlisted strategies are organized into **five separate, testable research configurations**. Conflicts from `STRATEGY_COMPARISON.md` (`C-01`, `C-04`, `C-06`, `C-07`, `C-10`, etc.) are preserved as **explicit sub-variants (`A`/`B`)** rather than hidden assumptions.

> [!IMPORTANT]
> **Evaluation Protocol:** Test **Configs 1, 2, 3, and 4 independently first** (raw baseline *without* filters, then *with* `S-31`/`S-36` ablations) before even considering **Config 5** (conditional regime router). Adding more filters does not guarantee better risk-adjusted returns.

---

## Configuration 1 — `POB`-Based Spot Entry (`S-12` Core)

- **Core Signal:** `S-12` Spot POB Breakout (`pob_trading_view_Scriipts`).
- **Execution Modes Tested Independently (Preserving Conflict `C-01`):**
  - **Config 1A (Spot-Driven ATM/ITM Direct):** `1D` POB Filter + `5m`/`15m` Spot `POB` + `3m` Spot retest -> immediately buy nearest Liquid Weekly ATM or 1-ITM CE/PE (`50`-pt grid). Candle-close SL evaluated on **Spot `3m`**.
  - **Config 1B (Spot-Driven + Option Opening Confirmation):** Same Spot trigger, **plus** require chosen Option to trade above its own opening `5m`/`15m` high (`Session_9_p2` cross-check) before fill.
- **Preserved Sub-Variants:**
  - *Anchor TF:* `5m` (`09:15–09:20`) vs `15m` (`09:15–09:30`) vs `1m` (`09:15–09:16`).
  - *`T2/T3` Target Ordering:* Exact Pine order (`1.460` -> `1.416`) vs ascending price order (`1.416` -> `1.460`).
  - *Filter Ablations:* Unfiltered vs `+ S-31` (2+ tight daily bars) vs `+ S-36` (Weekly `DTE=5` EM headroom check).
- **Risk Cap (`₹50k–₹1L`):** `1` lot default (or `2` lots max if planned risk `<= 1%–2%`), `15:15` hard square-off, max `2` trades/day.

---

## Configuration 2 — Option Square Entry (`S-37` Core)

- **Core Signal:** `S-37` Intraday Options Square Numbers (`n^2` grid + 3-step midpoint closing SL).
- **Architecture (`Session_9 Part 2`):**
  - Pre-select `Call` & `Put` nearest Day Open (`round(Open_spot / 50) * 50`, allowing `x50` intraday `C-07`).
  - Monitor `15m` (`Config 2A`) and `5m` (`Config 2B`) independently on **Spot AND Option** (`Dual Confirmation`).
  - On simultaneous Spot & Option opening-range breakout, execute at Option square $S_k \in [25, 256]$ (`[PROPOSED]` premium ceiling for `₹50k–₹1L` affordability).
  - Evaluate SL strictly on Option bar close $< (S_k + S_{k-3})/2$, with emergency hard catastrophe cap `<= 2.5%` capital.
  - Target next squares $S_{k+1}, S_{k+2}, S_{k+3}$ (`1`-lot exit vs `2`-lot partial; `3`-lot deferred if exceeding risk cap) or `15:15` exit.
- **Filter Ablations:** Standalone vs `+ S-31` contraction gate vs `+ S-36` Weekly EM.
- **Critical Dependency:** Cannot be backtested on Spot OHLC alone — requires historical Nifty Options `5m`/`15m` OHLC.

---

## Configuration 3 — Gap-Day Specialist (`S-08` Option-Buying Branch)

- **Core Signal:** `S-08` Gap-Up / Gap-Down (`Gap >= 0.5%` on Nifty Spot).
- **Execution Variants Tested Independently:**
  - **Config 3A (Strict `O=H`/`O=L`, 0-tick wick `session_4`):** Block counter-gap buys (`O == H` blocks CE; `O == L` blocks PE). Enter on `2nd`-candle Inside Bar or `30m <= 150pt` breakout close + retest -> Buy ATM/1-ITM CE/PE.
  - **Config 3B (Tolerated Wick `<= 2 pts` `Session_6`, `C-04`):** Identical structure with `2`-pt wick allowance on `O ≈ H` / `O ≈ L`.
  - **Config 3C (SL & Exit Variant Comparison):** Inside Bar full opposite edge vs `50%` midpoint SL (`01:11:48`), paired with `15:15` EOD hold vs `POB` (`S-12`) targets on the Inside Bar/`30m` box.
- **Explicit Separation:** Instructor's `Sell Call`/`Sell Put` counter-gap option-selling rule is **excluded** from `Config 3` (tracked separately only as a non-approved margin audit item in `RISK_MANAGEMENT_FRAMEWORK.md`).
- **Expected Activity:** Very opportunistic (~`3–5` qualifying gap sessions/month; remains completely flat on non-gap days).

---

## Configuration 4 — Combo Timing Candle Entry (`S-47a` Core)

- **Core Signal:** `S-47a` `09:07` Opening-Price Digit-Sum (`5m` Bar `K` in `30..40`).
- **Target Integration (`POB` / `S-13`):**
  - If Bar `K` Spot range $\ge \text{min\_range}$ (e.g., $\ge 25$ pts `[PROPOSED]`), compute `S-12` `POB` directly on Bar `K`.
  - If Bar `K` is narrow, apply `S-13` (`(Bar_K_Low, Session_High_Prior_to_K)` for short; `(Session_Low_Prior_to_K, Bar_K_High)` for long).
- **Execution Alternatives (Separated):**
  - **Config 4A (Spot POB -> ATM/ITM Option):** Direct Spot breakout close + retest -> buy CE/PE, SL = formal `N`-bar swing (`[CLARIFY]`).
  - **Config 4B (Bar `K` Spot + `S-37` Option Square Execution):** Use Bar `K` solely as timing trigger, execute option leg using `S-37` squares & midpoint SL.
  - **Config 4C (Combo Type Comparison):** Tag trade results separately by `Combo Type 1 (.00)`, `Combo Type 2 (2×)`, and `Non-Combo` to empirically test (not assume) the instructor's `"must-trade"` claim.
- **Data Dependency Gate:** Tracked as **Data-Blocked** unless historical **`09:07` Nifty pre-open Open prices** are verified (fallback `09:15` Open research track logged separately as a non-identical variant in `HISTORICAL_DATA_REQUIREMENTS.md`).

---

## Configuration 5 — Conditional Regime-Based Research Router *(Post-Baseline Hypothesis Only)*

Evaluates whether routing between `Configs 1–4` by daily market state outperforms individual baselines *after* single-config evidence exists:

| Detected Market Condition | Observable Condition (Pre-`09:45`) | Conditional Hypothesis (`Config` Selected) | Fallback If Inactive |
|---------------------------|------------------------------------|------------------------------------------|----------------------|
| **Gap Day** | `|O_0915 - C_prev| / C_prev >= 0.5%` | **Config 3 (`S-08`)** | Stay flat if `30m > 150pt` & blocked by `O=H`/`O=L` |
| **Daily Volatility Contraction** | Prior `2–3` `1D` bars `< S-31 DR` | **Config 1 (`S-12`)** OR **Config 2 (`S-37`)** | Avoid low-range churn if neither triggers |
| **Non-Gap Trending Regime** | Outside `1D` `POB [L_prev, H_prev]` & within `S-36` EM headroom | **Config 1 (`S-12`)** (`5m`/`15m` anchor) | **Config 4 (`S-47a`)** mid-day Bar `K` if opening POB misses retest |
| **Sideways / Inside `1D` Range / High-Vol Exhaustion** | Inside `1D` `[L_prev, H_prev]` OR post-`30m > 150pt` OR Spot already outside Weekly `S-36` EM | **Stay Inactive (`Cash`)** *(or test isolated `Config 4` only if Combo `.00`/`2×`)* | **No forced trades** |

> [!CAUTION]
> **No Blind Stacking:** Configuration 5 is **NOT** approved for initial implementation. Phase 3 must first establish positive expectancy and drawdown metrics on isolated Configs 1, 2, 3, and 4 individually; only statistically supported regime separation justifies adding Config 5 routing.
