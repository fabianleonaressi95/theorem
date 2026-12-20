#!/usr/bin/env python3
"""Regression tests for the T276-K A4 module decomposition."""
import unittest

from scripts.audits.t276k_a4_module_decomposition import audit


class TestT276KA4ModuleDecomposition(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_exact_orbit_profile(self):
        self.assertEqual(self.data["full_Q6_orbit_profile"],
                         {"1": 4, "6": 6, "12": 2})

    def test_stabilizer_orders(self):
        self.assertEqual(self.data["orbit_stabilizers"],
                         {"size_1_stabilizer_order_12": 4,
                          "size_6_stabilizer_order_2": 6,
                          "size_12_stabilizer_order_1": 2})

    def test_quotient_dimension_and_decomposition(self):
        self.assertEqual(self.data["dimension_check"], 60)
        self.assertEqual(
            self.data["quotient_decomposition"],
            {"induced_from_C2_permutation_module_dimension_6": 6,
             "regular_A4_module_dimension_12": 2},
        )

    def test_comparison_with_c60(self):
        self.assertIn("5*F2[A4]", self.data["C60_comparison"])


if __name__ == "__main__":
    unittest.main()
