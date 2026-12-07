"""Configuration 3 — S-08 Gap-Up / Gap-Down Strategy (Defined-Risk Option Buying Only)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, time
from typing import Literal, Optional

from backtester.data_loader import MarketDataStore
from backtester.math_engines import compute_pob_levels, resolve_strike
from backtester.models import Bar, EntryIntent
from backtester.strategies.base import IntradayStrategy


@dataclass(frozen=True)
class GapDayConfig:
    """Explicit S-08 parameterizations preserving wick tolerance and SL variants."""

    min_gap_pct: float = 0.005  # 0.5% Nifty gap threshold
    wick_tol_pts: float = 0.0   # Config 3A = 0.0 (Session 4); Config 3B = 2.0 (Session 6)
    max_30m_range_pts: float = 150.0
    use_half_inside_bar_sl: bool = False  # Preserves Session 4 01:11:48 variant
    use_pob_targets: bool = False
    moneyness: Literal["ATM", "ITM_1"] = "ATM"
    strike_step: int = 50
    min_expiry_dte: int = 0
    target_order: Literal["sorted", "script"] = "sorted"


class GapDayStrategy:
    """Config 3: >=0.5% Gap + O=H/O=L filter + Inside Bar / 30m <= 150pt CE/PE buyer."""

    strategy_id = "S-08"

    def __init__(self, config: Optional[GapDayConfig] = None):
        self.config = config or GapDayConfig()
        self.config_name = f"Config3_Gap_tol{self.config.wick_tol_pts}_halfSL{self.config.use_half_inside_bar_sl}"

    def generate_day_intents(self, d: date, store: MarketDataStore) -> tuple[list[EntryIntent], list[str]]:
        cfg = self.config
        ctx = store.get_daily_context(d)
        bars_5m = store.get_spot_bars(d, "5m")
        if ctx.prev_spot_bar is None or len(bars_5m) < 3:
            return [], ["Missing prev daily close or 5m bars for S-08"]

        prev_close = ctx.prev_spot_bar.close
        today_open = bars_5m[0].open
        gap_pct = (today_open - prev_close) / prev_close
        if abs(gap_pct) < cfg.min_gap_pct:
            return [], [f"Gap {gap_pct:.2%} < {cfg.min_gap_pct:.2%} threshold (inactive)"]

        is_gap_up = gap_pct > 0
        bar1, bar2 = bars_5m[0], bars_5m[1]
        is_o_eq_h = abs(bar1.high - bar1.open) <= cfg.wick_tol_pts
        is_o_eq_l = abs(bar1.open - bar1.low) <= cfg.wick_tol_pts

        block_bull_before_30m = is_gap_up and is_o_eq_h
        block_bear_before_30m = (not is_gap_up) and is_o_eq_l

        is_inside_bar = (bar2.high <= bar1.high) and (bar2.low >= bar1.low)
        bars_30m = bars_5m[:6]
        high_30m = max(b.high for b in bars_30m)
        low_30m = min(b.low for b in bars_30m)
        range_30m = high_30m - low_30m

        if is_inside_bar:
            box_hi, box_lo = bar2.high, bar2.low
            scan_start_idx = 2
            mode_label = "INSIDE_BAR"
        else:
            if len(bars_5m) < 6:
                return [], ["Insufficient 5m bars to complete first 30m S-08 range"]
            if range_30m > cfg.max_30m_range_pts:
                return [], [f"30m range {range_30m:.1f} > max {cfg.max_30m_range_pts} pts (skipped)"]
            box_hi, box_lo = high_30m, low_30m
            scan_start_idx = 6
            mode_label = "RANGE_30M"

        if box_hi <= box_lo:
            return [], ["Degenerate zero-range S-08 breakout box"]

        pob = compute_pob_levels(box_hi, box_lo, cfg.target_order) if cfg.use_pob_targets else None
        expiry = store.resolve_expiry(d, min_dte=cfg.min_expiry_dte)

        # Breakout close + retracement entry loop
        broken_side: Optional[Literal["BULL", "BEAR"]] = None
        for idx in range(scan_start_idx, len(bars_5m)):
            bar = bars_5m[idx]
            if bar.timestamp.time() >= time(15, 0):
                break
            after_30m = idx >= 6

            if broken_side is None:
                bull_allowed = (not block_bull_before_30m) or (after_30m and bar.close > high_30m)
                bear_allowed = (not block_bear_before_30m) or (after_30m and bar.close < low_30m)
                if bar.close > box_hi and bull_allowed:
                    broken_side = "BULL"
                elif bar.close < box_lo and bear_allowed:
                    broken_side = "BEAR"
                continue

            if broken_side == "BULL":
                sl = (box_hi + box_lo) / 2.0 if (is_inside_bar and cfg.use_half_inside_bar_sl) else box_lo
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
                            spot_targets=pob.bull_targets[:4] if pob else (),
                            sl_eval_mode="spot_close",
                            sl_timeframe="5m",
                            metadata={"gap_pct": f"{gap_pct:.4f}", "mode": mode_label},
                        )
                    ], []
                if bar.close <= sl:
                    broken_side = None
            else:
                sl = (box_hi + box_lo) / 2.0 if (is_inside_bar and cfg.use_half_inside_bar_sl) else box_hi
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
                            spot_targets=pob.bear_targets[:4] if pob else (),
                            sl_eval_mode="spot_close",
                            sl_timeframe="5m",
                            metadata={"gap_pct": f"{gap_pct:.4f}", "mode": mode_label},
                        )
                    ], []
                if bar.close >= sl:
                    broken_side = None

        return [], ["Gap day qualified but no permitted breakout + retest completed"]
