"""CLI runner for Phase 3 Nifty Intraday Options Research Backtester (local CSV datasets)."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict

from backtester.data_loader import CSVMarketDataStore
from backtester.engine import BacktestEngine
from backtester.models import PROFILE_50K, PROFILE_100K
from backtester.strategies import (
    ComboConfig,
    ComboTimingStrategy,
    GapDayConfig,
    GapDayStrategy,
    OptionSquaresConfig,
    OptionSquaresStrategy,
    POBIntradayConfig,
    POBIntradayStrategy,
)
from backtester.strategies.base import FilterSettings


def build_strategy(name: str, use_s31: bool, use_s36: bool, allow_0915_mod: bool):
    filters = FilterSettings(use_s31_contraction=use_s31, use_s36_expected_move_cap=use_s36)
    mapping = {
        "config1": lambda: POBIntradayStrategy(POBIntradayConfig(filters=filters)),
        "config1b": lambda: POBIntradayStrategy(
            POBIntradayConfig(execution_mode="1B_spot_plus_opt_open", filters=filters)
        ),
        "config2": lambda: OptionSquaresStrategy(OptionSquaresConfig(filters=filters)),
        "config3": lambda: GapDayStrategy(GapDayConfig()),
        "config4": lambda: ComboTimingStrategy(
            ComboConfig(require_0907_preopen=not allow_0915_mod, allow_0915_open_deviation=allow_0915_mod)
        ),
    }
    if name not in mapping:
        raise ValueError(f"Unknown strategy key {name!r}; expected one of {list(mapping)}")
    return mapping[name]()


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Phase 3 Nifty Intraday Options backtest on local CSV data.")
    parser.add_argument("--data-dir", required=True, help="Directory with spot_1m.csv, spot_1d.csv, options_1m.csv, lot_sizes.csv, etc.")
    parser.add_argument("--strategy", default="config1", choices=["config1", "config1b", "config2", "config3", "config4"])
    parser.add_argument("--use-s31", action="store_true", help="Enable S-31 VIX contraction filter")
    parser.add_argument("--use-s36", action="store_true", help="Enable S-36 weekly Expected Move cap")
    parser.add_argument("--allow-0915-mod", action="store_true", help="Explicitly allow S-47a-MOD using 09:15 Open when 09:07 missing")
    parser.add_argument("--one-lot-override-pct", type=float, default=None, help="Optional max risk pct ceiling for 1-lot testing on 50k")
    args = parser.parse_args()

    store = CSVMarketDataStore(args.data_dir)
    strategy = build_strategy(args.strategy, args.use_s31, args.use_s36, args.allow_0915_mod)
    engine = BacktestEngine()
    reports = engine.compare_capital_profiles(
        strategy,
        store,
        profiles=(PROFILE_50K, PROFILE_100K),
        allow_one_lot_risk_override_pct=args.one_lot_override_pct,
    )
    summary = {}
    for pname, rep in reports.items():
        summary[pname] = {
            "strategy_id": rep.strategy_id,
            "config_name": rep.config_name,
            "total_days": rep.total_days,
            "active_days": rep.active_days,
            "total_trades": rep.total_trades,
            "wins": rep.wins,
            "losses": rep.losses,
            "win_rate": rep.win_rate,
            "profit_factor": rep.profit_factor,
            "net_pnl_inr": rep.net_pnl_inr,
            "ending_capital_inr": rep.ending_capital_inr,
            "max_drawdown_inr": rep.max_drawdown_inr,
            "max_drawdown_pct": rep.max_drawdown_pct,
            "skipped_count": len(rep.skipped_signals),
        }
    print(json.dumps(summary, indent=2, default=str))


if __name__ == "__main__":
    main()
