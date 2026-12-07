"""Core domain models and capital/cost configurations for Phase 3 backtesting."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, time
from decimal import Decimal
from typing import Literal, Optional


OptionType = Literal["CE", "PE"]
Direction = Literal["LONG", "SHORT"]


@dataclass(frozen=True)
class Bar:
    """Single OHLCV bar aligned to IST bar-open timestamp."""

    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float = 0.0

    @property
    def bar_range(self) -> float:
        return self.high - self.low


@dataclass(frozen=True)
class OptionBar:
    """Single Nifty Option contract OHLCV bar."""

    timestamp: datetime
    symbol: str
    expiry: date
    strike: int
    option_type: OptionType
    open: float
    high: float
    low: float
    close: float
    volume: float = 0.0
    oi: float = 0.0


@dataclass(frozen=True)
class DailyContext:
    """Pre-market and daily reference inputs available for a trading session."""

    trade_date: date
    prev_spot_bar: Optional[Bar]
    spot_1d_history: list[Bar]
    vix_close: Optional[float]
    prev_yr_close: Optional[float]
    preopen_0907: Optional[Decimal]
    lot_size: Optional[int]
    weekly_base_close: Optional[float] = None
    weekly_vix: Optional[float] = None
    weekly_dte: int = 5


@dataclass(frozen=True)
class CapitalProfile:
    """Capital and risk envelope constraints evaluated in Phase 3."""

    name: str
    initial_capital: float
    target_risk_pct: float = 0.015
    max_risk_pct: float = 0.020
    max_daily_loss_pct: float = 0.040
    max_open_positions: int = 1
    max_trades_per_day: int = 2
    max_reversals_per_day: int = 1
    consecutive_loss_limit: int = 4
    drawdown_pause_pct: float = 0.10
    hard_catastrophe_mult: float = 1.65
    max_capital_deploy_pct: float = 0.45
    allow_partial_two_lots: bool = True
    enforce_no_averaging: bool = True
    entry_cutoff_time: time = time(15, 5)
    square_off_time: time = time(15, 15)


PROFILE_50K = CapitalProfile(
    name="CAPITAL_50K",
    initial_capital=50_000.0,
    target_risk_pct=0.015,
    max_risk_pct=0.020,
    max_daily_loss_pct=0.040,
    allow_partial_two_lots=False,
)

PROFILE_100K = CapitalProfile(
    name="CAPITAL_100K",
    initial_capital=100_000.0,
    target_risk_pct=0.015,
    max_risk_pct=0.020,
    max_daily_loss_pct=0.040,
    allow_partial_two_lots=True,
)


@dataclass(frozen=True)
class CostModel:
    """Execution friction and statutory cost assumptions for Nifty options buying."""

    slippage_pts_per_side: float = 0.50
    brokerage_per_order: float = 20.0
    stt_sell_pct: float = 0.001
    exchange_txn_pct: float = 0.0003503
    sebi_pct: float = 0.000001
    stamp_buy_pct: float = 0.00003
    gst_pct: float = 0.18

    def round_trip_costs(self, buy_price: float, sell_price: float, qty: int) -> float:
        """Compute total brokerage + statutory taxes (slippage handled separately on fill)."""
        buy_val = buy_price * qty
        sell_val = sell_price * qty
        turnover = buy_val + sell_val
        brokerage = 2.0 * self.brokerage_per_order
        stt = sell_val * self.stt_sell_pct
        exch = turnover * self.exchange_txn_pct
        sebi = turnover * self.sebi_pct
        stamp = buy_val * self.stamp_buy_pct
        gst = (brokerage + exch + sebi) * self.gst_pct
        return round(brokerage + stt + exch + sebi + stamp + gst, 2)


@dataclass(frozen=True)
class EntryIntent:
    """Signal output requesting an intraday option-buying trade."""

    strategy_id: str
    direction: Direction
    option_type: OptionType
    strike: int
    expiry: Optional[date]
    signal_time: datetime
    spot_entry_ref: float
    spot_sl_level: Optional[float]
    spot_targets: tuple[float, ...] = ()
    option_entry_price_override: Optional[float] = None
    option_sl_level: Optional[float] = None
    option_targets: tuple[float, ...] = ()
    sl_eval_mode: Literal["spot_close", "option_close"] = "spot_close"
    sl_timeframe: str = "3m"
    allow_partial_exit: bool = True
    max_hold_exit_time: time = time(15, 15)
    metadata: dict[str, str] = field(default_factory=dict)


@dataclass
class TradeRecord:
    """Completed simulated option trade record."""

    strategy_id: str
    trade_date: date
    option_symbol: str
    option_type: OptionType
    strike: int
    expiry: date
    lots: int
    qty: int
    entry_time: datetime
    entry_price: float
    exit_time: datetime
    exit_price: float
    planned_sl_risk_inr: float
    gross_pnl_inr: float
    costs_inr: float
    net_pnl_inr: float
    exit_reason: str
    spot_entry: float
    spot_exit: float
    metadata: dict[str, str] = field(default_factory=dict)


@dataclass
class SkippedSignal:
    """Audit trail entry for signals blocked by regime filters, risk limits, or missing data."""

    trade_date: date
    signal_time: Optional[datetime]
    strategy_id: str
    reason: str


@dataclass
class BacktestReport:
    """Aggregated Phase 3 simulation report."""

    strategy_id: str
    config_name: str
    capital_profile: CapitalProfile
    start_date: Optional[date]
    end_date: Optional[date]
    total_days: int
    active_days: int
    total_trades: int
    wins: int
    losses: int
    win_rate: float
    profit_factor: Optional[float]
    gross_pnl_inr: float
    total_costs_inr: float
    net_pnl_inr: float
    ending_capital_inr: float
    max_drawdown_inr: float
    max_drawdown_pct: float
    skipped_signals: list[SkippedSignal]
    trades: list[TradeRecord]
