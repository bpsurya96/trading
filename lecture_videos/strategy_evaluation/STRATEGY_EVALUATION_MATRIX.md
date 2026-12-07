# Strategy Evaluation Matrix — All 49 Phase 1 Catalogue Variants

**Evaluation Constraints Applied:** Nifty Options | Intraday only (no overnight) | `₹50,000–₹1,00,000` capital | Moderate risk | Opportunistic frequency (may remain flat) | Rule-based CE/PE buying primary scope | Automated execution.  
**Rating Scale (Independent of Phase 1 Categories):**
- **Tier 1 (Primary Candidate):** Transparent math, NSE intraday compatible, testable on historical OHLC/VIX with option-buying execution.
- **Tier 2 (Secondary / Clarification Required):** Clear core concept, blocked from immediate automation by >=1 unresolved rule conflict, missing Session 3 detail, or special `09:07` data dependency.
- **Filter Module:** Not an entry signal; evaluated solely as an optional pre-market/regime gate or strike helper.
- **Deferred / Rejected:** Unsuitable due to proprietary closed-source scripts, missing files/videos, subjective visual discretion, positional/overnight horizon, naked selling risk, or non-Nifty asset scope.

| ID | Strategy Name | Phase 1 Cat | Nifty Opts? | Intraday? | Rules Clear? | Hist. Backtest? | ₹50k–₹1L Risk Fit? | Phase 2 Decision | Primary Evaluation Reason |
|----|---------------|-------------|-------------|-----------|--------------|-----------------|-------------------|------------------|---------------------------|
| **S-01** | Fortune Signals Intraday (`1m`/`3m` RTH) | Cat 4 | Yes | Yes | **No** | **No** | Unknown | **Deferred** | Relies on closed invite-only Pine script (`FS v3`). |
| **S-02** | Fortune Signals Positional (`ETH`) | Cat 4 | No | **No** | **No** | **No** | No (overnight) | **Rejected** | Private `FS` + overnight `ETH` violated constraint. |
| **S-03a** | Magical Candle (`B-MGC`/`S-MGC`) | Cat 4 | Partial | Partial | **No** | **No** | Unknown | **Deferred** | Private `MGC` label formula (`Fortune Signals v3`). |
| **S-03b** | Sogam `15s` Gold MGC (`<= $3`) | Cat 4 | **No** | Yes (FX) | **No** | **No** | N/A | **Rejected** | `XAUUSD` `15s` asset mismatch + private `MGC`. |
| **S-04** | Fake Buy / Fake Sell (`FSB`) | Cat 4 | Partial | Yes | **No** | **No** | Unknown | **Deferred** | Trigger requires closed `FS` `Buy`/`Sell` signal. |
| **S-05** | 4-Lot `FS` Pyramiding | Cat 4 | Partial | Yes | Partial | **No** | **No** (`4` lots) | **Rejected** | Closed `FS` triggers + 4-lot scaling exceeds risk budget. |
| **S-06** | Next-Month ATM Option `15m` MGC | Cat 4 | Yes | **No** | Partial | **No** | Partial | **Deferred** | Positional horizon + closed `MGC`; strike `100`-rule noted. |
| **S-07** | "No-Loss" Fixed `5m` (`09:45–12:30`) | Cat 2 | Yes | Yes | Partial | Needs SL fix | Moderate | **Tier 2** | Deterministic time window, needs formal swing-SL & target rules. |
| **S-08** | **Gap-Up / Gap-Down (`>=0.5%`, IB/`30m`)** | **Cat 1** | **Yes** | **Yes** | **High** | **Yes** | **Moderate (Buy)** | **Tier 1 (Primary Opt)** | **Strategy B.** Separate CE/PE buying (in scope) vs Call/Put selling (deferred). |
| **S-09a** | ONM Raw Opening Price (`1W`/`1M`/`1Q`/`1Y`) | Cat 2 | Filter | **No** | Yes | Filter | Contextual | **Filter / Deferred** | Multi-day bias only; weekly option-sell rule out of scope. |
| **S-09b** | Static Monthly `ONM & Decider` Sheet | Cat 4 | No | No | **No** | **No** | N/A | **Rejected** | Numeric formula explicitly withheld (`"will not teach"`). |
| **S-10** | God Strategy NSE (`09:15–09:16` `1m <=70pt`) | Cat 2 | Yes | Yes | Partial | Partial | Risk of `1m` noise | **Tier 2** | Session 3 missing; ambiguity on swing SL vs `1m` box SL & gap rule. |
| **S-11** | Guru Strategy NSE (`11:39–11:40` `1m`) | Cat 2 | Yes | Yes | Partial | Partial | Moderate | **Tier 2** | Session 3 missing; lacks max-range filter & standalone targets. |
| **S-12** | **POB Trend-Filter + Intraday (`1m`/`5m`/`15m`)** | **Cat 1** | **Yes** | **Yes** | **High** | **Yes** | **Moderate** | **Tier 1 (#1 Core)** | **Strategy A.** Exact open Pine math; inspect `T2/T3` & `T4/T5` inversion & option mapping. |
| **S-13** | POB Timing Candle + Prior Swing | Cat 2 | Yes | Yes | Partial | Needs swing | Moderate | **Tier 2** | Solves narrow-candle targets for `S-07`/`S-47a`; needs objective swing definition. |
| **S-14** | POB Weekly (`30m`) & Monthly (`1H`/`1D`) | Cat 1 | Yes | **No** | Yes | Yes | No (overnight) | **Filter / Deferred** | Positional multi-day; useful only if `1D` trend context mirrors `S-12`. |
| **S-15** | POB Swing & Macro (`ZigZag++`) | Cat 3 | No | **No** | **No** | **No** | No (overnight) | **Rejected** | Subjective outer swing selection + multi-month horizon. |
| **S-16** | POB Jackpot Rejection (`15s`/`15m` `FS`) | Cat 4 | Partial | Yes | **No** | **No** | Unknown | **Rejected** | Closed `FS` dependency + `15s`/`15m` audio-vs-slide conflict. |
| **S-18** | `O=H` / `O=L` First `5m`/`15m` Standalone | Cat 2 | Yes | Yes | Partial | Partial | Moderate | **Tier 2 / Filter** | Clean directional filter & `15m` short-covering flip; needs wick tol & exits. |
| **S-19** | `1Hr TPS` Spot (`1h` RTH) | Cat 4 | Partial | **No** | **No** | **No** | No | **Rejected** | Private `1Hr TPS 2` timestamp calculation + positional horizon. |
| **S-20** | `1Hr TPS` Monthly Option Chart | Cat 4 | Yes | **No** | **No** | **No** | No | **Rejected** | Private `1Hr TPS 2` calculation + positional horizon. |
| **S-21** | FX Session-Open `1m` God | Cat 4 | **No** | Yes (FX) | Yes | Yes (FX) | N/A | **Rejected** | Forex schedule (`03:30/06:30/12:30/19:00`); India analog is `S-10`. *(Reuse 1–2% risk cap.)* |
| **S-22** | `09:30` Gold `5m` Timing / Guru | Cat 4 | **No** | Yes (FX) | Yes | Yes (FX) | N/A | **Rejected** | Non-Nifty scope (`XAUUSD`, `BTCUSD`, `XAGUSD`). |
| **S-23** | `03:30` `1h` Monthly FX/US Magical | Cat 4 | **No** | **No** | Yes | Yes (FX) | No | **Rejected** | Non-Nifty + positional + `03:30` IST rollover inapplicable to NSE. |
| **S-24** | Silver `1m` `144`-Candle Cycle | Cat 4 | **No** | Yes (FX) | **No** | **No** | N/A | **Rejected** | `XAGUSD` only; `20:45` anchor derivation omitted. |
| **S-25** | Anniversary Date (`IPO / ATH` `1D`) | Cat 2 | No | **No** | Yes | Partial | No (overnight) | **Rejected** | 1-year stock/macro horizon; incompatible with Nifty intraday constraint. |
| **S-26** | Whole Day Concept (`WDC`) | Cat 2 | No | **No** | Yes | Yes (`1D`) | No (overnight) | **Rejected** | Monthly `1D` positional turn-date strategy. |
| **S-27a** | Gann Solstice / Equinox (`1D`) | Cat 2 | No | **No** | Yes | Yes (`1D`) | No (overnight) | **Rejected** | Quarterly `1D` macro horizon (4 dates/yr). |
| **S-27b** | Static Dates, `360°`, `GANN DATES` & Sixer | Cat 4 | No | **No** | **No** | **No** | No | **Rejected** | `TIME CYCLE EXCEL SHEET 2 (1).xlsx` missing + discretionary Sixer reversal. |
| **S-28** | Price-to-Time `%` (`10% -> 10% -> ÷2`) | Cat 2 | No | **No** | Yes | Partial | No | **Rejected** | Multi-month positional `1D` date projection. |
| **S-29** | Gann Square of 9 Static/Dynamic (`1D`) | Cat 3 | No | **No** | **No** | **No** | Subjective | **Rejected** | Discretionary $10^k$ scaling & "3–4 retest exhaustion" judgment on `1D`. |
| **S-30a** | Custom Gann MAs (`432 1H`, `27/7`, `36/16/135`) | Cat 2 | Partial | Partial | Partial | Partial | Filter | **Deferred** | Unresolved math (`183+50=233` vs sum-9, `90 MA`) & lacks standalone exits. |
| **S-30b** | Intraday Degree Cyclic Bars (`90..360` `1m`) | Cat 2 | Partial | Yes | Partial | Partial | Unverified | **Deferred** | Verbal `72`nd `"930"` mismatch + time-mark only without SL/targets. |
| **S-31** | **Yearly VIX Contraction Filter** | **Cat 1** | **Yes** | **Filter** | **High** | **Yes** | **Yes (Filter)** | **Filter Module** | **Strategy E (Part 1).** Objective daily contraction gate; value vs over-filtering must be tested. |
| **S-32** | Mechanical Strike Selection | Cat 2 | Yes | Helper | Partial | Partial | Critical | **Tier 2 / Helper** | Intraday `50`-pt vs positional `100`-pt clear; OTM `/5` vs `/10` Excel swap needs resolution. |
| **S-33** | Monthly Option Buying (`1H` + `(3n)^2`) | Cat 1 | Yes | **No** | Yes | Yes | No (overnight) | **Rejected** | Positional monthly strategy (prohibited overnight holds). |
| **S-34** | Weekly Option Buying (`30m` + `81/36/9`) | Cat 2 | Yes | **No** | **No** | Partial | No (overnight) | **Rejected** | Positional weekly + unresolved SL contradiction (`C-02`). |
| **S-35** | Option Selling "Brahmastra" (`15m FS`) | Cat 4 | Yes | **No** | **No** | **No** | **No (Naked Sell)** | **Rejected** | Private `FS G-Sell` + naked short option risk & positional holding. |
| **S-36** | **Expected Move Range (`range_calc_scripts`)** | **Cat 1** | **Yes** | **Filter** | **High** | **Yes** | **Yes (Filter)** | **Filter Module** | **Strategy E (Part 2).** Exact Pine script; default `1M`/`DTE=30` vs Weekly `DTE=5` adaptation needed. |
| **S-37** | **Intraday Square Numbers Options (`n^2`)** | **Cat 1** | **Yes** | **Yes** | **High** | **Yes (w/ Opt OHLC)** | **1–2 lots max** | **Tier 1 (Core Opt)** | **Strategy C.** Standalone option-chart grid + midpoint SL; `3`-lot rule unaffordable at `₹50k`. |
| **S-38** | Degree Gann (`<= ₹144`, `-2/+2` Grid) | Cat 2 | Partial | Yes/Pos | Partial | Partial | Budget OTM | **Deferred** | Optional `15m FS` confirm + `#REF!` errors after row 38 in saved `.xlsx`. |
| **S-39** | "Coma" (`₹3`) Zero-to-Hero (`₹0.80` SL) | Cat 4 | Partial | Expiry | **No** | **No** | High fail rate | **Rejected** | ~1–4x/yr rare event + private `15m FS` + discretionary expiry call. |
| **S-40** | "Five Imp Numbers" (`432` Multiples) | Cat 2 | Partial | Partial | **No** | **No** | Unknown | **Rejected** | 4 of 5 base numbers withheld + no fixed TF or entry/exit trigger. |
| **S-41** | Cube Numbers Macro (`(3k)^3`) | Cat 4 | No | **No** | Yes | N/A | N/A | **Rejected** | Instructor explicitly forbids using Cubes on routine options. |
| **S-42** | Planetary Revolution Bar Cycles (`88/225/84`) | Cat 3 | No | No | **No** | **No** | No | **Rejected** | Subjective `ZigZag` anchor + trading-bar vs day ambiguity (`C-13`). |
| **S-43** | Solar & Lunar Eclipse `1D` Breakout | Cat 2 | No | **No** | Partial | Needs Ephem | No | **Rejected** | ~4x/yr positional `1D` event; outside intraday rule scope. |
| **S-44a** | Retrograde/Direct, Aspects & Ingress | Cat 4 | No | **No** | **No** | **No** | No | **Rejected** | Missing `Astro dates for 2026.xlsx` + positional horizon. |
| **S-44b** | Moon `27.3` Harmonic Convergence Dates | Cat 2 | Filter | **No** | Yes | Date only | Contextual | **Rejected** | Macro `1D` turn-date calendar without intraday entry/exit specs. |
| **S-44c** | Astro Inferences (`Mars R`, `Amavasya`) | Cat 2 | Filter | Context | **No** | **No** | N/A | **Rejected** | Missing `inference` sheet + Mercury Retrograde bias contradiction (`C-12`). |
| **S-45** | Panchak 5-Day Breakout + Fib Ladder | Cat 2 | No | **No** | Partial | Needs Ephem | No | **Rejected** | Multi-week positional horizon + missing explicit stop-loss rule. |
| **S-46** | Double Williams Fractal (`5`-Bar) | Cat 4 | Partial | Partial | **No** | **No** | N/A | **Rejected** | Explicitly deprecated by instructor (`"nowadays not using"`). |
| **S-47a** | **Intraday Digit-Sum Combo (`09:07` -> `5m`)** | **Cat 1** | **Yes** | **Yes** | **High** | **Needs `09:07` data** | **Moderate** | **Tier 1 / Tier 2*** | **Strategy D.** Exact math; classified Conditional Tier 1 pending historical `09:07` quote verification. |
| **S-47b** | Mega Combo (`S-47a` + Secret `Adv Gann`) | Cat 4 | No | Yes | **No** | **No** | N/A | **Rejected** | Evening `Advanced Gann` calculation explicitly withheld (`"1 lakh"` refusal). |
| **S-48** | Positional BankNifty `9`-Day Combo | Cat 2 | **No** | **No** | **No** | **No** | No | **Rejected** | `BANKNIFTY`-only positional swing (`17 Jul` / `27 Jul`); not Nifty intraday. |
| **S-49** | Nifty `369` (`1D`) & Gold `126`-Bar God Cyclic | Cat 4 | No | **No** | **No** | **No** | No | **Rejected** | Missing `Advanced Cyclic Line` 3-point construction video + positional `1D`. |

### Summary Tally Across All 49 Variants
- **Tier 1 Shortlist / Primary Investigation:** `4` core strategies (`S-12`, `S-08`, `S-37`, `S-47a`*[pending `09:07` data]*) + `2` Volatility/Range Filter Modules (`S-31`, `S-36`).
- **Tier 2 Secondary / Needs Clarification:** `6` candidates (`S-07`, `S-10`, `S-11`, `S-13`, `S-18`, `S-32`) + `1` higher-TF directional reference (`S-14`/`S-09a`).
- **Deferred / Rejected (37 variants):** Excluded cleanly due to closed-source Pine scripts, missing workbooks/sessions, positional/overnight holds, naked option-selling capital risk, or non-Nifty instruments.
