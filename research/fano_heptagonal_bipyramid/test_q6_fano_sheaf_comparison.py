import unittest

from q6_fano_sheaf_comparison import audit


class Q6FanoSheafComparisonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_linear_quotient_and_chain_map(self):
        self.assertTrue(self.result["q6_to_fano_linear_quotient_verified"])
        self.assertEqual(self.result["q6_to_q3_chain_map_degrees_1_2"],
                         {1: True, 2: True})

    def test_graph_laplacian_pullback_scales_by_two(self):
        self.assertTrue(
            self.result[
                "q6_to_q3_graph_laplacian_pullback_intertwines_with_factor_2"
            ]
        )

    def test_hodge_pushforward_obstruction_is_exact(self):
        self.assertFalse(self.result["pushforward_hodge_intertwining_all_degrees"])
        expected = {
            0: {"nonzero_entries": 256, "max_absolute_entry": 3,
                "frobenius_norm_squared": 768},
            1: {"nonzero_entries": 576, "max_absolute_entry": 4,
                "frobenius_norm_squared": 3456},
            2: {"nonzero_entries": 960, "max_absolute_entry": 4,
                "frobenius_norm_squared": 3840},
        }
        self.assertEqual(self.result["pushforward_hodge_laplacian_commutators"],
                         expected)

    def test_fano_incidence_gram(self):
        self.assertTrue(self.result["fano_incidence_gram_equals_2I_plus_J"])
        self.assertEqual(
            self.result["fano_incidence_gram_eigenvalues"],
            {"9_multiplicity_1": 9, "2_multiplicity_6": 2},
        )

    def test_bipyramid_sheaf_degree_zero(self):
        sheaf = self.result["bipyramid_scalar_sheaf_degree_zero"]
        self.assertEqual(sheaf["bipyramid_sheaf_vertices"], 9)
        self.assertEqual(sheaf["bipyramid_sheaf_edges"], 21)
        self.assertEqual(sheaf["sheaf_d0_rank"], 8)
        self.assertEqual(sheaf["sheaf_laplacian_trace"], 1646)
        self.assertTrue(sheaf["sheaf_kernel_is_weight_vector"])
        self.assertEqual(sheaf["sheaf_h0_dimension"], 1)

    def test_no_unproved_cellular_map_to_bipyramid(self):
        self.assertTrue(self.result["warning_no_cellular_map_q6_to_bipyramid"])


if __name__ == "__main__":
    unittest.main()
