import unittest
from fractions import Fraction
from audits.dodeca_icosa_q6_count_bridge import (
    count_level_rewrite, icosahedral_axis_permutation_group,
    interpolate_quadratic, platonic_flag_counts, q6_square_count,
    square_orbit_sizes_under_axis_permutations,
)

class DodecaIcosaQ6CountBridgeTests(unittest.TestCase):
    def test_flag_counts_for_dual_solids(self):
        self.assertEqual(platonic_flag_counts(), (120,120))
    def test_q6_has_240_square_faces(self):
        self.assertEqual(q6_square_count(), 240)
    def test_two_sheet_cardinality(self):
        self.assertEqual(2*platonic_flag_counts()[0], q6_square_count())
    def test_exact_quadratic_coefficients(self):
        self.assertEqual(interpolate_quadratic(),
                         (Fraction(1,2),Fraction(1,120),Fraction(1,240)))
    def test_spectral_interpolation_points(self):
        result = count_level_rewrite()
        self.assertEqual(result["spectral_values"],
                         (Fraction(1,2),Fraction(3,5),Fraction(7,10)))
        self.assertTrue(result["rewrite_matches_counts"])
        self.assertFalse(result["geometric_map_proved"])
    def test_degree_six_icosahedral_axis_group_is_A5(self):
        self.assertEqual(len(icosahedral_axis_permutation_group()),60)
    def test_unsigned_axis_action_orbit_decomposition(self):
        sizes = square_orbit_sizes_under_axis_permutations()
        self.assertEqual(sizes,(15,15,15,15,30,30,30,30,60))
        self.assertEqual(sum(sizes),240)

if __name__ == "__main__":
    unittest.main()
