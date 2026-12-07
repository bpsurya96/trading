# Formalised Trading Rules — Mathematical & Pseudocode Specifications

Every shortlisted strategy and filter module is formalised below across all **20 Section 9 dimensions**, with every parameter tagged strictly into one of four provenance buckets:
- **`[INSTRUCTOR]`** — Explicitly stated in transcripts or present verbatim in Pine Script / Excel files.
- **`[DERIVED]`** — Deterministic mathematical consequence of instructor rules (e.g., index formula, boundary limits).
- **`[PROPOSED]`** — Engineering control or option-execution rule proposed by us to satisfy `₹50,000–₹1,00,000` intraday CE/PE buying constraints (not a claimed optimal setting).
- **`[CLARIFY]`** — Underspecified or conflicting rule (`REQUIRES MANUAL CLARIFICATION`) preserved rather than guessed.

---

## Specification A — `S-12`: POB Intraday Breakout

1. **Strategy ID & Name:** `S-12` — Purity of Breakout (`POB`) Trend-Filter + Intraday Breakout
2. **Source Lecture & Timestamp:** `session_5_POB.mp4` (`00:07:10–00:24:47`, `00:51:23`, `00:58:05–01:00:52`, `01:08:08`, `01:12:18`), `POB_2.png`, `POB_4.png`, [pob_trading_view_Scriipts](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/pob_trading_view_Scriipts)
3. **Original Instructor Explanation:** Compute `POB` on Previous Day (`1D`) High/Low to confirm price is trending outside Daily `Decider` (avoid chop inside previous day's `[L, H]` range). Then compute `POB` on today's opening `1m` (`God`), `5m` (`09:15–09:20`), or `15m` (`09:15–09:30`) Spot candle; wait for signal-TF close beyond `Decider`, enter on `3m` (`1m` for God) retracement touching `Decider`; trade Spot levels onto nearest ATM/OTM CE or PE; exit 3 lots across `T1..T4` or by `15:15` on candle-close SL.
4. **Exact Mathematical Formula (`pob_trading_view_Scriipts` lines 30, 56–80):**
   Given anchor high $H$, low $L$, range $R = H - L$ ($R > 0$):
   $$\text{Bull ONM} = H + 0.146R,\quad \text{Bull Decider} = H + 0.236R,\quad \text{Bull SL} = H - 0.236R$$
   $$\text{Bear ONM} = L - 0.146R,\quad \text{Bear Decider} = L - 0.236R,\quad \text{Bear SL} = L + 0.236R$$
   $$T_k^{\text{bull}} = H + c_k R,\quad T_k^{\text{bear}} = L - c_k R, \quad c_{1..8} = [0.876,\; 1.460,\; 1.416,\; 2.360,\; 2.190,\; 2.774,\; 3.540,\; 4.484]$$
   *(Derived provenance: $c_{1,2,5,6} = \{6,10,15,19\}\times 0.146$ and $c_{3,4,7,8} = \{6,10,15,19\}\times 0.236$; hence $T_3 < T_2$ and $T_5 < T_4$ in long coordinates!)*
5. **Market Regime:** `[INSTRUCTOR]` Outside Previous-Day Daily `[L_prev, H_prev]` / Daily `Decider`. `[CLARIFY]` Whether intraday trades strictly require price beyond `Daily Decider` or merely outside `[L_prev, H_prev]` (Session 5 `00:20:41` vs `01:04:36`).
6. **Instrument:** Nifty 50 Index Spot (signals) -> Nifty Weekly/Intraday CE or PE Options (execution).
7. **Chart Timeframe:**
   - Filter: `1D` (`[INSTRUCTOR]`)
   - Anchor Candle: `5m` (`09:15–09:20`) or `15m` (`09:15–09:30`) or `1m` (`09:15–09:16`) (`[INSTRUCTOR]`)
   - Retest Execution & SL Eval: `3m` (or `1m` if anchor = `1m`) (`[INSTRUCTOR]`)
8. **Entry Conditions (`Spot`):**
   - `daily_filter_ok`: Price currently above `Daily_Bull_Decider` (long bias) or below `Daily_Bear_Decider` (short bias) — or test un-filtered baseline `[CLARIFY]`.
   - `breakout_bar`: On anchor TF (`5m`/`15m`), first bar $b$ closes $> \text{Bull Decider}$ (long) or $< \text{Bear Decider}$ (short).
   - `retest_bar`: Subsequent execution-TF (`3m`) bar touches `Decider` (`low <= Bull_Decider` and `close > Bull_SL`). `[CLARIFY]` Exact touch tolerance `eps` (`0` pts vs near-touch) & whether retest fill is limit-at-`Decider` or bar-close after retest.
9. **Entry Confirmation:** Close beyond `Decider` followed by pullback touch without closing beyond `SL`.
10. **Option Selection:**
    - Mode A (`[PROPOSED]` / `[INSTRUCTOR]` Spot-only): Buy CE (bull) / PE (bear), nearest ATM or 1-strike ITM (`50`-pt step if `x50` intraday rule `C-07` enabled; `100`-pt if positional rule), current/next weekly expiry avoiding `0 DTE` afternoon decay.
    - Mode B (`[PROPOSED]` hybrid): Same strike, require Option bar close > Option opening range (`C-01`).
11. **Stop-Loss:** `[INSTRUCTOR]` Active `3m` (or `1m`) bar **closes** $< \text{Bull SL}$ (long) or $> \text{Bear SL}$ (short) on Spot (wicks ignored). `[PROPOSED]` Add an emergency hard Option-premium catastrophe cap (`<= 2%` equity) to guard against intra-bar spike/halt gap risk.
12. **Targets (`Spot`):** `[INSTRUCTOR]` Spot hits $T_1..T_4$ (or up to $T_8$). `[CLARIFY]` Preserve script order `[T1=0.876, T2=1.460, T3=1.416, T4=2.360]` vs ascending price order `[0.876, 1.416, 1.460, 2.190, 2.360]`.
13. **Trailing Stop-Loss:** `[INSTRUCTOR]` Not strictly automated in script; Session 8 Q&A (`02:35:13`) trails remaining lot SL to **cost** after `T1`/`T2`.
14. **Partial Exit Logic:** `[INSTRUCTOR]` 3 lots (`POB_4.png`): 1 lot at `T1`, 1 at `T2`, 1 at `T3`/`T4`. `[PROPOSED]` Under `₹50k–₹1L` capital (`RISK_MANAGEMENT_FRAMEWORK.md`), replace 3-lot default with `1` lot (exit at `T1`/`T2` or `T3` cap) or `2` lots (`50%` at `T1`, `50%` trail to cost -> `T3`).
15. **Reversal Logic:** `[INSTRUCTOR]` Optional symmetric opposite breakout if Spot flips through opposite `Decider`. `[PROPOSED]` Cap max reversals to `1` (`<= 2` trades/day) to limit whipsaw costs.
16. **Trading Cutoff:** `[INSTRUCTOR]` No new entries after `15:15` IST (`POB_6.png`); force close any open option position at `15:15` (`session_5 00:24:33`).
17. **Invalid Setup Conditions:** Current price trapped inside `[L_anchor, H_anchor]`, OR `Daily` filter fails (`[INSTRUCTOR]`), OR retest occurs on same bar that closes `< SL`, OR option bid-ask spread / premium exceeds `₹50k–₹1L` budget (`[PROPOSED]`).
18. **Missing Parameters:** Retest order type (limit touch vs retest-bar close), exact `T2/T3` (`1.460` vs `1.416`) ordering choice, Spot-only vs Option-confirmed entry (`C-01`), exact anchor TF (`1m` vs `5m` vs `15m` tested separately).
19. **Automation Feasibility:** **High (Tier 1)** — zero closed indicators; pure OHLC math.
20. **Required Historical Data:** Nifty Spot `1m`, `3m`, `5m`, `15m`, `1D` OHLC + Nifty Options `1m`/`3m`/`5m` OHLC + historical lot sizes.

```python
# Pseudocode: S-12 POB Intraday (Single Anchor Mode: 5m or 15m)
def build_pob_levels(H, L):
    R = H - L
    c = [0.876, 1.460, 1.416, 2.360, 2.190, 2.774, 3.540, 4.484] # [INSTRUCTOR] exact Pine coefficients
    return {
        "bull_decider": H + 0.236 * R, "bull_sl": H - 0.236 * R, "bull_t": [H + x * R for x in c],
        "bear_decider": L - 0.236 * R, "bear_sl": L + 0.236 * R, "bear_t": [L - x * R for x in c],
    }

# Daily filter [CLARIFY: toggle strict_daily_decider vs range_only vs off]
# Wait for breakout bar on anchor_tf closing beyond Decider -> switch to 3m retest
# On 3m bar: if low <= decider and close > bull_sl -> enter CE at ATM/ITM (within max risk <= 1-2% cap)
# Exit on 3m close beyond SL, sorted target hit (T1..T4), or 15:15 IST square-off
```

---

## Specification B — `S-08`: Gap-Up / Gap-Down (Option Buying Branch)

1. **Strategy ID & Name:** `S-08` — Gap-Up / Gap-Down (`O=H`/`O=L`, 2nd Inside Bar or `30m <= 150pt`, Option Buying Only)
2. **Source Lecture & Timestamp:** `session_4.mp4` (`00:43:09–01:18:53`, `01:28:13–01:31:52`), `frame_032`, [trend_change.png](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/trend_change.png)
3. **Original Instructor Explanation:** When Nifty Spot gaps $\ge 0.5\%$ from prior close, check the first `5m` (`09:15–09:20`) candle for exact `O=H` (gap-up exhaustion -> forbid Buy; allow Call sell) or `O=L` (gap-down exhaustion -> forbid Sell; allow Put sell). If `2nd` `5m` bar (`09:20–09:25`) is an Inside Bar inside bar 1, mark bar 2 H/L for early breakout; else wait for first `30m` (`09:15–09:45`) H/L and skip day if range $> 150$ pts. Exit at `15:15`.
4. **Exact Mathematical Formula:**
   $$\text{Gap\%} = \frac{|O_{\text{today}} - C_{\text{prev}}|}{C_{\text{prev}}} \ge 0.005 \quad (\text{`[INSTRUCTOR]`})$$
   $$\text{Inside Bar (Bar 2):}\quad H_2 \le H_1 \;\wedge\; L_2 \ge L_1 \quad (\text{`[INSTRUCTOR]`})$$
   $$\text{30m Exhaustion Skip:}\quad (\max_{i=1..6} H_i - \min_{i=1..6} L_i) > 150 \text{ pts} \quad (\text{`[INSTRUCTOR]`})$$
5. **Market Regime:** `[INSTRUCTOR]` High-magnitude opening gap ($\ge 0.5\%$ on Nifty, ~4 trading days/month).
6. **Instrument:** Nifty 50 Spot (signal) -> Defined-risk CE / PE Buying (`[PROPOSED]` initial scope; Seller branch **excluded** from Tier 1).
7. **Chart Timeframe:** `5m` Spot (`09:15–15:15`) (`[INSTRUCTOR]`).
8. **Entry Conditions (`Spot`):**
   - `Gap% >= 0.5%`
   - *Directional Gate (`09:20`):*
     - If `GapUp` and `O_1 == H_1` (within `[CLARIFY]` `wick_tol` `0` vs `<= 2` pts): **Long CE blocked** until breakout above 30m high (`session_4 00:56:10`, `01:03:43`); Short PE breakdown allowed.
     - If `GapDown` and `O_1 == L_1`: **Long PE blocked** until breakdown below 30m low (`01:03:48`); Long CE breakout allowed.
   - *Box Mode A (Inside Bar):* If `H_2 <= H_1` & `L_2 >= L_1`, active box = `[L_2, H_2]` (after `09:25`). `[CLARIFY]` Does `150`-pt range cap apply only to 30m mode or also if Bar 2 > 150? (In practice Bar 2 inside Bar 1 rarely exceeds 150, keep explicit guard).
   - *Box Mode B (`30m` Range):* Otherwise at `09:45`, if `H_30 - L_30 <= 150`, active box = `[L_30, H_30]`.
   - *Trigger:* `5m` bar closes outside active box (allowed direction) + retracement touches broken boundary (`[INSTRUCTOR]`).
9. **Entry Confirmation:** `5m` close beyond `[L_box, H_box]` + pullback retest (`01:05:42`).
10. **Option Selection:** `[PROPOSED]` Same ATM/1-ITM Nifty Weekly CE (upside breakout) / PE (downside breakdown) as `S-12`; **Seller branch (`Sell Call`/`Sell Put`) deferred** due to unlimited risk & margin `>₹60k–₹1L`/lot.
11. **Stop-Loss:** `[INSTRUCTOR]` Candle-close beyond opposite edge of Bar 2 / `30m` box (or **`50%` midpoint of Bar 2**, `01:11:48`, `[CLARIFY]` parameterize both).
12. **Targets:** `[INSTRUCTOR]` No fixed target in `session_4` (hold to `15:15` or pair with `POB` `[PROPOSED]`).
13. **Trailing Stop-Loss:** `[PROPOSED]` Move to cost or trail below recent `5m` swing once `+1R` / `POB T1` reached.
14. **Partial Exit Logic:** `[PROPOSED]` `1` lot default (or `2` lots if within `<= 2%` risk); no 3-lot requirement stated in `session_4`.
15. **Reversal Logic:** `[INSTRUCTOR]` Shown in `01:05:47`: if Inside-Bar breakout fails & SL triggers, reverse into opposite breakdown of the Inside Bar (`1` reversal max `[PROPOSED]`).
16. **Trading Cutoff:** `[INSTRUCTOR]` `15:15` IST hard exit (`01:11:58`).
17. **Invalid Setup Conditions:** `Gap% < 0.5%`, OR `30m range > 150` pts (or `15m width > 1.5%` per `trend_change.png`, `[CLARIFY]`), OR opposite `O=H`/`O=L` directional block holds all day.
18. **Missing Parameters:** `O=H`/`O=L` exact `0`-tick vs `<= 2`-pt wick tolerance (`C-04`), half-bar vs full-bar SL on Inside Bar, standalone target rule (EOD hold vs `POB`).
19. **Automation Feasibility:** **High (Tier 1)** — deterministic OHLC gap & range checks; low trade count (~4 days/month).
20. **Required Historical Data:** Nifty Spot `5m` & `1D` OHLC (`close_prev`, `09:15` tick accuracy) + Nifty Options `5m` OHLC.

---

## Specification C — `S-37`: Intraday Options Square Numbers

1. **Strategy ID & Name:** `S-37` — Intraday Options Square Number Ladder (`intraday s & c`)
2. **Source Lecture & Timestamp:** `session_9_option_part2.mp4` (`00:01:07–00:15:55`, `00:29:00–00:41:50`), `session_10_Astro.mp4` (`01:29:41`), `frame_011`, [VOLATALITY CALCULATOR](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/VOLATALITY%20CALCULATOR%20FOR%20BATCH%20STUDENTS.xlsx) (`intraday s & c` sheet)
3. **Original Instructor Explanation:** Select strike nearest Nifty Day Open (`x50` strikes allowed intraday). Mark first `15m` (or `5m`) candle H/L on both Spot and Option chart. Once Spot & Option close above opening range, buy Option at nearest integer square $S_k = k^2$. Evaluate SL strictly on candle close using the midpoint between entry square $S_k$ and the square 3 indices lower ($S_{k-3}$). Exit 1 lot at each of the next 3 consecutive squares $S_{k+1}, S_{k+2}, S_{k+3}$, closing all by `15:15`.
4. **Exact Mathematical Formula (`VOLATALITY CALCULATOR` `intraday s & c` & `00:02:04`):**
   $$S_k = k^2 \quad (k \in \mathbb{Z}^+),\qquad \text{SL}_{\text{long}}(k) = \frac{S_k + S_{\max(0,\,k-3)}}{2} = \frac{k^2 + \max(0,\,k-3)^2}{2}$$
   $$\text{Targets}_{\text{long}}(k) = \{ (k+1)^2,\; (k+2)^2,\; (k+3)^2 \}$$
   *(Verified in Excel & transcript: $k=12 \Rightarrow S_{12}=144$, $S_{9}=81$, $\text{SL}=112.5$, Targets $= \{169, 196, 225\}$; $k=15 \Rightarrow S_{15}=225$, $S_{12}=144$, $\text{SL}=184.5$ [`~185`].)*
5. **Market Regime:** `[INSTRUCTOR]` Trend/momentum days where ATM option breaks above first `15m` (or `5m`) opening range cleanly without theta stall.
6. **Instrument:** Liquid Nearest ATM Nifty Weekly CE or PE (`x50` or `x100` strike step, `[INSTRUCTOR]`).
7. **Chart Timeframe:** `15m` or `5m` (`[INSTRUCTOR]`, `00:04:30`, `00:05:17`); **two variants must be tested independently** in Phase 3 (`5m` vs `15m`).
8. **Entry Conditions:**
   - At `09:15`, select Call & Put strike $K = \text{round}(O_{\text{spot}} / 50) \times 50$ (`[INSTRUCTOR]`).
   - Wait for opening candle close (`09:20` if `5m`, `09:30` if `15m`) to set `[L_spot, H_spot]`, `[L_CE, H_CE]`, `[L_PE, H_PE]`.
   - Bullish CE entry requires **Spot close $> H_{\text{spot}}$ AND CE close $> H_{\text{CE}}$** (prevents buying theta-draining option on weak Spot, `C-01`/`Session_10 01:27:24`). Mirror for PE.
   - Enter at nearest qualifying integer square $S_k$ (`[CLARIFY]` whether entry is limit order at $S_k$ on pullback OR immediate next square breakout $> S_k$ above opening high).
9. **Entry Confirmation:** Dual Spot + Option opening-range breakout (`[INSTRUCTOR]`).
10. **Option Selection:** Nearest `50`-pt ATM strike to Day Open (`[INSTRUCTOR]`). `[PROPOSED]` Enforce minimum liquidity filter & premium cap (`S_k <= ₹225–₹256` max so 1 lot fits `₹50k–₹1L` risk budget; exclude `S_k < 25` due to extreme gamma/spread & $k<4$ boundary hitting $S_{k-3} \le 0$).
11. **Stop-Loss:** `[INSTRUCTOR]` **Candle-close basis ONLY** (`00:30:26`, `5m` or `15m` bar close $< \text{SL}_{\text{long}}(k)$); *explicitly warns against hard broker touch-SLs*. `[PROPOSED]` Hard emergency broker cap at `<= 2.5%` capital if an intrabar flash drop hits before bar close.
12. **Targets:** `[INSTRUCTOR]` $S_{k+1}, S_{k+2}, S_{k+3}$ (`3` consecutive squares via limit exits `00:08:33`, `00:40:28`).
13. **Trailing Stop-Loss:** `[CLARIFY]` Instructor cites limit exits at next 3 squares without mandatory midpoint trail step; `[PROPOSED]` move SL to cost after $S_{k+1}$ if trading `2` lots.
14. **Partial Exit Logic:** `[INSTRUCTOR]` `1` lot each at $S_{k+1}, S_{k+2}, S_{k+3}$. `[PROPOSED]` Under `₹50k–₹1L` capital, 3 lots at `₹144–₹225` violates `1–2%` risk -> test `1`-lot full exit (`S_{k+2}` or `S_{k+3}`) and `2`-lot partial exit (`S_{k+1}, S_{k+2}`).
15. **Reversal Logic:** `[INSTRUCTOR]` Short side taught via Call/Put writing (`100 -> SL 134.5 -> 81, 64`) is **excluded** for initial buyer scope; buyer switching from CE to PE requires both Spot breakdown AND PE close above `H_PE`.
16. **Trading Cutoff:** `[INSTRUCTOR]` Square off remaining position at **`15:15` IST** (`00:40:00`).
17. **Invalid Setup Conditions:** `[INSTRUCTOR]` Spot breaks out but Option fails to break its own H/L (theta divergence); `[PROPOSED]` $S_k < 25$ (tiny premium / zero boundary) or `S_k` cost exceeds `25%–30%` capital per lot.
18. **Missing Parameters:** Exact fill rule at $S_k$ (pullback limit vs breakout stop), `5m` vs `15m` execution TF comparison, lot-size affordability constraint on `3`-lot target ladder.
19. **Automation Feasibility:** **High (Tier 1)** — requires historical Nifty Options `5m`/`15m` OHLC.
20. **Required Historical Data:** Nifty Spot `5m`/`15m` OHLC + Nifty Options `5m`/`15m` OHLC + bid/ask spread + contract lot size.

---

## Specification D — `S-47a`: Intraday Opening-Price Digit-Sum Combo Candle

1. **Strategy ID & Name:** `S-47a` — Intraday `09:07` Opening-Price Digit-Sum Timing Candle ("Combo Candle")
2. **Source Lecture & Timestamp:** `Session_11_Combo.mp4` (`00:00:44–00:39:59`), `frame_007`, `frame_018`, `frame_020`, [intraday timing cabdle for members.xlsx](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/intraday%20timing%20cabdle%20for%20members.xlsx)
3. **Original Instructor Explanation:** Read the day's Opening Price at `09:07` AM (NSE pre-open completion). Sum integer digits ($N_{\text{int}}$) and all digits including decimals ($N_{\text{dec}}$). Classify Combo Type 1 (no decimal, $N_{\text{int}} = N_{\text{dec}}$) or Type 2 ($N_{\text{dec}} = 2 N_{\text{int}}$) vs non-combo (use $N_{\text{dec}}$ only). Scale $K$ into `[30..40]` (or `25`/`50`) on `5m` chart so one mid-day timing bar leaves $\ge 2.5\text{h}$ before `15:15`. Mark Bar `K` H/L -> `5m` close beyond + retracement -> swing SL -> `POB` targets -> `15:15` exit.
4. **Exact Mathematical Formula (`intraday timing cabdle for members.xlsx` `=SUM(MID(...))`):**
   Given `09:07` open price formatted with standard `0.05` tick precision up to 2 decimals:
   $$N_{\text{int}} = \sum_{d \in \text{digits}(\lfloor O \rfloor)} d, \qquad N_{\text{dec}} = N_{\text{int}} + \sum_{d \in \text{decimals}(O)} d$$
   - Combo Type 1: $N_{\text{dec}} = N_{\text{int}}$ (all decimal digits zero) $\Rightarrow \text{Base} = N_{\text{int}}$.
   - Combo Type 2: $N_{\text{dec}} = 2 N_{\text{int}} \Rightarrow \text{Base} = N_{\text{dec}}$.
   - Non-Combo: $\text{Base} = N_{\text{dec}}$.
   - **Mid-day Multiplier ($K \in [30..40]$ target):**
     - `Base < 10`: $K = 4 \times \text{Base}$ (or `Base == 6` -> `30` or `36`, `00:39:31`)
     - `10 <= Base < 15`: $K = 3 \times \text{Base}$
     - `15 <= Base <= 25`: `[CLARIFY]` `00:19:08` scales `16 -> 32` (`×2`), whereas `24361.45` (`Base=25`) trades `25` directly (`11:20`) and uses `50` (`2K`) as cyclic exit (`00:03:23`, `00:36:46`). Formalize exact piece-wise map `[16..20 -> ×2]`, `[21..40 -> ×1]`, testing `25` vs `50` separately!
   - **Bar Indexing (`frame_007`, `frame_020` verified):** 0-indexed offset from `09:15` (`09:15` = bar `0`; `bar_K_time = 09:15 + K × 5 min`, e.g., $K=25 \Rightarrow 11:20$, $K=32 \Rightarrow 11:55$). `[CLARIFY]` Confirm whether TradingView `Bars Pattern` (`09:15 + K*5m`) vs 1-indexed `K`-th candle (`09:15 + (K-1)*5m`) matches live calls across all dates!
5. **Market Regime:** `[INSTRUCTOR]` Works best on momentum days; claims Combo Type 1/2 are "must-trade" (unproven — treat strictly as hypothesis).
6. **Instrument:** Nifty 50 Spot (`5m`) -> ATM/ITM Nifty Options (`[INSTRUCTOR]` / `[PROPOSED]`).
7. **Chart Timeframe:** **Strictly `5m` ONLY** (`00:01:28`).
8. **Entry Conditions (`Spot`):**
   - Wait until `bar_K` completes (`09:15 + K*5m + 5m`). Mark $[L_K, H_K]$.
   - Subsequent `5m` candle closes $> H_K$ (long CE) or $< L_K$ (long PE) + retracement touches $[L_K, H_K]$ (`00:03:11`, `00:16:34`).
9. **Entry Confirmation:** `5m` close outside Bar `K` + retest (`[INSTRUCTOR]`).
10. **Option Selection:** `[PROPOSED]` Evaluate two isolated sub-modes: Direct Spot-driven ATM/ITM CE/PE (`50`-pt step) vs `S-37` Option-chart alignment (`Config 4`).
11. **Stop-Loss:** `[INSTRUCTOR]` Candle close beyond **recent swing H/L** (`00:26:35`). `[CLARIFY]` `"Recent swing"` requires formal pivot parameter (e.g., $N$-bar swing low/high since `09:15` or opposite Bar `K` edge).
12. **Targets:** `[INSTRUCTOR]` Apply `POB` on Bar `K` (`S-12`), OR if Bar `K` range is tiny, apply `S-13` (`(Bar_K_Low, Prior_Swing_High)` / `(Prior_Swing_Low, Bar_K_High)` into `POB`), OR hold to `15:15` (`00:28:00`, `00:34:10`).
13. **Trailing Stop-Loss:** `[INSTRUCTOR]` Optional cyclic `2K` exit (`50th` bar when `K=25`, `00:03:23`) — treat as testable exit variant vs `POB T1..T3` + cost-to-cost trail (`[PROPOSED]`).
14. **Partial Exit Logic:** `[PROPOSED]` `1`–`2` lots max under `₹50k–₹1L` capital.
15. **Reversal Logic:** `[INSTRUCTOR]` If SL hits, reverse ONLY on opposite breakout of **Bar `K` itself** (`00:26:11–00:26:47`); max `1` reversal (`[PROPOSED]`).
16. **Trading Cutoff:** `[INSTRUCTOR]` `15:15` IST square-off (`00:34:31`).
17. **Invalid Setup Conditions:** `[CLARIFY]` Bar `K` > `40` leaving $< 2.5\text{h}$ before `15:15` (except explicit `25 -> 50` Q&A exception); `[INSTRUCTOR]` Do not stack non-decimal `N_int` when non-combo (`00:18:24`); historical `09:07` value missing (`Data Blocker`).
18. **Missing Parameters:** Historical `09:07` archive availability, `"recent swing"` SL pivot length, `0`-indexed vs `1`-indexed bar count (`11:20` vs `11:15`), `Base` `[15..25]` `×1` vs `×2` boundary.
19. **Automation Feasibility:** **High math clarity, Data-Gated** by historical `09:07` pre-open quotes.
20. **Required Historical Data:** Authentic **`09:07` Nifty pre-open Open prices** + Nifty Spot `5m` OHLC + Nifty Options `5m` OHLC.

---

## Specification E — Filter Modules (`S-31` & `S-36`) + Secondary Summary (`S-07/10/11/13/18/32`)

### Module E1: `S-31` Yearly VIX Daily Contraction Gate
- **Source:** `Session_9_options_part1.mp4` (`00:02:45–00:08:05`), `VOLATATLITY CAL` sheet (`D11=365`).
- **Formula (`[INSTRUCTOR]`):** $\text{DR} = P_{\text{Dec31}} \times \frac{\text{INDIAVIX}}{\sqrt{365}} / 100$ *(note `[CLARIFY]` whether VIX is fixed Dec 31 prior-year closing VIX vs rolling daily VIX — Excel hardcodes Dec 31 VIX `9.475` and `Close 26130`, `row 2 & 9`!)*.
- **Condition (`[INSTRUCTOR]`):** Count consecutive completed `1D` Spot bars `[t-k..t-1]` with $(H_i - L_i) < \text{DR}$. Gate = `True` if consecutive count $\ge 2$ (or `2–3`, `[CLARIFY]`). Used strictly as an optional regime throttle (`Configs 1, 2, 5`), never an entry signal.

### Module E2: `S-36` Expected Move Range Context (`range_calc_scripts`)
- **Source:** `Session_9_options_part1.mp4` (`01:00:24–01:10:44`), [range_calc_scripts](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/range_calc_scripts).
- **Formula (`[INSTRUCTOR]`):** $\text{EM} = P_{\text{close}} \cdot \frac{\text{INDIAVIX}}{100} \cdot \sqrt{\frac{\text{DTE}}{360}}$, `High = P + EM`, `Low = P - EM`, `Bull/Bear T1..T3 = round(High/Low) ± {1,2,3}*round(EM)`.
- **Intraday Adaptation Analysis (`[PROPOSED]` / `[CLARIFY]`):** `range_calc_scripts` defaults to `DTE = 30` and pulls `request.security(..., "1M", close[1])` (Monthly close/VIX). For **intraday** context, Weekly (`DTE = 5` using Friday prior-week Close & VIX) sets weekly outer boundaries (~`±373 pts` at `VIX=13`, `Spot=24334`). Used strictly as an optional mean-reversion/exhaustion warning if Spot has already exceeded `±1*EM` (`Weekly High/Low Range`) or as distance-to-target headroom check — **never** as an entry trigger or guaranteed hit-rate (`01:43:02` 95% claim unverified).

### Brief Formal Status of Secondary Strategies (`S-07`, `S-10`, `S-11`, `S-13`, `S-18`, `S-32`)
- **`S-07` (Fixed `5m` `09:45–12:30`):** Arbitrary bar choice (`33` candidates) + undefined `"recent swing"` SL `[CLARIFY]` -> defer behind `S-47a`.
- **`S-10` (`God` `09:15 1m <= 70pt`) & `S-11` (`Guru` `11:39 1m`):** Session 3 missing + `"recent swing"` vs `1m` box SL conflict (`C-10`) + gap rule ambiguity `[CLARIFY]` -> retain only as post-Tier-1 follow-ups if Session 3 rules are supplied or variants are split explicitly.
- **`S-13` (Timing + Prior Swing `POB`):** Clean fallback inside **`Config 4` (`S-47a`)** once `"Recent Meaningful Swing"` is formalised as `[PROPOSED]` intraday high/low prior to Bar `K`.
- **`S-18` (`O=H`/`O=L` `5m`/`15m`):** Retained as directional component inside `S-08` (`Config 3`); needs explicit target & wick tolerance `[CLARIFY]` before standalone test.
- **`S-32` (Mechanical Strike Selection):** Use **nearest `50`-pt ATM / `1`-strike ITM** (`C-07`) for Tier 1 intraday CE/PE buying; defer OTM formula (`C-03`: `/5` vs `/10` swap) until verified.
