"""Validated mathematical formulas from original Pine Scripts and Excel sheets."""

from __future__ import annotations

import math
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Literal, Sequence

from backtester.models import Bar, OptionType


# Exact Pine Script target multipliers from lecture_videos/pob_trading_view_Scriipts
# Preserved verbatim: T2 (1.460R) > T3 (1.416R) and T4 (2.360R) > T5 (2.190R).
POB_SCRIPT_COEFFS: tuple[float, ...] = (
    0.876,
    1.460,
    1.416,
    2.360,
    2.190,
    2.774,
    3.540,
    4.484,
)
POB_SORTED_COEFFS: tuple[float, ...] = tuple(sorted(POB_SCRIPT_COEFFS))


@dataclass(frozen=True)
class POBLevels:
    """Bullish and bearish Purity of Breakout levels derived from an anchor [low, high]."""

    anchor_high: float
    anchor_low: float
    rng: float
    bull_onm: float
    bull_decider: float
    bull_sl: float
    bull_targets: tuple[float, ...]
    bear_onm: float
    bear_decider: float
    bear_sl: float
    bear_targets: tuple[float, ...]


def compute_pob_levels(
    high: float,
    low: float,
    target_order: Literal["sorted", "script"] = "sorted",
) -> POBLevels:
    """Calculate POB ONM, Decider, SL, and T1..T8 from anchor high and low."""
    if high <= low:
        raise ValueError(f"Anchor high ({high}) must exceed low ({low})")
    rng = high - low
    coeffs = POB_SORTED_COEFFS if target_order == "sorted" else POB_SCRIPT_COEFFS
    return POBLevels(
        anchor_high=high,
        anchor_low=low,
        rng=rng,
        bull_onm=high + 0.146 * rng,
        bull_decider=high + 0.236 * rng,
        bull_sl=high - 0.236 * rng,
        bull_targets=tuple(high + c * rng for c in coeffs),
        bear_onm=low - 0.146 * rng,
        bear_decider=low - 0.236 * rng,
        bear_sl=low + 0.236 * rng,
        bear_targets=tuple(low - c * rng for c in coeffs),
    )


def compute_vix_daily_range(prev_yr_close: float, vix_value: float, diy: int = 365) -> float:
    """S-31 Yearly VIX Daily Range threshold from VOLATALITY CALCULATOR (VOLATATLITY CAL)."""
    if prev_yr_close <= 0 or vix_value <= 0 or diy <= 0:
        raise ValueError("Close, VIX, and days-in-year must be positive")
    daily_pct = vix_value / math.sqrt(diy)
    return prev_yr_close * (daily_pct / 100.0)


def count_contraction_streak(daily_bars: Sequence[Bar], daily_range_threshold: float) -> int:
    """Count trailing consecutive completed daily bars whose H-L range < daily_range_threshold."""
    streak = 0
    for bar in reversed(daily_bars):
        if bar.bar_range < daily_range_threshold:
            streak += 1
        else:
            break
    return streak


@dataclass(frozen=True)
class ExpectedMoveLevels:
    """Expected Move bounds and extensions from lecture_videos/range_calc_scripts."""

    base_close: float
    vix_value: float
    dte: int
    diy: int
    expected_move: float
    high_range: float
    low_range: float
    step_size: int
    bull_targets: tuple[int, int, int]
    bear_targets: tuple[int, int, int]


def _pinescript_round(val: float) -> int:
    """Round positive prices symmetrically using standard half-up to match Pine math.round."""
    return int(Decimal(str(val)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def compute_expected_move(
    base_close: float,
    vix_value: float,
    dte: int = 5,
    diy: int = 360,
) -> ExpectedMoveLevels:
    """S-36 Expected Move calculation matching range_calc_scripts."""
    if base_close <= 0 or vix_value <= 0 or dte <= 0 or diy <= 0:
        raise ValueError("Expected move inputs must be positive")
    em = base_close * (vix_value / 100.0) * math.sqrt(dte / diy)
    high_range = base_close + em
    low_range = base_close - em
    step_size = _pinescript_round(em)
    bull_base = _pinescript_round(high_range)
    bear_base = _pinescript_round(low_range)
    return ExpectedMoveLevels(
        base_close=base_close,
        vix_value=vix_value,
        dte=dte,
        diy=diy,
        expected_move=em,
        high_range=high_range,
        low_range=low_range,
        step_size=step_size,
        bull_targets=(bull_base + step_size, bull_base + 2 * step_size, bull_base + 3 * step_size),
        bear_targets=(bear_base - step_size, bear_base - 2 * step_size, bear_base - 3 * step_size),
    )


def round_strike_half_up(spot_price: float, step: int = 50) -> int:
    """Round Spot to nearest option strike step using deterministic half-up rounding."""
    if step <= 0:
        raise ValueError("Strike step must be positive")
    q = (Decimal(str(spot_price)) / Decimal(step)).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    return int(q) * step


def resolve_strike(
    spot_price: float,
    option_type: OptionType,
    moneyness: Literal["ATM", "ITM_1"] = "ATM",
    step: int = 50,
) -> int:
    """Resolve ATM or 1-strike ITM Nifty strike from current Spot price."""
    atm = round_strike_half_up(spot_price, step=step)
    if moneyness == "ATM":
        return atm
    return atm - step if option_type == "CE" else atm + step


@dataclass(frozen=True)
class SquareTradePlan:
    """S-37 Square-of-N option entry, midpoint SL, and 3-step targets."""

    entry_k: int
    entry_square: int
    sl_k: int
    sl_square: int
    closing_sl: float
    targets: tuple[int, int, int]


def compute_square_plan_long(entry_k: int, target_count: int = 3) -> SquareTradePlan:
    """Compute S-37 long option SL = (S_k + S_{max(0, k-3)}) / 2 and next consecutive squares."""
    if entry_k < 1:
        raise ValueError("entry_k must be >= 1")
    entry_sq = entry_k * entry_k
    sl_k = max(0, entry_k - 3)
    sl_sq = sl_k * sl_k
    closing_sl = (entry_sq + sl_sq) / 2.0
    targets = tuple((entry_k + i) ** 2 for i in range(1, target_count + 1))
    return SquareTradePlan(
        entry_k=entry_k,
        entry_square=entry_sq,
        sl_k=sl_k,
        sl_square=sl_sq,
        closing_sl=closing_sl,
        targets=targets,  # type: ignore[arg-type]
    )


def find_qualifying_square_k(
    price: float,
    mode: Literal["at_or_above", "nearest"] = "at_or_above",
    min_k: int = 5,
    max_k: int = 16,
) -> int | None:
    """Find integer k whose square S_k in [min_k^2, max_k^2] qualifies an option entry."""
    if price <= 0:
        return None
    if mode == "at_or_above":
        k = math.ceil(math.sqrt(price))
    else:
        k = round(math.sqrt(price))
    if k < min_k or k > max_k:
        return None
    return k


@dataclass(frozen=True)
class ComboTimingCalculation:
    """S-47a Opening-Price Digit-Sum classification and 5m bar index selection."""

    open_price_str: str
    n_int: int
    n_dec: int
    combo_type: Literal["TYPE1_NO_DEC", "TYPE2_DOUBLE", "NON_COMBO"]
    base_value: int
    multiplier: int
    bar_k: int
    cyclic_2k: int


def compute_combo_timing(
    open_price: Decimal | str | float,
    prefer_25_direct: bool = True,
) -> ComboTimingCalculation:
    """Compute S-47a digit sums and mid-day [30..40] 5-minute bar index from 09:07 open."""
    if isinstance(open_price, float):
        text = f"{open_price:.2f}"
    else:
        text = str(open_price).strip()
    if "." in text:
        int_part, dec_part = text.split(".", 1)
    else:
        int_part, dec_part = text, ""
    if not int_part.isdigit() or (dec_part and not dec_part.isdigit()):
        raise ValueError(f"Invalid numeric opening price: {open_price!r}")

    n_int = sum(int(ch) for ch in int_part)
    n_dec = n_int + sum(int(ch) for ch in dec_part)

    if n_dec == n_int:
        combo_type: Literal["TYPE1_NO_DEC", "TYPE2_DOUBLE", "NON_COMBO"] = "TYPE1_NO_DEC"
        base = n_int
    elif n_dec == 2 * n_int and n_int > 0:
        combo_type = "TYPE2_DOUBLE"
        base = n_dec
    else:
        combo_type = "NON_COMBO"
        base = n_dec

    if base <= 0:
        raise ValueError("Digit sum base must be positive")
    if base < 10:
        mult = 5 if base == 6 else 4
    elif base < 15:
        mult = 3
    elif base <= 20:
        mult = 2
    elif base <= 25:
        mult = 1 if prefer_25_direct else 2
    else:
        mult = 1

    bar_k = base * mult
    return ComboTimingCalculation(
        open_price_str=text,
        n_int=n_int,
        n_dec=n_dec,
        combo_type=combo_type,
        base_value=base,
        multiplier=mult,
        bar_k=bar_k,
        cyclic_2k=2 * bar_k,
    )
