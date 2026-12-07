"""Unit tests verifying ₹50,000 and ₹1,00,000 capital and risk controls."""

import unittest
from datetime import date, time

from backtester.models import PROFILE_50K, PROFILE_100K
from backtester.risk_manager import RiskManager


class TestRiskManager(unittest.TestCase):
    def test_three_lots_never_auto_allocated_and_budget_enforced(self):
        # Entry at 144, SL at 112.5 => 31.5 pts * 65 lot = ₹2,047.50 planned risk/lot
        rm50 = RiskManager(PROFILE_50K)
        dec50 = rm50.evaluate_sizing(entry_price=144.0, planned_sl_pts=31.5, lot_size=65, prefer_two_lots=True)
        # 1 lot risk = 2047.50 > 2% of 50k (1000) -> strictly rejected
        self.assertFalse(dec50.approved)
        self.assertIn("exceeds max risk cap", dec50.reason)

        # On ₹1,00,000 capital, 2% cap = ₹2,000 -> entry at 121 (SL 92.5 => 28.5*65 = ₹1,852.50) approves 1 lot only (not 2 or 3!)
        rm100 = RiskManager(PROFILE_100K)
        dec100 = rm100.evaluate_sizing(entry_price=121.0, planned_sl_pts=28.5, lot_size=65, prefer_two_lots=True)
        self.assertTrue(dec100.approved)
        self.assertEqual(dec100.lots, 1)
        self.assertEqual(dec100.qty, 65)

        # Tight SL setup (15 pts * 65 = ₹975): allows 2 lots on ₹1L (₹1,950 <= ₹2,000) when 2-lot partial enabled
        dec100_two = rm100.evaluate_sizing(entry_price=100.0, planned_sl_pts=15.0, lot_size=65, prefer_two_lots=True)
        self.assertTrue(dec100_two.approved)
        self.assertEqual(dec100_two.lots, 2)

    def test_no_averaging_cutoff_and_daily_loss_breakers(self):
        rm = RiskManager(PROFILE_100K)
        rm.start_new_day(date(2026, 7, 15))

        ok_open, _ = rm.check_entry_allowed(time(10, 0), open_positions_count=0)
        self.assertTrue(ok_open)

        # Averaging down blocked when position already open
        ok_avg, reason_avg = rm.check_entry_allowed(time(10, 5), open_positions_count=1)
        self.assertFalse(ok_avg)
        self.assertIn("No averaging", reason_avg)

        # Cutoff after 15:05 blocked
        ok_late, _ = rm.check_entry_allowed(time(15, 10), open_positions_count=0)
        self.assertFalse(ok_late)

        # Daily loss limit -4% (-4,000 on ₹1L) triggers stop
        rm.record_trade_pnl(-4100.0)
        ok_dl, reason_dl = rm.check_entry_allowed(time(11, 0), open_positions_count=0)
        self.assertFalse(ok_dl)
        self.assertIn("Max daily loss", reason_dl)

    def test_consecutive_losing_days_breaker(self):
        rm = RiskManager(PROFILE_100K)
        for day_num in range(1, 5):
            rm.start_new_day(date(2026, 7, day_num))
            rm.record_trade_pnl(-500.0)
        rm.start_new_day(date(2026, 7, 5))
        ok, reason = rm.check_entry_allowed(time(10, 0), open_positions_count=0)
        self.assertFalse(ok)
        self.assertIn("Consecutive losing-days", reason)


if __name__ == "__main__":
    unittest.main()
