"""End-to-end integration tests for Configs 1–4 and ₹50k vs ₹1L engine comparison."""

import unittest
from datetime import date, datetime, timedelta
from decimal import Decimal

from backtester.data_loader import InMemoryMarketDataStore
from backtester.engine import BacktestEngine
from backtester.math_engines import compute_pob_levels
from backtester.models import Bar, OptionBar, PROFILE_50K, PROFILE_100K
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


def _ts(d: date, hour: int, minute: int) -> datetime:
    return datetime(d.year, d.month, d.day, hour, minute)


def _build_option_series(d: date, expiry: date, strike: int, otype: str, tf_min: int, bars_spec: list[tuple[int, int, float, float, float, float]]):
    return [
        OptionBar(_ts(d, hh, mm), f"NIFTY{strike}{otype}", expiry, strike, otype, o, h, l, c, volume=10000.0)  # type: ignore[arg-type]
        for (hh, mm, o, h, l, c) in bars_spec
    ]


class TestStrategiesEndToEnd(unittest.TestCase):
    def test_config1_pob_breakout_retest_and_compare_capital(self):
        d = date(2026, 7, 15)
        exp = date(2026, 7, 16)
        # Prev day Daily bar: H=24000, L=23800 -> Bull Decider = 24047.20
        prev_day = Bar(_ts(date(2026, 7, 14), 9, 15), 23850, 24000, 23800, 23980)

        # First 5m Spot: H=24120, L=24070 (R=50) -> Bull Decider = 24131.80, SL = 24108.20, T1 = 24163.80
        bars_5m = [
            Bar(_ts(d, 9, 15), 24080, 24120, 24070, 24115),
            Bar(_ts(d, 9, 20), 24115, 24145, 24112, 24140),  # Closes > Bull Decider 24131.80 & Daily Decider 24047.20
        ]
        # 3m Spot after 09:20 breakout closes (09:25 ends 5m bar -> retest scans >= 09:25):
        bars_3m = [
            Bar(_ts(d, 9, 15), 24080, 24110, 24070, 24105),
            Bar(_ts(d, 9, 27), 24138, 24142, 24128, 24135),  # Touches Bull Decider 24131.80, stays > SL 24108.20
            Bar(_ts(d, 9, 30), 24135, 24170, 24133, 24168),  # Hits T1 (24163.80)
            Bar(_ts(d, 9, 33), 24168, 24250, 24165, 24245),  # Hits T4 (24238.00)
        ]
        strike = 24150
        ce_3m = _build_option_series(
            d, exp, strike, "CE", 3,
            [
                (9, 15, 95, 102, 92, 99),
                (9, 27, 108, 112, 105, 110),
                (9, 30, 110, 132, 109, 130),
                (9, 33, 130, 175, 128, 172),
            ],
        )
        store = InMemoryMarketDataStore(
            spot_1m_by_date={},
            spot_1d=[prev_day],
            lot_sizes_by_date={d: 65},
            spot_tf_overrides={(d, "5m"): bars_5m, (d, "3m"): bars_3m},
            option_tf_overrides={(d, "3m", exp, strike, "CE"): ce_3m},
        )
        strat = POBIntradayStrategy(POBIntradayConfig(anchor_tf="5m", retest_tf="3m", target_order="sorted"))
        reports = BacktestEngine().compare_capital_profiles(
            strat, store, profiles=(PROFILE_50K, PROFILE_100K), allow_one_lot_risk_override_pct=None
        )
        # SL spot_dist = 24131.8 - 24108.2 = 23.6; delta 0.50 => 11.8 option pts * 65 = ₹767 (< ₹1,000 on 50k!)
        self.assertEqual(reports["CAPITAL_50K"].total_trades, 1)
        self.assertEqual(reports["CAPITAL_50K"].trades[0].lots, 1)
        self.assertEqual(reports["CAPITAL_50K"].trades[0].exit_reason, "SPOT_FINAL_TARGET")
        self.assertGreater(reports["CAPITAL_50K"].net_pnl_inr, 0)
        # ₹1L allows 2 lots (2 * ₹767 = ₹1,534 <= ₹2,000 cap) and partial T1 + T4 exit
        self.assertEqual(reports["CAPITAL_100K"].trades[0].lots, 2)
        self.assertGreater(reports["CAPITAL_100K"].net_pnl_inr, reports["CAPITAL_50K"].net_pnl_inr)

    def test_config2_s37_dual_breakout_and_midpoint_sl(self):
        d = date(2026, 7, 16)
        exp = date(2026, 7, 16)
        prev_day = Bar(_ts(date(2026, 7, 15), 9, 15), 24000, 24100, 23950, 24050)
        # First 15m candle sets range, second 15m breaks out above Spot H & Option H
        spot_15m = [
            Bar(_ts(d, 9, 15), 24040, 24080, 24020, 24070),
            Bar(_ts(d, 9, 30), 24070, 24140, 24065, 24135),  # > 24080
            Bar(_ts(d, 9, 45), 24135, 24160, 24040, 24050),  # pulls back
            Bar(_ts(d, 10, 0), 24050, 24060, 24010, 24020),
        ]
        strike = 24050
        ce_15m = _build_option_series(
            d, exp, strike, "CE", 15,
            [
                (9, 15, 95, 118, 90, 110),
                (9, 30, 112, 146, 110, 142),   # breaks 118 -> next sq at_or_above = 144 (SL 112.5)
                (9, 45, 142, 150, 118, 120),   # still > 112.5
                (10, 0, 120, 125, 105, 109),   # closes <= 112.5 -> OPTION_CLOSE_SL!
            ],
        )
        pe_15m = _build_option_series(
            d, exp, strike, "PE", 15,
            [(9, 15, 95, 115, 90, 105), (9, 30, 105, 108, 70, 72), (9, 45, 72, 95, 70, 90), (10, 0, 90, 112, 85, 110)],
        )
        store = InMemoryMarketDataStore(
            spot_1m_by_date={},
            spot_1d=[prev_day],
            lot_sizes_by_date={d: 65},
            spot_tf_overrides={(d, "15m"): spot_15m},
            option_tf_overrides={(d, "15m", exp, strike, "CE"): ce_15m, (d, "15m", exp, strike, "PE"): pe_15m},
        )
        strat = OptionSquaresStrategy(OptionSquaresConfig(timeframe="15m", square_fill_mode="at_or_above"))
        # Entry sq 144 -> SL 112.5 -> risk 31.5*65 = ₹2,047.50 -> blocked on strict 2% ₹1L, allowed if override 0.025
        rep_strict = BacktestEngine().run_backtest(strat, store, PROFILE_100K)
        self.assertEqual(rep_strict.total_trades, 0)
        self.assertIn("exceeds max risk cap", rep_strict.skipped_signals[0].reason)

        rep_override = BacktestEngine().run_backtest(strat, store, PROFILE_100K, allow_one_lot_risk_override_pct=0.025)
        self.assertEqual(rep_override.total_trades, 1)
        self.assertEqual(rep_override.trades[0].exit_reason, "OPTION_CLOSE_SL")

    def test_config3_gap_day_o_eq_h_and_inside_bar(self):
        d = date(2026, 7, 17)
        exp = date(2026, 7, 23)
        prev_day = Bar(_ts(date(2026, 7, 16), 9, 15), 24000, 24020, 23950, 24000)
        # Gap up +0.75% (24180 vs 24000), Bar 1 O==H (24180 == 24180), Bar 2 Inside Bar [24120, 24170]
        bars_5m = [
            Bar(_ts(d, 9, 15), 24180, 24180, 24100, 24130),
            Bar(_ts(d, 9, 20), 24130, 24170, 24120, 24135),  # Inside Bar
            Bar(_ts(d, 9, 25), 24135, 24140, 24105, 24110),  # Breaks below Bar 2 Low (24120)
            Bar(_ts(d, 9, 30), 24110, 24125, 24090, 24095),  # Retests 24120 and closes < SL 24170 -> PE entry!
            Bar(_ts(d, 15, 15), 24020, 24030, 24000, 24010),
        ]
        strike = 24100
        pe_5m = _build_option_series(
            d, exp, strike, "PE", 5,
            [(9, 30, 90, 102, 88, 100), (15, 15, 150, 160, 145, 155)],
        )
        store = InMemoryMarketDataStore(
            spot_1m_by_date={},
            spot_1d=[prev_day],
            lot_sizes_by_date={d: 65},
            spot_tf_overrides={(d, "5m"): bars_5m},
            option_tf_overrides={(d, "5m", exp, strike, "PE"): pe_5m},
        )
        strat = GapDayStrategy(GapDayConfig(wick_tol_pts=0.0))
        rep = BacktestEngine().run_backtest(strat, store, PROFILE_100K, allow_one_lot_risk_override_pct=0.03)
        self.assertEqual(rep.total_trades, 1)
        self.assertEqual(rep.trades[0].option_type, "PE")
        self.assertEqual(rep.trades[0].exit_reason, "EOD_1515_EXIT")
        self.assertGreater(rep.net_pnl_inr, 0)

    def test_config4_combo_blocks_without_0907_and_runs_with_0907(self):
        d = date(2026, 7, 31)
        exp = date(2026, 8, 6)
        prev_day = Bar(_ts(date(2026, 7, 30), 9, 15), 24300, 24380, 24280, 24350)
        # Generate 40 5m bars from 09:15 (Bar 25 = 11:20 for 24361.45)
        bars_5m = []
        base_dt = _ts(d, 9, 15)
        for i in range(45):
            t = base_dt + timedelta(minutes=5 * i)
            if i == 25:
                bars_5m.append(Bar(t, 24360, 24370, 24340, 24365))  # Bar K=25 range=30
            elif i == 26:
                bars_5m.append(Bar(t, 24365, 24395, 24362, 24390))  # Closes > 24370
            elif i == 27:
                bars_5m.append(Bar(t, 24390, 24392, 24368, 24385))  # Retests 24370 -> CE entry
            elif i == 28:
                bars_5m.append(Bar(t, 24385, 24450, 24382, 24445))  # Hits POB T4 (24440.80)
            else:
                bars_5m.append(Bar(t, 24350, 24365, 24345, 24355))

        strike = 24400
        ce_5m = _build_option_series(
            d, exp, strike, "CE", 5,
            [(11, 30, 100, 108, 96, 105), (11, 35, 105, 145, 104, 140)],
        )
        store_no_0907 = InMemoryMarketDataStore(
            spot_1m_by_date={},
            spot_1d=[prev_day],
            lot_sizes_by_date={d: 65},
            spot_tf_overrides={(d, "5m"): bars_5m},
            option_tf_overrides={(d, "5m", exp, strike, "CE"): ce_5m},
        )
        strat = ComboTimingStrategy(ComboConfig(require_0907_preopen=True, allow_0915_open_deviation=False))
        rep_blocked = BacktestEngine().run_backtest(strat, store_no_0907, PROFILE_100K)
        self.assertEqual(rep_blocked.total_trades, 0)
        self.assertIn("09:07", rep_blocked.skipped_signals[0].reason)

        store_with_0907 = InMemoryMarketDataStore(
            spot_1m_by_date={},
            spot_1d=[prev_day],
            lot_sizes_by_date={d: 65},
            preopen_0907_by_date={d: Decimal("24361.45")},
            spot_tf_overrides={(d, "5m"): bars_5m},
            option_tf_overrides={(d, "5m", exp, strike, "CE"): ce_5m},
        )
        rep_ok = BacktestEngine().run_backtest(strat, store_with_0907, PROFILE_100K)
        self.assertEqual(rep_ok.total_trades, 1)
        self.assertEqual(rep_ok.trades[0].metadata["bar_k"], "25")
        self.assertEqual(rep_ok.trades[0].metadata["open_source"], "09:07_preopen")
        self.assertEqual(rep_ok.trades[0].exit_reason, "SPOT_FINAL_TARGET")

    def test_csv_store_resampling_and_s31_filter_gate(self):
        import tempfile
        from pathlib import Path
        from backtester.data_loader import CSVMarketDataStore, ContractSpecMissingError
        from backtester.strategies.base import FilterSettings

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "spot_1d.csv").write_text(
                "date,open,high,low,close,volume\n"
                "2025-12-31,26000,26150,25980,26130,1000\n"
                "2026-07-13,26100,26300,26080,26250,1000\n"
                "2026-07-14,26250,26310,26230,26280,1000\n",
                encoding="utf-8",
            )
            (root / "india_vix.csv").write_text("date,close\n2026-07-14,9.475\n", encoding="utf-8")
            (root / "lot_sizes.csv").write_text("date,lot_size\n2026-07-15,65\n", encoding="utf-8")

            # Six 1m Spot bars -> resamples cleanly to two 3m bars & one 5m bar
            spot_1m_rows = ["timestamp,open,high,low,close,volume"]
            for i in range(6):
                mm = 15 + i
                spot_1m_rows.append(f"2026-07-15 09:{mm:02d}:00,{26280+i},{26290+i},{26275+i},{26285+i},500")
            (root / "spot_1m.csv").write_text("\n".join(spot_1m_rows) + "\n", encoding="utf-8")

            store = CSVMarketDataStore(root)
            bars_3m = store.get_spot_bars(date(2026, 7, 15), "3m")
            bars_5m = store.get_spot_bars(date(2026, 7, 15), "5m")
            self.assertEqual(len(bars_3m), 2)
            self.assertEqual(bars_3m[0].high, 26292.0)
            self.assertEqual(len(bars_5m), 2)

            # S-31 contraction requires 2 consecutive tight days (only 2026-07-14 < 129.59 -> streak=1 -> blocked!)
            strat_s31 = POBIntradayStrategy(
                POBIntradayConfig(filters=FilterSettings(use_s31_contraction=True, s31_min_contraction_days=2))
            )
            rep = BacktestEngine().run_backtest(strat_s31, store, PROFILE_100K)
            self.assertEqual(rep.total_trades, 0)
            self.assertIn("S-31 blocked", rep.skipped_signals[0].reason)

            # Missing date lot size raises ContractSpecMissingError loudly
            with self.assertRaises(ContractSpecMissingError):
                store.get_daily_context(date(2026, 7, 20))


if __name__ == "__main__":
    unittest.main()
