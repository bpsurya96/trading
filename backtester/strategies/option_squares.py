"""Configuration 2 — S-37 Intraday Options Square Numbers Strategy."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, time
from typing import Literal, Optional

from backtester.data_loader import MarketDataStore
from backtester.math_engines import (
    compute_square_plan_long,
    find_qualifying_square_k,
    round_strike_half_up,
)
from backtester.models import EntryIntent, OptionType
from backtester.strategies.base import FilterSettings, evaluate_pre_trade_filters


@dataclass(frozen=True)
class OptionSquaresConfig:
    """Formal parameters for S-37 standalone option-chart square ladder."""

    timeframe: Literal["5m", "15m"] = "15m"
    strike_step: int = 50
    min_square_k: int = 5   # 25 minimum premium (avoids k<=3 zero boundary)
    max_square_k: int = 16  # 256 cap for ₹50k-₹1L capital affordability
    square_fill_mode: Literal["at_or_above", "nearest"] = "at_or_above"
    target_count: int = 3
    min_expiry_dte: int = 0
    filters: FilterSettings = field(default_factory=FilterSettings)


class OptionSquaresStrategy:
    """Config 2: Dual Spot + Option opening breakout with n^2 ladder & 3-step midpoint SL."""

    strategy_id = "S-37"

    def __init__(self, config: Optional[OptionSquaresConfig] = None):
        self.config = config or OptionSquaresConfig()
        self.config_name = f"Config2_S37_{self.config.timeframe}_{self.config.square_fill_mode}"

    def _try_side(
        self,
        option_type: OptionType,
        spot_bars,
        opt_bars,
        strike: int,
        expiry: date,
    ) -> tuple[Optional[EntryIntent], Optional[str]]:
        cfg = self.config
        if len(spot_bars) < 2 or len(opt_bars) < 2:
            return None, f"Insufficient {option_type} option bars for S-37"

        spot_open_hi, spot_open_lo = spot_bars[0].high, spot_bars[0].low
        opt_open_hi = opt_bars[0].high
        opt_by_ts = {b.timestamp: b for b in opt_bars[1:]}

        for sb in spot_bars[1:]:
            if sb.timestamp.time() >= time(15, 0):
                break
            ob = opt_by_ts.get(sb.timestamp)
            if ob is None:
                continue

            spot_broke = sb.close > spot_open_hi if option_type == "CE" else sb.close < spot_open_lo
            opt_broke = ob.close > opt_open_hi
            if spot_broke and not opt_broke:
                continue  # Theta divergence guard: Spot moved but option failed its opening high
            if spot_broke and opt_broke:
                k = find_qualifying_square_k(
                    ob.close,
                    mode=cfg.square_fill_mode,
                    min_k=cfg.min_square_k,
                    max_k=cfg.max_square_k,
                )
                if k is None:
                    return None, f"{option_type} close ₹{ob.close:.2f} outside square band [{cfg.min_square_k**2}, {cfg.max_square_k**2}]"
                plan = compute_square_plan_long(k, target_count=cfg.target_count)
                return (
                    EntryIntent(
                        strategy_id=self.strategy_id,
                        direction="LONG",
                        option_type=option_type,
                        strike=strike,
                        expiry=expiry,
                        signal_time=ob.timestamp,
                        spot_entry_ref=sb.close,
                        spot_sl_level=None,
                        option_entry_price_override=float(plan.entry_square),
                        option_sl_level=plan.closing_sl,
                        option_targets=tuple(float(t) for t in plan.targets),
                        sl_eval_mode="option_close",
                        sl_timeframe=cfg.timeframe,
                        metadata={"entry_sq": str(plan.entry_square), "mid_sl": f"{plan.closing_sl:.2f}"},
                    ),
                    None,
                )
        return None, None

    def generate_day_intents(self, d: date, store: MarketDataStore) -> tuple[list[EntryIntent], list[str]]:
        cfg = self.config
        skips: list[str] = []
        ctx = store.get_daily_context(d)
        spot_bars = store.get_spot_bars(d, cfg.timeframe)
        if len(spot_bars) < 2:
            return [], ["Missing Spot bars for S-37"]

        ok_filt, filt_msg = evaluate_pre_trade_filters(ctx, spot_bars[0].open, cfg.filters)
        if not ok_filt:
            return [], [filt_msg]

        expiry = store.resolve_expiry(d, min_dte=cfg.min_expiry_dte)
        if expiry is None:
            return [], ["No option expiry resolved for date"]

        atm_strike = round_strike_half_up(spot_bars[0].open, step=cfg.strike_step)
        candidates: list[EntryIntent] = []

        for side in ("CE", "PE"):
            opt_bars = store.get_option_bars(d, atm_strike, side, cfg.timeframe, expiry=expiry)  # type: ignore[arg-type]
            intent, skip = self._try_side(side, spot_bars, opt_bars, atm_strike, expiry)  # type: ignore[arg-type]
            if intent is not None:
                candidates.append(intent)
            elif skip:
                skips.append(skip)

        # Keep earliest valid chronological signal across CE / PE
        candidates.sort(key=lambda x: x.signal_time)
        if not candidates and not skips:
            skips.append("No dual Spot+Option breakout qualified for S-37")
        return candidates[:1], skips
