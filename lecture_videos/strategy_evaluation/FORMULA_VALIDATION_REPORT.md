# Formula Validation Report — Independent Mathematical & Source Verification

All original Pine Scripts and Excel workbook formulas were independently recalculated in Python during Phase 2. Original source files were **never modified**.

---

## 1. Purity of Breakout (`POB`) — `pob_trading_view_Scriipts`

### Independent Mathematical Audit (`lines 30, 56–80`)
Given $H, L$ and $R = H - L$:
- $\text{Bull ONM} = H + 0.146R$, $\text{Bull Decider} = H + 0.236R$, $\text{Bull SL} = H - 0.236R$.
- $\text{Bear ONM} = L - 0.146R$, $\text{Bear Decider} = L - 0.236R$, $\text{Bear SL} = L + 0.236R$.
- Target array: $c_{1..8} = [0.876,\; 1.460,\; 1.416,\; 2.360,\; 2.190,\; 2.774,\; 3.540,\; 4.484]$.

### Root Structure & Non-Monotonic Inversion Analysis
- Odd/Even ladder split discovered algebraically:
  - `ONM` base (`0.146`): $6\times 0.146 = 0.876$ (`T1`), $10\times 0.146 = 1.460$ (`T2`), $15\times 0.146 = 2.190$ (`T5`), $19\times 0.146 = 2.774$ (`T6`).
  - `Decider` base (`0.236`): $6\times 0.236 = 1.416$ (`T3`), $10\times 0.236 = 2.360$ (`T4`), $15\times 0.236 = 3.540$ (`T7`), $19\times 0.236 = 4.484$ (`T8`).
- **Execution Problem Identified:** Because `T2 = 1.460R > T3 = 1.416R` and `T4 = 2.360R > T5 = 2.190R`, an ascending price breakout hits `T3` *before* `T2` and `T5` *before* `T4`. An automated state machine waiting sequentially for `T2` before monitoring `T3` will either skip `T3` or misfire partial exits!
- **Phase 3 Treatment (Original Preserved):** Keep exact coefficients untouched; compare Variant A (`book at numeric price hits in ascending distance [0.876, 1.416, 1.460, 2.190, 2.360]`) vs Variant B (`instructor label targets [T1=0.876, T2=1.460, T3=1.416, T4=2.360]`).

### Worked Numerical Examples
1. **BankNifty (`Session_5 frame_010` `H=57,712, L=57,577`, $R=135$):**
   - `Bull ONM = 57,731.71`, **`Bull Decider = 57,743.86`**, **`Bull SL = 57,680.14`** *(matches `frame_010` & `LECTURE_05` exactly)*.
   - `T1..T8 = [57,830.26, 57,909.10 (T2), 57,903.16 (T3), 58,030.60 (T4), 58,007.65 (T5), 58,086.49, 58,189.90, 58,317.34]`.
2. **Nifty Bull & Bear (`H=24,380, L=24,287`, $R=93$):**
   - Bull: `ONM=24,393.58`, `Decider=24,401.95`, `SL=24,358.05`, `T1=24,461.47`, `T2=24,515.78`, `T3=24,511.69`, `T4=24,599.48`.
   - Bear: `ONM=24,273.42`, `Decider=24,265.05`, `SL=24,308.95`, `T1=24,205.53`, `T2=24,151.22`, `T3=24,155.31`, `T4=24,067.52`.

---

## 2. Expected Move Range Calculator (`range_calc_scripts`)

- **Source Formula (`lines 27–46`):** $\text{EM} = \text{Close} \times \frac{\text{VIX}}{100} \times \sqrt{\frac{\text{DTE}}{\text{DIY}}}$ (`dte = 30`, `diy = 360`, `NSE:INDIAVIX`).
- **Worked Monthly Example (`Session_9_p1 frame_058`, `BNF Close=57,543, VIX=13.05, DTE=30, DIY=360`):**
  - $\text{EM} = 57543 \times 0.1305 \times \sqrt{30/360} = 2167.77$.
  - `High Range = 59,710.77` (`59,711`), `Low Range = 55,375.23` (`55,375`), `Bull T1 = 61,879`, `Bear T1 = 53,207` *(matches `frame_058`!)*.
- **Worked Weekly Adaptation (`NIFTY Close=24,334, VIX=13.0, DTE=5, DIY=360`):**
  - $\text{EM} = 24334 \times 0.13 \times \sqrt{5/360} = 372.81 \Rightarrow [23,961.19,\; 24,706.81]$, `T1 = 25,080` / `23,588`.
- **Intraday Suitability Finding:** Pine script defaults (`"1M"`, `use_prev_month=true`, `dte=30`) pull prior **monthly** close/VIX, making defaults too wide for intraday filtering unless re-parameterized to `1W` / Friday close + `DTE=5`.

---

## 3. Yearly VIX Daily Range (`VOLATATLITY CAL` Sheet)

- **Excel Formula (`row 10–14`):** `D12 = SQRT(365) = 19.104973`, `D13 = VIX / D12`, `D14 = Close * D13 / 100`.
- **Worked Examples (`VIX = 9.475`):**
  - `NIFTY (26,130)`: `129.5902` pts (`365`) vs `130.4870` pts (`360`) -> **`0.692%` difference (`C-06`)**.
  - `BANKNIFTY (59,582)`: `295.4935` pts; `FINNIFTY (23,513)`: `116.6114` pts; `MIDCP (12,907)`: `64.0115` pts.
- **Label Defect Verified (`row 9`):** Cells `O9` and `S9` carry text `"FINNIFTY YEARLY CLOSING"` by copy-paste error, though `P14` references `P9` (`12,907`, actual `MIDCP`).

---

## 4. Intraday Square-Number Grid & 3-Step Midpoint SL (`S-37`)

- **Sequence:** $S_k = k^2 = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, \dots]$
- **Verified Rules (`intraday s & c` & `Session_9_p2 00:02:04`):**
  - Entry `144` ($12^2$) -> 3 square-index steps back ($9^2 = 81$) -> `SL = (144 + 81) / 2 = 112.5` (`~113`), Targets = `[169, 196, 225]`.
  - Entry `100` ($10^2$) -> 3 steps back ($7^2 = 49$) -> `SL = (100 + 49) / 2 = 74.5`, Targets = `[121, 144, 169]`; *(for Short `100`, 3 steps up = `169`, `SL = 134.5`)*.
  - Entry `36` ($6^2$) -> 3 steps back ($3^2 = 9$) -> `SL = 22.5`, Targets = `[49, 64, 81]`.
  - **Low-Premium Boundary Case ($k \le 3$):** At `9` ($3^2$), $k - 3 = 0 \Rightarrow S_0 = 0 \Rightarrow \text{SL} = 4.5$ (`[DERIVED]` floor at $0$, and `Session_9_p1` notes an ad-hoc `9 -> SL 6` rule for `(3n)^2`). Keep $S_k \ge 25$ (`SL >= 14.5`) for intraday Tier 1.

---

## 5. Combo `09:07` Digit Sums (`S-47a`) & `AMBER` Discrepancy Audit

- **Excel Formula (`intraday timing cabdle for members.xlsx`):** Columns `D:L` extract digits with `=IFERROR(VALUE(MID(B_row, 1..9, 1)), 0)`, and `C` computes `=SUM(D:L)`. Since `"."` returns `#VALUE! -> 0` and Excel floats strip trailing `.00` (`24300.90 -> 24300.9`), trailing zeros always sum to `0` (`N_dec` invariant).
- **Worked Validations:**
  - `24361.45` -> $N_{\text{int}}=16,\; N_{\text{dec}}=25$ (Non-Combo -> `25th` bar, `09:15 + 25×5m = 11:20`).
  - `14335.00` -> $N_{\text{int}}=16,\; N_{\text{dec}}=16$ (Combo Type 1 -> `16×2 = 32nd` bar, `09:15 + 32×5m = 11:55`).
  - `24361.97` -> $N_{\text{int}}=16,\; N_{\text{dec}}=32$ (Combo Type 2 -> ignore `16`, trade `32nd`).
  - `24000` -> `6`, `6` (Combo Type 1 -> `6×5 = 30` or `6×6 = 36`).
  - `4103.360` -> $N_{\text{int}}=8,\; N_{\text{dec}}=17$.
- **`AMBER 67263` Live Screen Discrepancy Resolved (`Session_11 frame_009`, `frame_018`):** In `frame_009`, live workbook `FINAL EXCEL SHEET FOR BATCH MEMBERS` (`IT` tab) displayed `B20 = 67263` and `C20 = 33` (`6+7+2+6+3 = 24 != 33`). Direct comparison with `intraday timing cabdle for members.xlsx` (`Row 20 = GOLD`, formula `=SUM(D20:L20)`) shows `33` in `C20` was a stale/un-linked cell on the instructor's screen before cleaning and distributing the student `.xlsx`. Computing digit sums directly in Python eliminates this risk completely.

---

## 6. Strike Rounding & `how to select strike prices` Formula Swap

- **ATM Rounding:** Intraday `50`-pt step: `round(Open / 50) * 50` (e.g., `24,127.6` -> `24,150`, `24,118` -> `24,100` — note Python bank-rounding `.5` halves must be broken consistently via standard half-up!).
- **Saved `.xlsx` Formula Mismatch (`C-03` verified directly in XML):**
  - Weekly Index (`E7=24,334`): $S_1 = P/2 = 12,167$, $S_2 = 1,216.7$, $S_3 = 608.35$, $S_4 = 304.18$. Saved sheet assigns `MEDIAM = P ± S_3` (`±608 pts`) and `HERO ZERO = P ± S_4` (`±304 pts` — closer to ATM!), whereas Monthly assigns `MEDIAM = P ± S_3` (`±597`) and `HERO ZERO = P ± S_2` (`±1,193` — farther!), and live `frame_007` labels them `AGGRESSIVE`/`CONSERVATIVE`. Tier 1 bypasses OTM formulas entirely via ATM / 1-ITM strikes.
