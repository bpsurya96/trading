# Options Execution Analysis — Nifty Intraday CE/PE Translation

A Nifty Spot signal (`S-12`, `S-08`, `S-47a`) is **not** automatically a valid options trade. Option premiums are non-linear derivatives governed by Spot delta, gamma convexity, theta decay, implied volatility (`IV`), and strike microstructure.

---

## 1. Instrument & Strike Selection Analysis

| Dimension | Instructor Rules | Independent Options Execution Evaluation (`₹50k–₹1L` Intraday Buyer) | Proposed Backtest Rule |
|-----------|-----------------|-----------------------------------------------------------------------|------------------------|
| **Direction (`CE` vs `PE`)** | Bullish Spot breakout -> Buy CE; Bearish Spot breakdown -> Buy PE. | Direct long CE / long PE gives strictly **defined max loss** (`premium × lot_size`). Naked Call/Put writing excluded from initial scope. | Long CE / Long PE only. |
| **Moneyness (`ATM` vs `ITM` vs `OTM`)** | `S-12` (`00:01:52`, `00:51:23`) buys nearest ATM/slightly OTM; `S-32` has OTM `MEDIAM`/`HERO ZERO` (`C-03`); `S-37` picks nearest strike to Open. | OTM options carry lower Delta (`0.20–0.35`) and accelerate theta decay during slow Spot consolidations (`S-12 3m` retest or `S-47a` midday hold). Slight **ITM (`+1` to `+2` strikes, Delta `0.55–0.65`) or ATM (Delta `~0.50`)** tracks Spot moves far more reliably on breakouts. | Test **ATM** and **1-Strike ITM** separately; exclude deep OTM `"Hero Zero"`. |
| **Strike Step (`50` vs `100`)** | Conflict `C-07`: Positional strictly avoids `x50`, whereas Intraday / `<= 2 DTE` explicitly allows `x50` (`Session_9_p2 00:03:01`, `Session_10 01:27:57`). | On Nifty, `50`-pt strikes near ATM have tight liquidity and minimal bid-ask friction, reducing Spot-to-ATM rounding distance to `<= 25 pts`. | Use **`50`-pt step** near ATM (`round(Spot / 50) * 50`); compare against `100`-pt step only if spread widens. |
| **Expiry Selection** | Weekly nearest expiry in intraday (`S-37`); Monthly/Next-Month for `1H` positional (`S-33`, `S-06`). | On **`0 DTE` (expiry day)**, ATM gamma explodes and theta erodes premiums sharply in the afternoon (hurting `S-47a` bar `30–40` entries or slow `S-12` trends). Conversely, early-week current weekly gives best liquidity + moderate theta. | Trade **Current Weekly** when `DTE >= 1–2`; on **`0 DTE`**, roll intraday entries after `11:00` (or all day on `0 DTE`) to **Next Weekly** (`[PROPOSED]` test variable). |
| **Premium & Affordability** | `S-37` shows premiums `₹81–₹225+` (`L=65`). | At lot size `65`, `₹150` option = `₹9,750/lot`; `₹250` option = `₹16,250/lot`. Very cheap (`< ₹30–₹50`) options suffer high % tick spread (`₹0.05` + slippage) and low Delta; expensive deep ITM (`> ₹350`) ties up excessive margin per lot on `₹50k`. | Target liquid premiums roughly in **`₹70–₹250`** band (test sensitivity to `S_k` caps). |
| **Liquidity & Bid-Ask Spread** | Instructed implicitly (`Session_6 01:22:38` avoids illiquid MCX). | Nifty near-ATM weekly options are India's deepest derivatives contracts, typically showing tight `1–2` tick (`₹0.05–₹0.10`) spreads in normal sessions, widening briefly around `09:15` open spikes or sudden VIX jumps. | Model explicit **slippage + spread penalty** (`e.g., 0.25%–0.50%` of premium or `₹0.50–₹1.50`/unit round-trip) in Phase 3. |

---

## 2. Independent Greeks & Volatility Risk Controls *(Not Instructor Rules)*

Although the curriculum omits formal Greeks (`Session_9_p1 00:00:16`), automated option buying **must account for them** as execution-risk realities:

1. **Delta (`Δ`) — Why Spot `POB` Points != Option Points:**
   - If Spot `5m POB` range is `R = 40 pts`, `Bull Decider` to `T1` (`0.640R`) is **`~25.6 Spot pts`**. At ATM Delta `0.50`, theoretical option gain is only **`~12.8 pts`** (minus theta & slippage!). Using Spot POB targets on narrow opening bars easily creates poor option R:R if transaction costs + spread consume `1–2` premium points.
   - *Implication:* Either apply `S-37` native option levels (`Config 2`), or enforce a minimum Spot anchor range $R_{\min}$ (e.g., `>= 25–30 pts` Spot for `S-12`/`S-47a`) so Delta-adjusted `T1` justifies execution costs.
2. **Gamma (`Γ`) — Double-Edged Sword on Expiry Day:**
   - Near `0 DTE`, Delta swings violently from `0.50` to `0.15` on brief pullbacks (such as the mandatory `S-12` `3m` Decider retest!) or spikes during `S-08` gap reversals. Spot candle-close SL may translate into a much larger %-premium loss on `0 DTE` than early in the week.
3. **Theta (`Θ`) — Time Decay vs. "Wait for Retracement & Hold to 15:15":**
   - `S-12`, `S-08`, and `S-47a` all wait for breakout + retracement and allow holding winners to `15:15`. If Nifty stalls sideways inside `[Decider, T1]` for 2–3 hours, Spot never hits `Bull SL`, **yet the CE premium bleeds steady Theta**, causing losses even without a Spot stop-out!
   - *Control to Test:* Compare Spot-only SL vs **Spot SL OR Option-side `S-37` / time-stop decay guard**.
4. **Implied Volatility (`IV`) Crush on Gap Days (`S-08`) & Event Opens:**
   - Overnight uncertainty inflates `INDIAVIX` and opening option `IV` at `09:15`. Once gap direction stabilizes by `09:30–09:45`, **`IV` often mean-reverts downward**, compressing Call and Put premiums simultaneously even as Spot drifts mildly (`vega` drag). This explains why Spot-based `S-08` breakouts must be verified directly against **historical Option OHLC** rather than inferred from Spot points.

---

## 3. Execution Feasibility & Data Resolution Audit

| Question | Phase 2 Technical Assessment |
|----------|-----------------------------|
| **Is historical Option OHLC required?** | **Yes — mandatory for ALL configurations (`Configs 1–5`).** Even Spot-triggered `Config 1`, `3`, and `4` cannot validate true CE/PE PnL, IV crush, Theta bleed, or SL slippage from Spot OHLC proxies alone. |
| **Is `1m` data required or is `5m` sufficient?** | **`1m` OHLC is needed** for accurate `3m` resampling (`S-12`), intrabar catastrophic SL / slippage realism, and `God` (`S-10`) testing; **`5m` is sufficient** for initial coarse screening of `S-08`, `S-37 (5m)`, and `S-47a`. |
| **Is Bid/Ask data necessary?** | Ideal for `09:15` opening ticks and fast breakouts; if unavailable in historical archives, Phase 3 must apply a conservative **synthetic spread + market-impact slippage model** (`>= 0.5–1.5 pts` round-trip) rather than zero-slippage fills. |
| **Can candle-close SL be executed cleanly?** | **Yes, with latency & overshoot risk.** Because orders trigger *at bar close* (`e.g., 3m/5m/15m close`), the market fill occurs at the next tick/bar open. If a sudden spike drops Spot 40 pts inside a single `3m` bar before closing `< Bull SL`, actual realized option loss can be `2×` the planned SL distance! **Hard emergency broker SL** (`<= 2%–2.5%` equity) is essential alongside software candle-close evaluation. |
| **How does Spot vs Option `S-37` differ?** | Under **`Config 1`**, Spot levels trigger fills directly (`theta` can hurt even if Spot SL stays untouched). Under **`Config 2` (`S-37`)**, dual Spot+Option opening breakout filters out decaying premiums, and SL `(S_k + S_{k-3})/2` caps premium drawdown directly in rupees. |
