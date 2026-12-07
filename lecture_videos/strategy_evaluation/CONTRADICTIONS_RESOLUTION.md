# Cross-Video Contradictions Resolution Ledger (`C-01` – `C-15`)

All 15 conflicts from Phase 1's `STRATEGY_COMPARISON.md` are triaged below. Per Section 10, unresolved conflicts affecting shortlisted strategies are **preserved as dual configurations** rather than guessed.

---

## Priority 1 — High-Impact Conflicts Affecting Tier 1 Shortlist

| ID | Conflict | Impacted Strategy / Config | Recommended Phase 2 / Phase 3 Treatment |
|----|----------|---------------------------|-----------------------------------------|
| **C-01** | **Spot ("Mother") vs. Option Chart ("Baby") Execution** (`session_5 01:08:08` vs `Session_6/9/10`) | `S-12` (`Config 1`), `S-37` (`Config 2`), `S-47a` (`Config 4`) | **Preserve Both Separately:** `Config 1A`/`4A` execute from Spot triggers directly onto ATM/ITM CE/PE; `Config 1B`/`Config 2`/`4B` enforce dual Spot + Option confirmation and/or Option-side SL (`S-37`). Let historical option OHLC backtests determine which wins after Theta & slippage. |
| **C-04** | **`Open = High` / `O=L` Wick Tolerance** (`0` ticks strict in `session_4` vs `1–2 pts` Index in `Session_6`) | `S-08` (`Config 3`), `S-18` | **Dual Parameter Sub-Variants:** Test `Config 3A` (`wick_tol = 0.0 pts`) vs `Config 3B` (`wick_tol = 2.0 pts` or `<= 0.01%`) separately. Never guess which matches NSE tick microstructure best. |
| **C-07** | **Strike Increment: `100`-Multiples Only vs `x50` Allowed** (`Session_2/6` vs `Session_9_p2 00:03:01`, `Session_10 01:27:57`) | `S-12`, `S-08`, `S-37`, `S-47a` | **Resolved by Horizon Rule:** Instructor explicitly clarifies in `Session_9_p2` & `Session_10` that **`x50` strikes are permitted intraday and within `<= 2 DTE`**, while `x100` applies strictly to multi-week/monthly positional holdings. Standardize on `50`-pt step near ATM (`test 100`-pt only as robustness check). |
| **C-14** | **Combo Counting: Gold `"9th Candle"` vs `"9th Cycle"`** & `0`-Indexed Bars (`Session_11_Combo` `frame_007/020/030`) | `S-47a` (`Config 4`) | **Mathematically Resolved (`0`-Indexed Bars Confirmed):** `frame_007` (`09:15 + 25 bars = 11:20`) and `frame_020` (`09:15 + 32 bars = 11:55`) establish 0-indexed TradingView `Bars Pattern` counting (`09:15` = index `0`), and Gold `16:15` = `9 × 17 = 153` bars. Also keep a secondary check on 1-indexed (`11:15`) if ambiguity remains. |
| **C-15** | **Excel Bugs (`AMBER 67263 -> 33`, `VOLATATLITY CAL` label paste, `#REF!` in `DEGREE GANN`)** | `S-47a`, `S-31`, `S-38` | **Resolved Programmatically:** Recompute all math directly in Python (`AMBER` resolved via `intraday timing cabdle for members.xlsx`); exclude `DEGREE GANN` (`S-38`) past row 38; use column headers/cell refs rather than `"FINNIFTY"` text typos in `S-31`. |
| **C-06** | **Days-in-Year Constant: `365` (`S-31` Excel) vs `360` (`S-36` Pine)** | `S-31`, `S-36` | **Preserve Per-Module Original:** Keep `365` inside `S-31` (`0.692%` tighter daily range) and `360` inside `S-36` (`range_calc_scripts` exact code) so neither baseline drifts from author code. |
| **C-05** | **NSE EOD Cutoff (`15:15` across 6 videos vs `"3:30/3:50"` remark in `session_8`)** | All Intraday Configs | **Standardize `15:15` IST:** NSE cash & derivatives close at `15:30` (making `3:50` impossible in NSE), and brokers trigger MIS auto-square-off around `15:15–15:20`. Enforce `15:15` hard flat across `Configs 1–5`. |

---

## Priority 2 — Medium-Impact Conflicts (Tier 2 & Helper Modules)

| ID | Conflict | Impacted Strategy | Recommended Treatment |
|----|----------|-------------------|-----------------------|
| **C-03** | **Strike Selection OTM Formula Swap & Labels** (`AGGRESSIVE`/`CONSERVATIVE` vs `MEDIAM`/`HERO ZERO`, `/2,/10,/2` vs `/5`) | `S-32` | **Bypass OTM offsets in Phase 2/3 Tier 1:** Use liquid ATM / `1`-strike ITM (`50`-pt step); leave OTM `S-32` formula deferred unless clarified by instructor. |
| **C-10** | **`God` & `Guru` Stop-Loss (`recent swing` official vs `1m` box student backtest)** | `S-10`, `S-11` (`Tier 2`) | **Keep `Tier 2`:** Cannot resolve definitively without missing **Session 3**. If ever backtested in Phase 3B, treat swing-SL and 1m-box SL as separate A/B configs. |
| **C-02** | **Weekly Positional Option SL (`(3n)^2` full yellow square vs `50%` midpoint)** | `S-34` | **Not Impacted (Deferred):** Weekly positional holdings violate intraday no-overnight constraint anyway; preserved in ledger only. |

---

## Priority 3 — Deferred / Out-of-Scope Conflicts (`No Action Required for Tier 1`)

| ID | Conflict | Why Out of Scope for Nifty Intraday Buying |
|----|----------|-------------------------------------------|
| **C-08** | `15s` vs `15m` in `S-16` Jackpot Rejection | `S-16` deferred (`Fortune Signals` black-box). |
| **C-09** | `ZigZag++` Depth/Deviation (`50/50` vs `100/100` vs `25/25` vs `150/150`) | `S-15` & `S-19` deferred (subjective swings / private `1Hr TPS 2`). |
| **C-11** | `1Hr TPS` merged Timing + S/R interpretation | `S-19` deferred (closed `1Hr TPS 2`). |
| **C-12** | `Mercury Retrograde` bearish vs bullish verbal slip | `S-44c` deferred (missing `Astro dates for 2026` workbook). |
| **C-13** | Astro `88/84/225` trading bars vs calendar days & Jupiter `144` | `S-42` deferred (subjective Astro ZigZag). |

### Newly Identified Phase 2 Formula Conflict (`Added to Ledger`)
- **C-16 (`POB` Target Ordering `T2 > T3` and `T4 > T5`):** Verified directly in [pob_trading_view_Scriipts](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/pob_trading_view_Scriipts) (`T2=1.460R` vs `T3=1.416R`; `T4=2.360R` vs `T5=2.190R`). Test ascending price order vs literal script label order explicitly in `Config 1`.
