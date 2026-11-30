import unittest
from fractions import Fraction

from audits.dodeca_icosa_q6_count_bridge import (
    count_level_rewrite,
    interpolate_quadratic,
    platonic_flag_counts,
    q6_square_count,
)


class DodecaIcosaQ6CountBridgeTests(unittest.TestCase):
    def test_flag_counts_for_dual_solids(self):
        self.assertEqual(platonic_flag_counts(), (120, 120))

    def test_q6_has_240_square_faces(self):
        self.assertEqual(q6_square_count(), 240)

    def test_two_sheet_cardinality(self):
        dodeca, _ = platonic_flag_counts()
        self.assertEqual(2 * dodeca, q6_square_count())

    def test_exact_quadratic_coefficients(self):
        self.assertEqual(
            interpolate_quadratic(),
            (Fraction(1, 2), Fraction(1, 120), Fraction(1, 240)),
        )

    def test_spectral_interpolation_points(self):
        result = count_level_rewrite()
        self.assertEqual(
            result["spectral_values"],
            (Fraction(1, 2), Fraction(3, 5), Fraction(7, 10)),
        )
        self.assertTrue(result["rewrite_matches_counts"])
        self.assertFalse(result["geometric_map_proved"])


if __name__ == "__main__":
    unittest.main()
