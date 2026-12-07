# Conservative Risk Management Framework (`₹50,000 – ₹1,00,000` Capital)

**Mandate:** Protect moderate capital in a fully automated intraday Nifty options system while mathematically reconciling the instructor's scaling assumptions (`"minimum 3 lots"`, `1%–1.5%` / `2%` FX cap) against actual Nifty contract economics.

---

## 1. Contract Size Reality & Why `"Minimum 3 Lots"` Breaks Moderate Risk Control

> [!CAUTION]
> **Contract-Spec Verification Flag:** In the instructor's own 2026 spreadsheets ([VOLATALITY CALCULATOR](file:///wsl.localhost/Ubuntu-24.04/home/bpsurya96/projects/Option_trading/lecture_videos/VOLATALITY%20CALCULATOR%20FOR%20BATCH%20STUDENTS.xlsx), `monthly s & c` cell `K10 = 65` and `intraday s & c` cell `L18 = 65`), Nifty lot size = **`65`** units. Historical multi-year backtesting MUST dynamically load the exact NSE Nifty lot size active on each date (`e.g., 75, 50, 25, 75, 65` across historical periods) — if unavailable, flag and restrict backtest windows to verified contract specs.

Using the workbook's **`65`**-unit lot size on ATM/near-ATM premiums (`S-37`):

| Entry Square ($S_k$) | 3-Step Midpoint SL | SL Distance (`pts`) | `1 Lot` Cost (`×65`) | `1 Lot` Planned Loss | **`%` of ₹50k / ₹1L (`1 Lot`)** | `3 Lots` Cost | `3 Lots` Planned Loss | **`%` of ₹50k / ₹1L (`3 Lots`)** |
|----------------------|--------------------|---------------------|----------------------|----------------------|---------------------------------|---------------|-----------------------|----------------------------------|
| **`81`** ($9^2$) | `58.5` (`(81+36)/2`) | `22.5` | `₹5,265` | `₹1,462.50` | `2.93%` / `1.46%` | `₹15,795` | `₹4,387.50` | **`8.78%` / `4.39%`** |
| **`100`** ($10^2$) | `74.5` (`(100+49)/2`) | `25.5` | `₹6,500` | `₹1,657.50` | `3.32%` / `1.66%` | `₹19,500` | `₹4,972.50` | **`9.95%` / `4.97%`** |
| **`121`** ($11^2$) | `92.5` (`(121+64)/2`) | `28.5` | `₹7,865` | `₹1,852.50` | `3.71%` / `1.85%` | `₹23,595` | `₹5,557.50` | **`11.12%` / `5.56%`** |
| **`144`** ($12^2$) | `112.5` (`(144+81)/2`) | `31.5` | `₹9,360` | `₹2,047.50` | **`4.10%`** / `2.05%` | `₹28,080` | `₹6,142.50` | **`12.29%` / `6.14%`** |
| **`225`** ($15^2$) | `184.5` (`(225+144)/2`) | `40.5` | `₹14,625` | `₹2,632.50` | **`5.27%` / `2.63%`** | `₹43,875` | `₹7,897.50` | **`15.80%` / `7.90%`** |
| **`324`** ($18^2$) | `274.5` (`(324+225)/2`) | `49.5` | `₹21,060` | `₹3,217.50` | **`6.44%` / `3.22%`** | **`₹63,180`** | `₹9,652.50` | **Unaffordable on ₹50k (`19.3%`)** |

**Proof Conclusion:** At `₹50,000–₹1,00,000` capital, trading **`3` lots is NOT compatible with moderate risk control**. Even **`1` lot** at `₹144–₹225` risks **`2.05%–5.27%`**, requiring either:
- Staying strictly at **`1` lot** (dropping the instructor's 3-lot partial-exit split until capital grows or premium is `<= ₹81–₹121`), OR
- Selecting slightly OTM/smaller-SL Spot setups (`S-12`/`S-08`) or higher capital allocation (`₹1L`) for `2`-lot partial scaling only when `2 × planned_SL <= 2%` capital.

---

## 2. Four Risk Layers Explicitly Distinguished

1. **Maximum Theoretical Loss (`Option Buyer`):** `100%` of deployed premium (`entry_price × qty`) if exchange halts or catastrophic gap occurs (`₹5,265–₹14,625` per `1` lot). *Never deploy >30%–40% of capital into a single open option position.*
2. **Planned Stop-Loss Risk:** Nominal rupee loss at the strategy's defined SL trigger (`SL_pts × qty`), excluding bar-close overshoot & slippage.
3. **Actual Execution Risk:** `Planned SL Loss + Candle-Close Overshoot + Slippage + Brokerage/STT/Exchange Taxes`. Because `S-12`, `S-08`, `S-37`, and `S-47a` all evaluate SL **on candle close**, a sudden spike can realize **`1.3× to 2.0×`** the planned SL loss before the bar finishes! Every automated setup therefore needs a **hard broker catastrophe SL** (e.g., `1.5×–1.75×` planned SL or `<= 3%` equity max).
4. **Capital & Margin Requirement (`Buyer` vs `Seller`):**
   - **CE/PE Buying (Primary Scope):** `100%` cash upfront = `premium × qty`; zero SPAN shock/margin shortfall risk.
   - **Naked Option Selling (`S-08` `Sell Call`/`Sell Put` / `S-35`):** Requires full exchange SPAN + Exposure margin (`~₹65,000–₹1,10,000+` per single lot depending on index level & VIX) with **uncapped tail gap risk** (`> ₹50,000` budget completely unsuitable; even on `₹1,00,000` leaves zero buffer for drawdown or a 2nd lot!).

---

## 3. Effect of Per-Trade Risk Percentages (`₹50,000` vs `₹1,00,000`)

| Proposed Risk Tier | Risk `%` / Trade | ₹ Budget @ `₹50,000` | ₹ Budget @ `₹1,00,000` | Daily Stop Cap (`2×` trade risk) | Practical Implication (`65`-lot, SL `~22–32 pts`) |
|--------------------|------------------|----------------------|------------------------|-----------------------------------|--------------------------------------------------|
| **Ultra-Conservative** | `0.5%` | `₹250` | `₹500` | `1.0%` (`₹500` / `₹1,000`) | Too tight for `1` lot Nifty options (`₹1,460–₹2,050` min SL -> `100%` signals skipped at `₹50k`). |
| **Conservative** | `1.0%` | `₹500` | **`₹1,000`** | `2.0%` (`₹1,000` / `₹2,000`) | Tight at `₹50k`; workable at `₹1L` only for smaller Spot SL (`~15–20` option pts) or cheaper strikes (`S_k <= 64`). |
| **Moderate (Proposed Target)** | **`1.5% – 2.0%`** | **`₹750 – ₹1,000`** | **`₹1,500 – ₹2,000`** | **`3.0% – 4.0%`** (`₹1.5k–₹2k` / `₹3k–₹4k`) | Matches Vinayakk's `session_7` `1–1.5%` (`2%` max) ceiling. At `₹1L`, fits `1` lot up to `S_k = 121–144` (`~₹1,850–₹2,050`). At `₹50k`, even `1` lot at `₹81` (`₹1,462.50` SL) exceeds `2%` (`2.93%`) — requires **higher risk tolerance per single trade (`~3%` = `1` lot `S_k <= 81`) OR trading `₹1,00,000` capital**. |

---

## 4. Proposed Automated Risk & Circuit-Breaker Controls *(Not Proven Optimal)*

| Control | Proposed Rule Value | Rationale & Grounding |
|---------|--------------------|-----------------------|
| **Max Risk Per Trade** | `1.5%` target / `2.0%` hard planned ceiling *(or strict `1`-lot cap with `SL_cost <= ₹2,000` on `₹50k–₹1L`)* | Honors instructor's `session_7 01:44:19` `2%` ceiling without letting unfeasible fractional lots block all trades blindly; skip trade if `1 lot × planned_SL > budget`. |
| **Max Daily Loss** | `3.0% – 4.0%` of equity (`2` full SL hits) | Enforces daily trading halt after two clean full stop-outs. |
| **Max Open Positions** | **`1`** concurrent Nifty option position | Avoids overlapping correlated exposure (`₹50k–₹1L` budget). |
| **Max Trades / Day** | **`2` entries** *(allowing max `1` reversal; `<= 3` in `S-07`/`S-4`)* | Prevents overtrading & brokerage bleed on choppy days. |
| **Consecutive-Loss Protection** | Pause / review or cut size by `50%` (e.g., force cash / `S_k <= 81`) after **`4` consecutive losing days** or **`-10%` drawdown** | Prevents compounding losses (`-50%` requires `+100%` recovery, `session_7 01:47:00`). |
| **Position Sizing & Partial Exits** | **`1` lot** if `₹50k` or wide SL; **`2` lots** on `₹1L` only when `2 × planned_SL <= 2%` (Book `50%` at `T1`/`S_{k+1}`, trail `50%` to cost) | Adapts instructor's 2/3-lot partial-profit model safely to `₹50k–₹1L`. |
| **No Averaging Down** | Hard code block against adding to losing positions (`Session_9_p1 01:45:57`) | Strictly enforced in order manager. |
| **Mandatory EOD Exit & No Overnight** | Reject new entries after `15:00–15:10`; auto-exit all open positions by **`15:15` IST** (`POB_6.png`, `session_9_p2 00:40:00`) | Zero overnight gap risk; avoids broker `15:20` MIS auto-square-off penalties. |
