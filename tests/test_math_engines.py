"""Unit tests validating mathematical parity with original Pine Scripts & Excel sheets."""

import unittest
from datetime import datetime
from decimal import Decimal

from backtester.math_engines import (
    compute_combo_timing,
    compute_expected_move,
    compute_pob_levels,
    compute_square_plan_long,
    compute_vix_daily_range,
    count_contraction_streak,
    find_qualifying_square_k,
    resolve_strike,
    round_strike_half_up,
)
from backtester.models import Bar


class TestMathEngines(unittest.TestCase):
    def test_pob_matches_pinescript_and_preserves_inversion(self):
        # BankNifty example from Session 5 frame_010
        pob_script = compute_pob_levels(57712.0, 57577.0, target_order="script")
        self.assertAlmostEqual(pob_script.bull_onm, 57731.71, places=2)
        self.assertAlmostEqual(pob_script.bull_decider, 57743.86, places=2)
        self.assertAlmostEqual(pob_script.bull_sl, 57680.14, places=2)
        # Verify exact non-monotonic ordering T2 > T3 and T4 > T5
        self.assertGreater(pob_script.bull_targets[1], pob_script.bull_targets[2])
        self.assertGreater(pob_script.bull_targets[3], pob_script.bull_targets[4])

        pob_sorted = compute_pob_levels(57712.0, 57577.0, target_order="sorted")
        self.assertEqual(pob_sorted.bull_targets, tuple(sorted(pob_script.bull_targets)))

    def test_expected_move_matches_range_calc_script(self):
        # BankNifty Monthly from Session 9 Part 1 frame_058: Close=57543, VIX=13.05, DTE=30
        em = compute_expected_move(57543.0, 13.05, dte=30, diy=360)
        self.assertAlmostEqual(em.expected_move, 2167.77, places=2)
        self.assertAlmostEqual(em.high_range, 59710.77, places=2)
        self.assertAlmostEqual(em.low_range, 55375.23, places=2)
        self.assertEqual(em.step_size, 2168)
        self.assertEqual(em.bull_targets[0], 61879)
        self.assertEqual(em.bear_targets[0], 53207)

    def test_vix_daily_range_and_contraction_streak(self):
        dr = compute_vix_daily_range(26130.0, 9.475, diy=365)
        self.assertAlmostEqual(dr, 129.5902, places=3)
        bars = [
            Bar(datetime(2026, 7, 1, 9, 15), 24000, 24180, 24000, 24150),  # 180 > 129.6
            Bar(datetime(2026, 7, 2, 9, 15), 24150, 24230, 24130, 24200),  # 100 < 129.6
            Bar(datetime(2026, 7, 3, 9, 15), 24200, 24290, 24190, 24240),  # 100 < 129.6
        ]
        self.assertEqual(count_contraction_streak(bars, dr), 2)

    def test_square_numbers_three_step_midpoint_and_boundary(self):
        plan144 = compute_square_plan_long(12)
        self.assertEqual(plan144.entry_square, 144)
        self.assertEqual(plan144.sl_square, 81)
        self.assertAlmostEqual(plan144.closing_sl, 112.5)
        self.assertEqual(plan144.targets, (169, 196, 225))

        plan100 = compute_square_plan_long(10)
        self.assertEqual(plan100.sl_square, 49)
        self.assertAlmostEqual(plan100.closing_sl, 74.5)

        plan9 = compute_square_plan_long(3)
        self.assertEqual(plan9.sl_square, 0)
        self.assertAlmostEqual(plan9.closing_sl, 4.5)

        self.assertEqual(find_qualifying_square_k(138.0, "at_or_above"), 12)
        self.assertIsNone(find_qualifying_square_k(12.0, "at_or_above", min_k=5))

    def test_combo_digit_sums_and_amber_integrity(self):
        c1 = compute_combo_timing(Decimal("24361.45"))
        self.assertEqual((c1.n_int, c1.n_dec, c1.combo_type, c1.bar_k), (16, 25, "NON_COMBO", 25))

        c2 = compute_combo_timing("14335.00")
        self.assertEqual((c2.n_int, c2.n_dec, c2.combo_type, c2.bar_k), (16, 16, "TYPE1_NO_DEC", 32))

        c3 = compute_combo_timing("24361.97")
        self.assertEqual((c3.n_int, c3.n_dec, c3.combo_type, c3.bar_k), (16, 32, "TYPE2_DOUBLE", 32))

        # Direct Python arithmetic prevents Session 11 frame_009 AMBER 67263->33 live workbook bug
        c_amber = compute_combo_timing("67263")
        self.assertEqual(c_amber.n_int, 24)
        self.assertEqual(c_amber.bar_k, 24)

    def test_strike_half_up_rounding(self):
        self.assertEqual(round_strike_half_up(24127.6, 50), 24150)
        self.assertEqual(round_strike_half_up(24125.0, 50), 24150)
        self.assertEqual(resolve_strike(24127.6, "CE", "ATM", 50), 24150)
        self.assertEqual(resolve_strike(24127.6, "CE", "ITM_1", 50), 24100)
        self.assertEqual(resolve_strike(24127.6, "PE", "ITM_1", 50), 24200)


if __name__ == "__main__":
    unittest.main()
