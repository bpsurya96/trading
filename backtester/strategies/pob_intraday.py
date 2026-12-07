"""Configuration 1 — S-12 POB Intraday Breakout Strategy."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, time
from typing import Literal, Optional

from backtester.data_loader import MarketDataStore
from backtester.math_engines import compute_pob_levels, resolve_strike
from backtester.models import Bar, EntryIntent, OptionType
from backtester.strategies.base import FilterSettings, evaluate_pre_trade_filters


@dataclass(frozen=True)
class POBIntradayConfig:
    """Explicit configuration variants for S-12 (preserving Phase 2 contradictions)."""

    anchor_tf: Literal["1m", "5m", "15m"] = "5m"
    retest_tf: Literal["1m", "3m"] = "3m"
    daily_filter_mode: Literal["strict_decider", "range_only", "off"] = "strict_decider"
    target_order: Literal["sorted", "script"] = "sorted"
    execution_mode: Literal["1A_spot_only", "1B_spot_plus_opt_open"] = "1A_spot_only"
    moneyness: Literal["ATM", "ITM_1"] = "ATM"
    strike_step: int = 50
    min_anchor_range_pts: float = 20.0
    retest_touch_tol_pts: float = 1.0
    max_target_index: int = 4
    min_expiry_dte: int = 0
    filters: FilterSettings = field(default_factory=FilterSettings)


class POBIntradayStrategy:
    """Config 1: Daily POB filter + opening anchor POB + 3m/1m Decider retest."""

    strategy_id = "S-12"

    def __init__(self, config: Optional[POBIntradayConfig] = None):
        self.config = config or POBIntradayConfig()
        self.config_name = (
            f"Config1_{self.config.anchor_tf}_{self.config.execution_mode}_{self.config.target_order}"
        )

    def _check_daily_regime(
        self,
        bar_close: float,
        daily_pob,
        direction_side: Literal["BULL", "BEAR"],
    ) -> bool:
        mode = self.config.daily_filter_mode
        if mode == "off" or daily_pob is None:
            return True
        if mode == "range_only":
            return (
                bar_close > daily_pob.anchor_high
                if direction_side == "BULL"
                else bar_close < daily_pob.anchor_low
            )
        return (
            bar_close > daily_pob.bull_decider
            if direction_side == "BULL"
            else bar_close < daily_pob.bear_decider
        )

    def _option_open_confirmed(
        self,
        store: MarketDataStore,
        d: date,
        strike: int,
        option_type: OptionType,
        expiry: Optional[date],
        signal_time,
    ) -> bool:
        opt_bars = store.get_option_bars(d, strike, option_type, self.config.anchor_tf, expiry=expiry)
        if len(opt_bars) < 2:
            return False
        opt_open_high = opt_bars[0].high
        candidates = [b for b in opt_bars[1:] if b.timestamp <= signal_time]
        return any(b.close > opt_open_high for b in candidates)

    def generate_day_intents(self, d: date, store: MarketDataStore) -> tuple[list[EntryIntent], list[str]]:
        cfg = self.config
        skips: list[str] = []
        ctx = store.get_daily_context(d)
        anchor_bars = store.get_spot_bars(d, cfg.anchor_tf)
        exec_bars = store.get_spot_bars(d, cfg.retest_tf)
        if not anchor_bars or not exec_bars:
            return [], ["Missing intraday Spot OHLC bars"]

        ok_filt, filt_msg = evaluate_pre_trade_filters(ctx, anchor_bars[0].open, cfg.filters)
        if not ok_filt:
            return [], [filt_msg]

        anchor = anchor_bars[0]
        if anchor.bar_range < cfg.min_anchor_range_pts:
            return [], [f"Anchor {cfg.anchor_tf} range {anchor.bar_range:.1f} < min {cfg.min_anchor_range_pts}"]

        daily_pob = None
        if ctx.prev_spot_bar is not None and ctx.prev_spot_bar.bar_range > 0:
            daily_pob = compute_pob_levels(ctx.prev_spot_bar.high, ctx.prev_spot_bar.low, cfg.target_order)

        pob = compute_pob_levels(anchor.high, anchor.low, cfg.target_order)
        expiry = store.resolve_expiry(d, min_dte=cfg.min_expiry_dte)

        # Find first anchor-TF breakout close beyond Bull or Bear Decider (before 15:05)
        intents: list[EntryIntent] = []
        breakout_side: Optional[Literal["BULL", "BEAR"]] = None
        breakout_end_time = None

        anchor_mins = int(cfg.anchor_tf.rstrip("m"))
        for bar in anchor_bars[1:]:
            if bar.timestamp.time() >= time(15, 0):
                break
            if bar.close > pob.bull_decider and self._check_daily_regime(bar.close, daily_pob, "BULL"):
                breakout_side = "BULL"
                breakout_end_time = bar.timestamp
                break
            if bar.close < pob.bear_decider and self._check_daily_regime(bar.close, daily_pob, "BEAR"):
                breakout_side = "BEAR"
                breakout_end_time = bar.timestamp
                break

        if breakout_side is None or breakout_end_time is None:
            return [], ["No POB Decider breakout passing Daily regime filter"]

        # Scan retest_tf bars AFTER breakout anchor bar closes
        retest_bars = [
            b for b in exec_bars
            if ((b.timestamp - breakout_end_time).total_seconds() >= anchor_mins * 60)
            and b.timestamp.time() < time(15, 5)
        ]
        for rb in retest_bars:
            if breakout_side == "BULL":
                touched = rb.low <= (pob.bull_decider + cfg.retest_touch_tol_pts)
                sl_intact = rb.close > pob.bull_sl
                if touched and sl_intact:
                    strike = resolve_strike(rb.close, "CE", cfg.moneyness, cfg.strike_step)
                    if cfg.execution_mode == "1B_spot_plus_opt_open" and not self._option_open_confirmed(
                        store, d, strike, "CE", expiry, rb.timestamp
                    ):
                        skips.append(f"Config 1B blocked CE {strike}: option not above opening {cfg.anchor_tf} high")
                        break
                    intents.append(
                        EntryIntent(
                            strategy_id=self.strategy_id,
                            direction="LONG",
                            option_type="CE",
                            strike=strike,
                            expiry=expiry,
                            signal_time=rb.timestamp,
                            spot_entry_ref=pob.bull_decider,
                            spot_sl_level=pob.bull_sl,
                            spot_targets=pob.bull_targets[: cfg.max_target_index],
                            sl_eval_mode="spot_close",
                            sl_timeframe=cfg.retest_tf,
                            metadata={"anchor_range": f"{anchor.bar_range:.2f}", "side": "BULL"},
                        )
                    )
                    break
                if rb.close <= pob.bull_sl:
                    skips.append("Bullish breakout closed below SL before valid Decider retest")
                    break
            else:
                touched = rb.high >= (pob.bear_decider - cfg.retest_touch_tol_pts)
                sl_intact = rb.close < pob.bear_sl
                if touched and sl_intact:
                    strike = resolve_strike(rb.close, "PE", cfg.moneyness, cfg.strike_step)
                    if cfg.execution_mode == "1B_spot_plus_opt_open" and not self._option_open_confirmed(
                        store, d, strike, "PE", expiry, rb.timestamp
                    ):
                        skips.append(f"Config 1B blocked PE {strike}: option not above opening {cfg.anchor_tf} high")
                        break
                    intents.append(
                        EntryIntent(
                            strategy_id=self.strategy_id,
                            direction="LONG",
                            option_type="PE",
                            strike=strike,
                            expiry=expiry,
                            signal_time=rb.timestamp,
                            spot_entry_ref=pob.bear_decider,
                            spot_sl_level=pob.bear_sl,
                            spot_targets=pob.bear_targets[: cfg.max_target_index],
                            sl_eval_mode="spot_close",
                            sl_timeframe=cfg.retest_tf,
                            metadata={"anchor_range": f"{anchor.bar_range:.2f}", "side": "BEAR"},
                        )
                    )
                    break
                if rb.close >= pob.bear_sl:
                    skips.append("Bearish breakout closed above SL before valid Decider retest")
                    break

        if not intents and not skips:
            skips.append("POB breakout occurred without Decider retracement before cutoff")
        return intents, skips
