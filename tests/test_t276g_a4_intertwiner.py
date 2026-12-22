#!/usr/bin/env python3
"""Tests for the exact common-A4 C60/Q6 intertwiner audit."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.audits.t276g_a4_intertwiner import audit


class TestT276GA4Intertwiner(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_status_and_group_orders(self):
        self.assertEqual(self.data["status"], "PASS_T276G_A4_INTERTWINER")
        g = self.data["groups"]
        self.assertEqual(g["GL32_order"], 168)
        self.assertEqual(g["A4_order"], 12)
        self.assertEqual(g["A5_order"], 60)

    def test_q6_has_regular_a4_orbit(self):
        q = self.data["Q6"]
        self.assertEqual(q["states"], 64)
        self.assertEqual(q["free_A4_orbit_size"], 12)

    def test_c60_restricts_to_five_regular_a4_orbits(self):
        c = self.data["C60"]
        self.assertEqual(c["A4_orbits"], 5)
        self.assertEqual(c["orbit_sizes"], [12] * 5)

    def test_five_exact_intertwiners(self):
        t = self.data["intertwiners"]
        self.assertEqual(t["matrix_shape"], [64, 60])
        self.assertEqual(t["number_constructed"], 5)
        self.assertEqual(t["each_rank"], 12)
        self.assertEqual(t["each_support_size"], 12)
        self.assertEqual(t["coefficient_field"], "Q")

    def test_scope_is_not_overstated(self):
        s = self.data["scope"]
        self.assertEqual(s["A5_equivariance"], "NOT CLAIMED")
        self.assertEqual(s["geometric_C60_to_Q6_map"], "OPEN")
        self.assertEqual(s["Q6_Hamming_adjacency_preservation"], "NOT CLAIMED")


if __name__ == "__main__":
    unittest.main()
