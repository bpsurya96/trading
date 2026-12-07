"""Configuration 4 — S-47a Intraday Opening-Price Digit-Sum Combo Candle Strategy."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, time
from decimal import Decimal
from typing import Literal, Optional

from backtester.data_loader import MarketDataStore
from backtester.math_engines import compute_combo_timing, compute_pob_levels, resolve_strike
from backtester.models import EntryIntent


@dataclass(frozen=True)
class ComboConfig:
    """Formal rules for S-47a with explicit 09:07 pre-open data integrity guard."""

    require_0907_preopen: bool = True
    allow_0915_open_deviation: bool = False  # Never silently substitute 09:15 for 09:07
    prefer_25_direct: bool = True
    one_indexed_bars: bool = False  # False matches TradingView frame_007 (09:15 + K*5m)
    min_bar_range_for_direct_pob: float = 25.0
    use_s13_swing_pob_when_narrow: bool = True
    use_recent_swing_sl: bool = True
    swing_sl_lookback_bars: int = 12
    target_order: Literal["sorted", "script"] = "sorted"
    moneyness: Literal["ATM", "ITM_1"] = "ATM"
    strike_step: int = 50
    min_expiry_dte: int = 0
    only_combo_days: bool = False


class ComboTimingStrategy:
    """Config 4: 09:07 digit-sum timing bar K on 5m chart + S-12/S-13 POB targets."""

    strategy_id = "S-47a"

    def __init__(self, config: Optional[ComboConfig] = None):
        self.config = config or ComboConfig()
        self.config_name = f"Config4_Combo_pre0907_{self.config.require_0907_preopen}"

    def generate_day_intents(self, d: date, store: MarketDataStore) -> tuple[list[EntryIntent], list[str]]:
        cfg = self.config
        ctx = store.get_daily_context(d)
        bars_5m = store.get_spot_bars(d, "5m")
        if not bars_5m:
            return [], ["Missing 5m Spot bars for S-47a"]

        open_val: Optional[Decimal] = ctx.preopen_0907
        open_source = "09:07_preopen"
        if open_val is None:
            if cfg.require_0907_preopen and not cfg.allow_0915_open_deviation:
                return [], ["Blocked: authentic 09:07 historical pre-open quote unavailable"]
            open_val = Decimal(f"{bars_5m[0].open:.2f}")
            open_source = "09:15_MOD_DEVIATION"

        calc = compute_combo_timing(open_val, prefer_25_direct=cfg.prefer_25_direct)
        if cfg.only_combo_days and calc.combo_type == "NON_COMBO":
            return [], [f"Non-combo day ({calc.n_int}/{calc.n_dec}) skipped under only_combo_days"]

        bar_idx = calc.bar_k - 1 if cfg.one_indexed_bars else calc.bar_k
        if bar_idx < 0 or bar_idx >= len(bars_5m):
            return [], [f"Timing bar index {bar_idx} out of 5m session bounds ({len(bars_5m)})"]

        bar_k = bars_5m[bar_idx]
        if bar_k.timestamp.time() >= time(14, 30):
            return [], [f"Bar K ({bar_k.timestamp.time()}) leaves insufficient session before 15:15"]

        box_hi, box_lo = bar_k.high, bar_k.low
        prior_bars = bars_5m[: bar_idx + 1]
        prior_swing_hi = max(b.high for b in prior_bars[-cfg.swing_sl_lookback_bars :])
        prior_swing_lo = min(b.low for b in prior_bars[-cfg.swing_sl_lookback_bars :])

        if bar_k.bar_range >= cfg.min_bar_range_for_direct_pob:
            bull_pob = compute_pob_levels(box_hi, box_lo, cfg.target_order)
            bear_pob = bull_pob
        elif cfg.use_s13_swing_pob_when_narrow:
            # S-13: pair Timing candle extreme with prior session opposite swing
            sess_low = min(b.low for b in prior_bars)
            sess_high = max(b.high for b in prior_bars)
            bull_pob = compute_pob_levels(box_hi, min(sess_low, box_lo - 0.05), cfg.target_order)
            bear_pob = compute_pob_levels(max(sess_high, box_hi + 0.05), box_lo, cfg.target_order)
        else:
            bull_pob = compute_pob_levels(box_hi, box_lo, cfg.target_order)
            bear_pob = bull_pob

        expiry = store.resolve_expiry(d, min_dte=cfg.min_expiry_dte)
        broken_side: Optional[Literal["BULL", "BEAR"]] = None

        for bar in bars_5m[bar_idx + 1 :]:
            if bar.timestamp.time() >= time(15, 0):
                break
            if broken_side is None:
                if bar.close > box_hi:
                    broken_side = "BULL"
                elif bar.close < box_lo:
                    broken_side = "BEAR"
                continue

            if broken_side == "BULL":
                sl = min(box_lo, prior_swing_lo) if cfg.use_recent_swing_sl else box_lo
                if bar.low <= box_hi and bar.close > sl:
                    strike = resolve_strike(bar.close, "CE", cfg.moneyness, cfg.strike_step)
                    return [
                        EntryIntent(
                            strategy_id=self.strategy_id,
                            direction="LONG",
                            option_type="CE",
                            strike=strike,
                            expiry=expiry,
                            signal_time=bar.timestamp,
                            spot_entry_ref=box_hi,
                            spot_sl_level=sl,
                            spot_targets=bull_pob.bull_targets[:4],
                            sl_eval_mode="spot_close",
                            sl_timeframe="5m",
                            metadata={
                                "combo_type": calc.combo_type,
                                "bar_k": str(calc.bar_k),
                                "open_source": open_source,
                            },
                        )
                    ], []
                if bar.close <= sl:
                    broken_side = None
            else:
                sl = max(box_hi, prior_swing_hi) if cfg.use_recent_swing_sl else box_hi
                if bar.high >= box_lo and bar.close < sl:
                    strike = resolve_strike(bar.close, "PE", cfg.moneyness, cfg.strike_step)
                    return [
                        EntryIntent(
                            strategy_id=self.strategy_id,
                            direction="LONG",
                            option_type="PE",
                            strike=strike,
                            expiry=expiry,
                            signal_time=bar.timestamp,
                            spot_entry_ref=box_lo,
                            spot_sl_level=sl,
                            spot_targets=bear_pob.bear_targets[:4],
                            sl_eval_mode="spot_close",
                            sl_timeframe="5m",
                            metadata={
                                "combo_type": calc.combo_type,
                                "bar_k": str(calc.bar_k),
                                "open_source": open_source,
                            },
                        )
                    ], []
                if bar.close >= sl:
                    broken_side = None

        return [], [f"Bar K={calc.bar_k} ({calc.combo_type}) yielded no confirmed breakout + retest"]
