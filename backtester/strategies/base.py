"""Shared strategy protocol and optional S-31 / S-36 regime filter gates."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Protocol

from backtester.data_loader import MarketDataStore
from backtester.math_engines import (
    compute_expected_move,
    compute_vix_daily_range,
    count_contraction_streak,
)
from backtester.models import DailyContext, EntryIntent


@dataclass(frozen=True)
class FilterSettings:
    """Optional S-31 (VIX Contraction) and S-36 (Expected Move) ablation toggles."""

    use_s31_contraction: bool = False
    s31_min_contraction_days: int = 2
    s31_diy: int = 365
    use_s36_expected_move_cap: bool = False
    s36_dte: int = 5
    s36_diy: int = 360


def evaluate_pre_trade_filters(ctx: DailyContext, spot_open: float, filters: FilterSettings) -> tuple[bool, str]:
    """Evaluate S-31 contraction and S-36 weekly expected-move exhaustion gates."""
    if filters.use_s31_contraction:
        if ctx.prev_yr_close is None or ctx.vix_close is None:
            return False, "S-31 skipped: missing prev_yr_close or vix_close"
        dr = compute_vix_daily_range(ctx.prev_yr_close, ctx.vix_close, diy=filters.s31_diy)
        streak = count_contraction_streak(ctx.spot_1d_history, dr)
        if streak < filters.s31_min_contraction_days:
            return False, f"S-31 blocked: contraction streak {streak} < {filters.s31_min_contraction_days} (DR={dr:.1f})"

    if filters.use_s36_expected_move_cap:
        base_c = ctx.weekly_base_close or (ctx.prev_spot_bar.close if ctx.prev_spot_bar else None)
        vix = ctx.weekly_vix or ctx.vix_close
        if base_c is None or vix is None:
            return False, "S-36 skipped: missing weekly base close or VIX"
        em = compute_expected_move(base_c, vix, dte=filters.s36_dte, diy=filters.s36_diy)
        if spot_open > em.high_range or spot_open < em.low_range:
            return False, f"S-36 blocked: Spot open {spot_open:.1f} outside weekly EM [{em.low_range:.1f}, {em.high_range:.1f}]"

    return True, "OK"


class IntradayStrategy(Protocol):
    """Unified interface for generating intraday entry intents for a single trading day."""

    strategy_id: str
    config_name: str

    def generate_day_intents(self, d: date, store: MarketDataStore) -> tuple[list[EntryIntent], list[str]]:
        """Return candidate entry intents and skip-reason notes for date d."""
        ...
