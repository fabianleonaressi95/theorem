import unittest
from fractions import Fraction

from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "audits"))
from t326_hesse_period_variation import audit, hesse_j, singular_parameters


class T326HessePeriodVariationTests(unittest.TestCase):
    def test_exact_j_variation(self):
        data = audit()
        self.assertEqual(data["j_at_0"], "0")
        self.assertEqual(data["j_at_1_over_2"], "-7414875/2744")
        self.assertTrue(data["j_nonconstant_witness"])

    def test_smooth_locus(self):
        self.assertFalse(singular_parameters(Fraction(0)))
        self.assertFalse(singular_parameters(Fraction(1, 2)))
        self.assertTrue(singular_parameters(Fraction(1)))
        with self.assertRaises(ValueError):
            hesse_j(Fraction(1))

    def test_hodge_line_ranks(self):
        self.assertEqual(audit()["hodge_line_dimensions_on_smooth_locus"], [1, 1])


if __name__ == "__main__":
    unittest.main()
