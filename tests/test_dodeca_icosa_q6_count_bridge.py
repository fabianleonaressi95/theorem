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
    def test_signed_icosahedral_lift_has_order_60(self):
        from audits.dodeca_icosa_q6_count_bridge import icosahedral_signed_axis_group
        self.assertEqual(len(icosahedral_signed_axis_group()),60)

    def test_signed_icosahedral_action_orbit_decomposition(self):
        from audits.dodeca_icosa_q6_count_bridge import square_orbit_sizes_under_signed_icosahedral_action
        sizes=square_orbit_sizes_under_signed_icosahedral_action()
        self.assertEqual(sizes,(30,30,60,60,60))
        self.assertEqual(sum(sizes),240)

    def test_flag_normalized_taylor_derivation_is_exact(self):
        from audits.dodeca_icosa_q6_count_bridge import flag_normalized_taylor_data
        result = flag_normalized_taylor_data()
        self.assertEqual(result["flag_count"],120)
        self.assertEqual(result["single_flag_mass"],Fraction(1,120))
        self.assertEqual(result["polynomial_coefficients"],
                         (Fraction(1,2),Fraction(1,120),Fraction(1,240)))
        self.assertEqual(result["polynomial_values_at_0_1_2"],
                         (Fraction(1,2),Fraction(41,80),Fraction(8,15)))

    def test_constant_second_forward_difference(self):
        from audits.dodeca_icosa_q6_count_bridge import (
            second_forward_difference, interpolate_quadratic
        )
        coeffs=interpolate_quadratic()
        self.assertEqual(
            tuple(second_forward_difference(coeffs,x) for x in range(-5,6)),
            (Fraction(1,120),)*11
        )

    def test_flag_count_alone_does_not_determine_curvature(self):
        from audits.dodeca_icosa_q6_count_bridge import flag_count_identifiability_audit
        result=flag_count_identifiability_audit()
        self.assertEqual(result["uniform_atom_mass"],Fraction(1,120))
        self.assertEqual(result["zero_observable_second_differences"],(0,0,0))
        self.assertEqual(result["unit_curvature_second_differences"],
                         (Fraction(1,120),)*3)
        self.assertEqual(result["sevenfold_curvature_second_differences"],
                         (Fraction(7,120),)*3)

    def test_dodecahedral_flag_coxeter_graph_has_120_flags(self):
        from audits.dodeca_icosa_q6_count_bridge import dodecahedral_flag_coxeter_audit
        result=dodecahedral_flag_coxeter_audit()
        self.assertEqual(result["flag_count"],120)
        self.assertEqual(result["generator_permutation_degrees"],(120,120,120))
        self.assertEqual(result["generator_involutions"],(True,True,True))
        self.assertTrue(all(result["coxeter_relations"].values()))
        self.assertTrue(result["connected"])
        self.assertEqual(sum(result["shell_sizes"]),120)

    def test_flag_graph_shell_count_does_not_have_constant_curvature(self):
        from audits.dodeca_icosa_q6_count_bridge import dodecahedral_flag_coxeter_audit
        result=dodecahedral_flag_coxeter_audit()
        self.assertEqual(result["shell_sizes"],
                         (1,3,5,7,9,11,12,12,12,12,11,9,7,5,3,1))
        self.assertFalse(result["constant_shell_curvature_1_over_120"])


if __name__ == "__main__":
    unittest.main()
