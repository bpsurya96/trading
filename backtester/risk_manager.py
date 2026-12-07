"""Conservative capital allocation and intraday risk controls (₹50,000–₹1,00,000)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, time
from typing import Optional

from backtester.models import CapitalProfile


@dataclass(frozen=True)
class SizingDecision:
    """Result of pre-trade affordability and risk-budget evaluation."""

    approved: bool
    lots: int
    qty: int
    planned_risk_inr: float
    capital_required_inr: float
    hard_catastrophe_sl: Optional[float]
    reason: str = "OK"


class RiskManager:
    """Enforces per-trade risk, daily stop caps, 15:15 cutoff, and no averaging down."""

    def __init__(
        self,
        profile: CapitalProfile,
        allow_one_lot_risk_override_pct: Optional[float] = None,
    ):
        self.profile = profile
        self.allow_one_lot_risk_override_pct = allow_one_lot_risk_override_pct
        self.equity = profile.initial_capital
        self.peak_equity = profile.initial_capital
        self.current_date: Optional[date] = None
        self.day_start_equity = profile.initial_capital
        self.daily_pnl = 0.0
        self.daily_trades = 0
        self.daily_reversals = 0
        self.consecutive_losing_days = 0

    def start_new_day(self, trade_date: date) -> None:
        if self.current_date is not None and self.daily_trades > 0:
            if self.daily_pnl < 0:
                self.consecutive_losing_days += 1
            elif self.daily_pnl > 0:
                self.consecutive_losing_days = 0
        self.current_date = trade_date
        self.day_start_equity = self.equity
        self.daily_pnl = 0.0
        self.daily_trades = 0
        self.daily_reversals = 0

    def finalize_backtest_day(self) -> None:
        if self.current_date is not None and self.daily_trades > 0:
            if self.daily_pnl < 0:
                self.consecutive_losing_days += 1
            elif self.daily_pnl > 0:
                self.consecutive_losing_days = 0
        self.current_date = None

    def record_trade_pnl(self, net_pnl_inr: float, is_reversal: bool = False) -> None:
        self.equity += net_pnl_inr
        self.peak_equity = max(self.peak_equity, self.equity)
        self.daily_pnl += net_pnl_inr
        self.daily_trades += 1
        if is_reversal:
            self.daily_reversals += 1

    def check_entry_allowed(
        self,
        now_time: time,
        open_positions_count: int,
        is_reversal: bool = False,
    ) -> tuple[bool, str]:
        p = self.profile
        if now_time > p.entry_cutoff_time:
            return False, f"After entry cutoff {p.entry_cutoff_time}"
        if open_positions_count > 0 and p.enforce_no_averaging:
            return False, "No averaging / max_open_positions reached"
        if open_positions_count >= p.max_open_positions:
            return False, "Max concurrent positions reached"
        if self.daily_trades >= p.max_trades_per_day:
            return False, "Max trades per day reached"
        if is_reversal and self.daily_reversals >= p.max_reversals_per_day:
            return False, "Max reversals per day reached"
        daily_loss_limit = self.day_start_equity * p.max_daily_loss_pct
        if self.daily_pnl <= -daily_loss_limit:
            return False, f"Max daily loss limit hit ({self.daily_pnl:.2f} <= -{daily_loss_limit:.2f})"
        drawdown_pct = (self.peak_equity - self.equity) / self.peak_equity if self.peak_equity > 0 else 0.0
        if drawdown_pct >= p.drawdown_pause_pct:
            return False, f"Max equity drawdown pause triggered ({drawdown_pct:.1%})"
        if self.consecutive_losing_days >= p.consecutive_loss_limit:
            return False, f"Consecutive losing-days limit reached ({self.consecutive_losing_days})"
        return True, "OK"

    def evaluate_sizing(
        self,
        entry_price: float,
        planned_sl_pts: float,
        lot_size: int,
        prefer_two_lots: bool = False,
    ) -> SizingDecision:
        if entry_price <= 0 or planned_sl_pts <= 0 or lot_size <= 0:
            return SizingDecision(False, 0, 0, 0.0, 0.0, None, "Invalid pricing or lot size")

        p = self.profile
        max_risk_inr = self.equity * p.max_risk_pct
        max_deploy_inr = self.equity * p.max_capital_deploy_pct
        one_lot_risk = planned_sl_pts * lot_size
        one_lot_cost = entry_price * lot_size

        candidate_lots = [2, 1] if (prefer_two_lots and p.allow_partial_two_lots) else [1]
        for lots in candidate_lots:
            total_risk = lots * one_lot_risk
            total_cost = lots * one_lot_cost
            if total_risk <= max_risk_inr and total_cost <= max_deploy_inr and total_cost <= self.equity:
                catastrophe_sl = max(0.05, round(entry_price - planned_sl_pts * p.hard_catastrophe_mult, 2))
                return SizingDecision(True, lots, lots * lot_size, total_risk, total_cost, catastrophe_sl, "OK")

        # Optional explicit research override when user tests strict 1-lot affordability on ₹50k
        if self.allow_one_lot_risk_override_pct is not None:
            override_cap = self.equity * self.allow_one_lot_risk_override_pct
            if one_lot_risk <= override_cap and one_lot_cost <= self.equity:
                catastrophe_sl = max(0.05, round(entry_price - planned_sl_pts * p.hard_catastrophe_mult, 2))
                return SizingDecision(
                    True, 1, lot_size, one_lot_risk, one_lot_cost, catastrophe_sl, "1-lot override ceiling"
                )

        if one_lot_cost > self.equity:
            return SizingDecision(
                False, 0, 0, one_lot_risk, one_lot_cost, None,
                f"1-lot cost ₹{one_lot_cost:.0f} exceeds equity ₹{self.equity:.0f}",
            )
        if one_lot_cost > max_deploy_inr:
            return SizingDecision(
                False, 0, 0, one_lot_risk, one_lot_cost, None,
                f"1-lot cost ₹{one_lot_cost:.0f} exceeds max deploy cap ₹{max_deploy_inr:.0f}",
            )
        return SizingDecision(
            False, 0, 0, one_lot_risk, one_lot_cost, None,
            f"1-lot SL risk ₹{one_lot_risk:.0f} exceeds max risk cap ₹{max_risk_inr:.0f}",
        )
