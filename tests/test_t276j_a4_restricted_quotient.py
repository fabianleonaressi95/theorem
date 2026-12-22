#!/usr/bin/env python3
"""Regression tests for the T276-J A4 fixed-space obstruction."""
import unittest

from scripts.audits.t276j_a4_restricted_quotient import audit


class TestT276JA4RestrictedQuotient(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_group_orders(self):
        groups = self.data["groups"]
        self.assertEqual(groups["GL3_2_order"], 168)
        self.assertEqual(groups["A4_order"], 12)
        self.assertEqual(groups["C60_rotational_A5_order"], 60)

    def test_diagonal_a4_orbit_profile(self):
        q = self.data["Q6_diagonal_A4_orbits"]
        self.assertEqual(q["count"], 12)
        self.assertEqual(q["size_multiplicities"], {"1": 4, "6": 6, "12": 2})
        self.assertEqual(q["singleton_states"], [0, 5, 40, 45])

    def test_quotient_fixed_dimension(self):
        f = self.data["fixed_space_calculation"]
        self.assertEqual(f["dim_R_fixed"], 12)
        self.assertEqual(f["rank_of_orbit_parity_projection_on_R_fixed"], 4)
        self.assertEqual(f["dim_Q_fixed"], 8)

    def test_c60_fixed_dimension_and_obstruction(self):
        f = self.data["fixed_space_calculation"]
        self.assertEqual(f["dim_F2_C60_fixed"], 5)
        self.assertIn("8 != 5", self.data["conclusion"])


if __name__ == "__main__":
    unittest.main()
