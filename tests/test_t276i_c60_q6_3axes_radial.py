import unittest

from scripts.audit_t276i_c60_q6_3axes_radial import (
    AXES, Q6, RADIAL, RESIDUAL, audit, gl32, apply_matrix, BITS,
    golden_section_cosine_audit,
)


class TestT276IC60Q63AxesRadial(unittest.TestCase):
    def test_exact_64_60_3_1_partition(self):
        self.assertEqual(len(Q6), 64)
        self.assertEqual(len(AXES), 3)
        self.assertEqual(len(RESIDUAL), 60)
        self.assertNotIn(RADIAL, AXES)
        self.assertEqual(set(Q6), set(RESIDUAL) | {RADIAL, *AXES})

    def test_1_7_7_49_and_residual_7_7_46(self):
        report = audit()
        self.assertEqual(report["block_counts_1_plus_7_plus_7_plus_49"],
                         {"zero": 1, "left_only": 7, "right_only": 7, "mixed": 49})
        self.assertEqual(report["residual_block_counts"],
                         {"zero": 0, "left_only": 7, "right_only": 7, "mixed": 46})

    def test_axis_triple_stabilizer_is_s3(self):
        group = gl32()
        stabilizer = [g for g in group
                      if {apply_matrix(g, e) for e in BITS} == set(BITS)]
        self.assertEqual(len(group), 168)
        self.assertEqual(len(stabilizer), 6)

    def test_factor_swap_and_complement_are_distinguished(self):
        report = audit()["symmetry"]
        self.assertTrue(report["factor_swap_preserves_partition"])
        self.assertFalse(report["bitwise_complement_preserves_exceptional_set"])
        self.assertFalse(report["full_diagonal_GL3_2_preserves_axis_triple"])

    def test_golden_section_stachel_cosine_exact_in_q_sqrt5(self):
        report = golden_section_cosine_audit()
        self.assertEqual(report["ell_squared_at_both_golden_parameters"], "7 - 3*sqrt(5)")
        self.assertEqual(report["cos_tau_squared_at_t_1_over_phi"], "(7 - 3*sqrt(5))/16")
        self.assertEqual(report["cos_tau_squared_at_t_1_over_phi_squared"], "5/8")
        self.assertEqual(report["positive_cos_tau_at_t_1_over_phi_squared"], "sqrt(10)/4")
        self.assertEqual(report["shape_ratio_at_both_golden_parameters"], "(1 + sqrt(5))/2")
        self.assertEqual(report["fixed_panel_dihedral_cosine"], "-1/3")

    def test_radial_label_not_laplacian_kernel_vector(self):
        report = audit()
        self.assertFalse(report["geometry"]["radial_label_is_a_laplacian_null_eigenvector"])
        self.assertTrue(report["scope"]["is_label_partition"])
        self.assertFalse(report["scope"]["is_Laplacian_eigenspace_decomposition"])


if __name__ == "__main__":
    unittest.main()
