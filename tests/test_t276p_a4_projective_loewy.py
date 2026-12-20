"""Regression tests for the T276-P projective Loewy layers."""
import unittest
from scripts.audits.t276p_a4_projective_loewy import audit

class TestT276PA4ProjectiveLoewy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_projective_dimensions_and_radical_powers(self):
        p1 = self.data["projective_indecomposables"]["P1"]
        p2 = self.data["projective_indecomposables"]["P2"]
        self.assertEqual(p1["radical_power_dimensions"], [4, 3, 1, 0])
        self.assertEqual(p2["radical_power_dimensions"], [8, 6, 2, 0])

    def test_p1_loewy_layers(self):
        p1 = self.data["projective_indecomposables"]["P1"]
        self.assertEqual([x["dimension"] for x in p1["Loewy_layer_data"]], [1, 2, 1])
        self.assertEqual(p1["simple_layers"], [["S(1)"], ["S(2)"], ["S(1)"]])

    def test_p2_loewy_layers(self):
        p2 = self.data["projective_indecomposables"]["P2"]
        self.assertEqual([x["dimension"] for x in p2["Loewy_layer_data"]], [2, 4, 2])
        self.assertEqual(p2["simple_layers"],
                         [["S(2)"], ["S(1)", "S(1)", "S(2)"], ["S(2)"]])

    def test_q6_and_c60_have_different_layer_profiles(self):
        self.assertEqual(self.data["Q_GAP_restricted_A4_Loewy_layer_dimensions"], [24, 12, 24])
        self.assertEqual(self.data["C60_restricted_A4_Loewy_layer_dimensions"], [15, 30, 15])

    def test_same_jordan_holder_multiplicities(self):
        expected = {"S(1)": 20, "S(2)": 20}
        self.assertEqual(self.data["Q_GAP_simple_composition_multiplicities"], expected)
        self.assertEqual(self.data["C60_simple_composition_multiplicities"], expected)

if __name__ == "__main__":
    unittest.main()
