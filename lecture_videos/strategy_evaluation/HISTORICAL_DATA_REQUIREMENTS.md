# Historical Data Requirements & Feasibility Matrix

**Strict Policy:** Do **not** purchase data, connect live broker accounts, or substitute incomplete proxies silently without documenting limitations.

---

## 1. Master Data Requirements Matrix

| Dataset | Granularity | Required Fields | Required For | Minimum History | Priority |
|---------|-------------|-----------------|--------------|-----------------|----------|
| **Nifty 50 Spot Index** | `1m` | `timestamp, O, H, L, C` (`09:15–15:30` IST) | `S-12` (resamples cleanly to `3m`), `S-10` (`Tier 2`), fine SL checks | `2–3+` years (ideally `5` yrs) | **Critical** |
| **Nifty 50 Spot Index** | `5m` & `15m` | `timestamp, O, H, L, C` | `S-12`, `S-08`, `S-37` (Spot check), `S-47a` (`5m` bar `K`) | `3–5` years | **Critical** |
| **Nifty 50 Spot Index** | `1D` | `Date, O, H, L, C` | `S-12` `1D` filter, `S-08` `C_prev`, `S-31` contraction | `3–5` years | **Critical** |
| **India VIX Index** | `1D` *(+ Weekly)* | `Date, O, H, L, C` | `S-31` (Dec 31 & daily check), `S-36` (`EM` calculation) | `3–5` years | **High** |
| **Nifty Weekly/Monthly Options (`CE` & `PE`)** | `1m` & `5m` | `timestamp, expiry, strike, type, O, H, L, C, volume, oi` | **`S-37` (`5m`/`15m`)**, realistic CE/PE PnL, Theta/IV audit (`Configs 1–5`) | `2–3` years (`ATM ± 5` strikes, `50`-pt step) | **Critical** |
| **Nifty Historical Lot Sizes & Expiry Calendar** | Effective Date Table | `effective_date, lot_size, tick_size, weekly_expiry_day, holidays` | Accurate `₹50k–₹1L` margin, risk sizing (`65` vs `75` vs `50` vs `25`), DTE | Full backtest window | **Critical** |
| **Historical `09:07` Pre-Open Index Quote** | Daily `09:07` IST | `Date, preopen_equilibrium_price` | **`S-47a` (`Combo Candle` `Config 4`)** | `2–3` years | **Data-Gated** |
| **Intraday L1 Orderbook / Bid-Ask** | `1m` / Tick snapshots | `best_bid, best_ask, spread` | Realistic fill slippage around `09:15–09:45` & breakouts | Optional (fallback: synthetic spread model) | **Recommended** |

---

## 2. Candidate Data Sources (Evaluated Without Connection / Purchase)

| Source / Category | Coverage Notes | Limitations / Gaps to Verify Before Sourcing |
|-------------------|----------------|-----------------------------------------------|
| **NSE Official Archives (`Bhavcopy`, Index Daily CSVs, Pre-Open Reports)** | Free official `1D` Spot, `INDIAVIX`, daily Futures/Options closing data, expiry dates, and NSE Pre-Open Equity session files. | No free historical `1m`/`5m` intraday option bars; verify whether NSE daily Spot `Open` in official daily reports equals the `09:07` pre-open price or `09:15:00` first trade! |
| **Indian Broker Historical APIs** *(Zerodha Kite, Dhan, Fyers, ICICI Breeze, Angel One SmartAPI)* | Broker accounts typically offer intraday `1m`/`5m` Spot (`~3–5+` yrs depending on vendor) and varying retention for **expired** Nifty Options contracts (`Breeze` & continuous-option feeds often carry deeper expired option chains; standard Kite history drops expired strikes without continuous API/special plans). | Broker OHLC feeds commonly start at **`09:15`** and omit separate `09:07` pre-open index ticks (unless daily `Open` field reflects pre-open equilibrium — **must verify empirically against `09:07` vs `09:15`!**). Generally no historical L1 Bid-Ask quotes. |
| **Dedicated Historical Vendors** *(TrueData, Global Datafeeds / GFDL, AlgoTest / QuantReplay / Kaggle-NSE archives)* | Specialized tick/`1m` NSE expired options chains (`ATM ± N` strikes, historical lot sizes, volume, sometimes L1 quotes). | Commercial cost; requires license inspection before any purchase. |

---

## 3. Specific Verification Focus: Strategy D (`S-47a`) `09:07` Pre-Open Data

- **Why `09:07` Precision Matters:** `S-47a` sums **exact integer and decimal digits** of the `09:07` pre-open index price (`Session_11 00:10:55`, `00:25:37`). A difference of even `₹0.05` (`24361.45` vs `24361.50` -> `25` vs `21`) completely changes the selected `5m` bar `K` and Combo Type!
- **Known Verification Question:** Does the vendor's `1D` candle `Open` (or `09:15` `5m` bar `Open`) actually equal the `09:07–09:08` NSE pre-open equilibrium index value, or is it the first continuous-market trade tick after `09:15:00`?
- **Non-Mutating Research Alternative (If Historical `09:07` Ticks Are Unavailable):**
  1. First inspect a sample of live/recent trading days comparing `09:07` NSE pre-open index print vs daily `Open` / `09:15` bar `Open`.
  2. If historical `09:07` values cannot be sourced cleanly, **quarantine `S-47a` (`Config 4`)** from retrospective `2–5` year backtests and collect **`09:07` forward live snapshots daily** in paper mode, OR explicitly label any `09:15 Open` test as a **separate derivative experiment (`S-47a-MOD`)** rather than claiming it validates `S-47a`.

---

## 4. Critical Data Quality Checks Before Phase 3

1. **NSE Expiry-Day Shifts:** Nifty weekly expiry day changed historically (`Thursday -> Tuesday/Thursday` across periods and holiday shifts); derive `DTE` dynamically from actual contract `expiry_date` rather than assuming a fixed weekday!
2. **Timestamp Alignment (`09:15` Bar Convention):** Confirm whether `09:15` `5m` bar represents `[09:15:00, 09:19:59]` (TradingView/India standard) vs bar-close timestamp (`09:20:00`) before coding `S-08`, `S-12`, and `S-47a` bar index `K`.
3. **Survivor/Zero-Volume Illiquid Strikes:** Filter zero-volume / stale `1m`/`5m` option bars on distant OTM strikes so synthetic closes never distort `S-37` tests.
4. **No Silent Substitution:** Never backtest Option strategies (`Configs 1–5`) using linear Spot delta estimates (`0.5 * ΔSpot`) in place of true historical Option OHLC without labeling it an **approximation-only sanity check**.
