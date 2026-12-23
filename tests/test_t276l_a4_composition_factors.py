#!/usr/bin/env python3
"""Regression tests for the T276-L composition-factor comparison."""
import unittest

from scripts.audits.t276l_a4_composition_factors import audit


class TestT276LA4CompositionFactors(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_c3_orbits(self):
        self.assertEqual(self.data["six_point_induced_module_C3_orbit_sizes"], [3, 3])
        self.assertEqual(self.data["regular_A4_module_C3_orbit_sizes"], [3, 3, 3, 3])

    def test_factors_of_transitive_modules(self):
        factors = self.data["composition_factors_per_module"]
        self.assertEqual(factors["F2[A4/C2]_dimension_6"],
                         {"simple_1d": 2, "simple_2d": 2})
        self.assertEqual(factors["F2[A4]_dimension_12"],
                         {"simple_1d": 4, "simple_2d": 4})

    def test_q6_and_c60_have_same_factors(self):
        self.assertEqual(self.data["Q_GAP_restricted_A4"],
                         {"simple_1d": 20, "simple_2d": 20})
        self.assertEqual(self.data["Q_GAP_restricted_A4"],
                         self.data["F2_C60_restricted_A4"])

    def test_total_dimension(self):
        f = self.data["Q_GAP_restricted_A4"]
        self.assertEqual(f["simple_1d"] + 2 * f["simple_2d"], 60)


if __name__ == "__main__":
    unittest.main()
