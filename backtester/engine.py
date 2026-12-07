"""Deterministic intraday options simulation engine (no live trading or broker hooks)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from typing import Iterable, Optional

from backtester.data_loader import MarketDataStore
from backtester.models import (
    BacktestReport,
    CapitalProfile,
    CostModel,
    EntryIntent,
    OptionBar,
    PROFILE_50K,
    PROFILE_100K,
    SkippedSignal,
    TradeRecord,
)
from backtester.risk_manager import RiskManager
from backtester.strategies.base import IntradayStrategy


@dataclass
class _ActivePosition:
    intent: EntryIntent
    expiry: date
    lots: int
    qty: int
    lot_size: int
    entry_time: datetime
    entry_price: float
    spot_entry: float
    planned_risk_inr: float
    hard_catastrophe_sl: Optional[float]
    partial_booked: bool = False
    partial_gross_inr: float = 0.0
    partial_costs_inr: float = 0.0
    partial_net_inr: float = 0.0
    partial_qty: int = 0
    trailed_sl_opt: Optional[float] = None


def _estimate_planned_option_sl_pts(intent: EntryIntent, opt_entry_price: float) -> float:
    """Estimate planned option SL distance purely for pre-trade lot-size risk budgeting."""
    if intent.option_sl_level is not None:
        return max(1.0, opt_entry_price - intent.option_sl_level)
    if intent.spot_sl_level is not None:
        spot_dist = abs(intent.spot_entry_ref - intent.spot_sl_level)
        delta_proxy = 0.60 if intent.strike < intent.spot_entry_ref else 0.50
        return max(3.0, round(spot_dist * delta_proxy, 2))
    return max(5.0, round(opt_entry_price * 0.25, 2))


def _compute_net_pnl(
    entry_price: float,
    exit_price: float,
    qty: int,
    cost_model: CostModel,
) -> tuple[float, float, float]:
    gross = (exit_price - entry_price) * qty
    costs = cost_model.round_trip_costs(entry_price, exit_price, qty)
    return gross, costs, gross - costs


class BacktestEngine:
    """Simulates intraday Nifty CE/PE option buying using real Spot and Option OHLC bars."""

    def __init__(self, cost_model: Optional[CostModel] = None):
        self.cost_model = cost_model or CostModel()

    def _simulate_trade(
        self,
        intent: EntryIntent,
        store: MarketDataStore,
        risk_mgr: RiskManager,
        trade_date: date,
        lot_size: int,
    ) -> tuple[Optional[TradeRecord], Optional[SkippedSignal]]:
        profile = risk_mgr.profile
        expiry = intent.expiry or store.resolve_expiry(trade_date)
        if expiry is None:
            return None, SkippedSignal(trade_date, intent.signal_time, intent.strategy_id, "No expiry available")

        opt_bars = store.get_option_bars(
            trade_date, intent.strike, intent.option_type, intent.sl_timeframe, expiry=expiry  # type: ignore[arg-type]
        )
        spot_bars = store.get_spot_bars(trade_date, intent.sl_timeframe)  # type: ignore[arg-type]
        if not opt_bars or not spot_bars:
            return None, SkippedSignal(
                trade_date,
                intent.signal_time,
                intent.strategy_id,
                f"Missing {intent.sl_timeframe} option/spot OHLC for {intent.strike}{intent.option_type}",
            )

        opt_by_ts = {b.timestamp: b for b in opt_bars}
        spot_by_ts = {b.timestamp: b for b in spot_bars}
        entry_opt_bar = opt_by_ts.get(intent.signal_time)
        entry_spot_bar = spot_by_ts.get(intent.signal_time)
        if entry_opt_bar is None or entry_spot_bar is None:
            return None, SkippedSignal(
                trade_date, intent.signal_time, intent.strategy_id, "Signal timestamp missing in option OHLC"
            )

        allowed, gate_reason = risk_mgr.check_entry_allowed(
            intent.signal_time.time(), open_positions_count=0, is_reversal=False
        )
        if not allowed:
            return None, SkippedSignal(trade_date, intent.signal_time, intent.strategy_id, gate_reason)

        raw_entry = intent.option_entry_price_override or entry_opt_bar.close
        fill_entry = round(raw_entry + self.cost_model.slippage_pts_per_side, 2)
        sl_pts = _estimate_planned_option_sl_pts(intent, fill_entry)
        sizing = risk_mgr.evaluate_sizing(
            entry_price=fill_entry,
            planned_sl_pts=sl_pts,
            lot_size=lot_size,
            prefer_two_lots=profile.allow_partial_two_lots and intent.allow_partial_exit,
        )
        if not sizing.approved:
            return None, SkippedSignal(trade_date, intent.signal_time, intent.strategy_id, sizing.reason)

        pos = _ActivePosition(
            intent=intent,
            expiry=expiry,
            lots=sizing.lots,
            qty=sizing.qty,
            lot_size=lot_size,
            entry_time=intent.signal_time,
            entry_price=fill_entry,
            spot_entry=entry_spot_bar.close,
            planned_risk_inr=sizing.planned_risk_inr,
            hard_catastrophe_sl=sizing.hard_catastrophe_sl,
        )

        # Walk forward chronologically after entry bar
        timeline = sorted(ts for ts in opt_by_ts.keys() if ts > intent.signal_time and ts in spot_by_ts)
        if not timeline:
            return None, SkippedSignal(trade_date, intent.signal_time, intent.strategy_id, "No post-entry bars before close")

        exit_time = timeline[-1]
        exit_price = opt_by_ts[exit_time].close
        exit_spot = spot_by_ts[exit_time].close
        exit_reason = "SESSION_END_FLAT"

        for ts in timeline:
            ob = opt_by_ts[ts]
            sb = spot_by_ts[ts]

            # 1. Mandatory 15:15 EOD square-off
            if ts.time() >= profile.square_off_time:
                exit_time = ts
                exit_price = ob.open if ts.time() > profile.square_off_time else ob.close
                exit_spot = sb.open if ts.time() > profile.square_off_time else sb.close
                exit_reason = "EOD_1515_EXIT"
                break

            # 2. Hard catastrophe intrabar option SL cap
            if pos.hard_catastrophe_sl is not None and ob.low <= pos.hard_catastrophe_sl:
                exit_time = ts
                exit_price = pos.hard_catastrophe_sl
                exit_spot = sb.close
                exit_reason = "HARD_CATASTROPHE_SL"
                break

            # 3. Trailed breakeven SL after partial profit (if 2 lots)
            if pos.trailed_sl_opt is not None and ob.close <= pos.trailed_sl_opt:
                exit_time = ts
                exit_price = ob.close
                exit_spot = sb.close
                exit_reason = "TRAILED_COST_SL"
                break

            # 4. Partial target / Full target checks
            if intent.option_targets:
                t1 = intent.option_targets[0]
                t_final = intent.option_targets[-1]
                if pos.lots == 2 and not pos.partial_booked and ob.high >= t1:
                    p_exit = max(0.05, t1 - self.cost_model.slippage_pts_per_side)
                    p_gross, p_costs, p_net = _compute_net_pnl(pos.entry_price, p_exit, pos.lot_size, self.cost_model)
                    pos.partial_booked = True
                    pos.partial_gross_inr = p_gross
                    pos.partial_costs_inr = p_costs
                    pos.partial_net_inr = p_net
                    pos.partial_qty = pos.lot_size
                    pos.trailed_sl_opt = pos.entry_price
                if ob.high >= t_final:
                    exit_time = ts
                    exit_price = t_final
                    exit_spot = sb.close
                    exit_reason = "OPTION_FINAL_TARGET"
                    break
            elif intent.spot_targets:
                is_bull = intent.option_type == "CE"
                t1 = intent.spot_targets[0]
                t_final = intent.spot_targets[-1]
                t1_hit = (sb.high >= t1) if is_bull else (sb.low <= t1)
                t_final_hit = (sb.high >= t_final) if is_bull else (sb.low <= t_final)
                if pos.lots == 2 and not pos.partial_booked and t1_hit:
                    p_exit = max(0.05, ob.close - self.cost_model.slippage_pts_per_side)
                    p_gross, p_costs, p_net = _compute_net_pnl(pos.entry_price, p_exit, pos.lot_size, self.cost_model)
                    pos.partial_booked = True
                    pos.partial_gross_inr = p_gross
                    pos.partial_costs_inr = p_costs
                    pos.partial_net_inr = p_net
                    pos.partial_qty = pos.lot_size
                    pos.trailed_sl_opt = pos.entry_price
                if t_final_hit:
                    exit_time = ts
                    exit_price = ob.close
                    exit_spot = sb.close
                    exit_reason = "SPOT_FINAL_TARGET"
                    break

            # 5. Strategy Candle-Close SL
            if intent.sl_eval_mode == "option_close" and intent.option_sl_level is not None:
                if ob.close <= intent.option_sl_level:
                    exit_time = ts
                    exit_price = ob.close
                    exit_spot = sb.close
                    exit_reason = "OPTION_CLOSE_SL"
                    break
            elif intent.sl_eval_mode == "spot_close" and intent.spot_sl_level is not None:
                sl_hit = (sb.close <= intent.spot_sl_level) if intent.option_type == "CE" else (sb.close >= intent.spot_sl_level)
                if sl_hit:
                    exit_time = ts
                    exit_price = ob.close
                    exit_spot = sb.close
                    exit_reason = "SPOT_CLOSE_SL"
                    break

        fill_exit = max(0.05, round(exit_price - self.cost_model.slippage_pts_per_side, 2))
        rem_qty = pos.qty - pos.partial_qty
        gross_rem, costs_rem, net_rem = _compute_net_pnl(pos.entry_price, fill_exit, rem_qty, self.cost_model)

        if pos.partial_booked:
            total_gross = round(pos.partial_gross_inr + gross_rem, 2)
            total_costs = round(pos.partial_costs_inr + costs_rem, 2)
            total_net = round(pos.partial_net_inr + net_rem, 2)
        else:
            total_gross = round(gross_rem, 2)
            total_costs = round(costs_rem, 2)
            total_net = round(net_rem, 2)

        risk_mgr.record_trade_pnl(total_net)
        record = TradeRecord(
            strategy_id=intent.strategy_id,
            trade_date=trade_date,
            option_symbol=entry_opt_bar.symbol,
            option_type=intent.option_type,
            strike=intent.strike,
            expiry=expiry,
            lots=pos.lots,
            qty=pos.qty,
            entry_time=pos.entry_time,
            entry_price=pos.entry_price,
            exit_time=exit_time,
            exit_price=fill_exit,
            planned_sl_risk_inr=round(pos.planned_risk_inr, 2),
            gross_pnl_inr=total_gross,
            costs_inr=total_costs,
            net_pnl_inr=total_net,
            exit_reason=exit_reason,
            spot_entry=pos.spot_entry,
            spot_exit=exit_spot,
            metadata=dict(intent.metadata),
        )
        return record, None

    def run_backtest(
        self,
        strategy: IntradayStrategy,
        store: MarketDataStore,
        capital_profile: CapitalProfile,
        allow_one_lot_risk_override_pct: Optional[float] = None,
    ) -> BacktestReport:
        """Execute deterministic bar-by-bar simulation over all dates in store."""
        dates = store.get_trading_dates()
        risk_mgr = RiskManager(capital_profile, allow_one_lot_risk_override_pct=allow_one_lot_risk_override_pct)
        trades: list[TradeRecord] = []
        skips: list[SkippedSignal] = []

        equity_curve = [capital_profile.initial_capital]
        active_days: set[date] = set()

        for d in dates:
            risk_mgr.start_new_day(d)
            ctx = store.get_daily_context(d)
            if ctx.lot_size is None:
                skips.append(SkippedSignal(d, None, strategy.strategy_id, "Missing contract lot size"))
                continue

            intents, strat_skips = strategy.generate_day_intents(d, store)
            for msg in strat_skips:
                skips.append(SkippedSignal(d, None, strategy.strategy_id, msg))

            for intent in intents:
                record, skip = self._simulate_trade(intent, store, risk_mgr, d, ctx.lot_size)
                if skip is not None:
                    skips.append(skip)
                if record is not None:
                    trades.append(record)
                    active_days.add(d)
                    equity_curve.append(risk_mgr.equity)

        risk_mgr.finalize_backtest_day()

        wins = sum(1 for t in trades if t.net_pnl_inr > 0)
        losses = sum(1 for t in trades if t.net_pnl_inr <= 0)
        gross_wins = sum(t.net_pnl_inr for t in trades if t.net_pnl_inr > 0)
        gross_losses = abs(sum(t.net_pnl_inr for t in trades if t.net_pnl_inr < 0))
        profit_factor = round(gross_wins / gross_losses, 3) if gross_losses > 0 else None

        peak = equity_curve[0]
        max_dd_inr = 0.0
        max_dd_pct = 0.0
        for eq in equity_curve:
            peak = max(peak, eq)
            dd = peak - eq
            if dd > max_dd_inr:
                max_dd_inr = dd
                max_dd_pct = (dd / peak) if peak > 0 else 0.0

        total_gross = round(sum(t.gross_pnl_inr for t in trades), 2)
        total_costs = round(sum(t.costs_inr for t in trades), 2)
        total_net = round(sum(t.net_pnl_inr for t in trades), 2)

        return BacktestReport(
            strategy_id=strategy.strategy_id,
            config_name=strategy.config_name,
            capital_profile=capital_profile,
            start_date=dates[0] if dates else None,
            end_date=dates[-1] if dates else None,
            total_days=len(dates),
            active_days=len(active_days),
            total_trades=len(trades),
            wins=wins,
            losses=losses,
            win_rate=round(wins / len(trades), 4) if trades else 0.0,
            profit_factor=profit_factor,
            gross_pnl_inr=total_gross,
            total_costs_inr=total_costs,
            net_pnl_inr=total_net,
            ending_capital_inr=round(risk_mgr.equity, 2),
            max_drawdown_inr=round(max_dd_inr, 2),
            max_drawdown_pct=round(max_dd_pct, 4),
            skipped_signals=skips,
            trades=trades,
        )

    def compare_capital_profiles(
        self,
        strategy: IntradayStrategy,
        store: MarketDataStore,
        profiles: Iterable[CapitalProfile] = (PROFILE_50K, PROFILE_100K),
        allow_one_lot_risk_override_pct: Optional[float] = None,
    ) -> dict[str, BacktestReport]:
        """Run identical strategy logic across ₹50,000 and ₹1,00,000 capital profiles side-by-side."""
        return {
            p.name: self.run_backtest(
                strategy,
                store,
                p,
                allow_one_lot_risk_override_pct=allow_one_lot_risk_override_pct,
            )
            for p in profiles
        }
