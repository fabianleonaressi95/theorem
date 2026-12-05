"""Regression tests for the exact A5 stabilizer of Q6 coordinate splits."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "audits"))

from q6_a5_four_plus_two_stabilizer import run_audit  # noqa: E402


class Q6A5FourPlusTwoStabilizerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # T121 reconstructs the exact A5 action over Q(sqrt(5)); run once.
        cls.result = run_audit()

    def test_a5_has_one_orbit_on_two_axis_subsets(self):
        self.assertEqual(self.result["group_order"], 60)
        self.assertEqual(self.result["two_axis_subsets"], 15)
        self.assertEqual(self.result["orbit_sizes"], [15])

    def test_each_four_plus_two_split_has_v4_stabilizer(self):
        self.assertEqual(self.result["stabilizer_order_by_pair"], [4])
        self.assertEqual(self.result["stabilizer_element_orders"], [(1, 2, 2, 2)])

    def test_no_full_a5_invariant_four_plus_two_split(self):
        self.assertTrue(self.result["checks"]["no_A5_invariant_coordinate_4_plus_2_split"])
        self.assertTrue(self.result["pass"])


if __name__ == "__main__":
    unittest.main()
