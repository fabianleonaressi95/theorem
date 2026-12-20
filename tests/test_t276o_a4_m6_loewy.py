"""Regression tests for the T276-O Loewy structure of M6."""
import unittest
from scripts.audits.t276o_a4_m6_loewy import audit

class TestT276OA4M6Loewy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_v4_has_three_two_point_orbits(self):
        self.assertEqual(self.data["V4_orbit_sizes_on_A4_C2"], [2, 2, 2])

    def test_radical_equals_socle(self):
        self.assertEqual(self.data["radical_dimension"], 3)
        self.assertEqual(self.data["socle_dimension"], 3)
        self.assertTrue(self.data["radical_equals_socle"])

    def test_loewy_length_two(self):
        self.assertEqual(self.data["Loewy_length"], 2)
        self.assertEqual(self.data["top_dimension"], 3)
        self.assertEqual(self.data["socle_dimension_again"], 3)

    def test_each_layer_has_two_simple_types(self):
        layers = self.data["Loewy_layers"]
        self.assertEqual(layers[0]["composition"], ["S(1)", "S(2)"])
        self.assertEqual(layers[1]["composition"], ["S(1)", "S(2)"])

    def test_c3_action_is_regular_on_three_orbits(self):
        p = self.data["C3_action_on_three_V4_orbits"]
        self.assertEqual(sorted(p), [0, 1, 2])
        self.assertNotEqual(p, [0, 1, 2])

if __name__ == "__main__":
    unittest.main()
