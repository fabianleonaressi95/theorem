import unittest

from audits.q6_t241_johnson_mixed_h1_representation import audit


class T241JohnsonMixedH1Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_mixed_sector_restricts_surjectively(self):
        self.assertEqual(self.result["q6_mixed_sector_dimension"], 49)
        self.assertEqual(self.result["restriction_matrix_shape"], [20, 49])
        self.assertEqual(self.result["restriction_rank"], 20)
        self.assertTrue(self.result["restriction_is_surjective_onto_vertex_cochains"])

    def test_surface_symmetry_and_representation_comparison(self):
        self.assertEqual(self.result["block_permutation_group_order"], 72)
        self.assertEqual(self.result["johnson_surface_automorphism_subgroup_order"], 2)
        self.assertTrue(self.result["mixed_sector_invariant_under_surface_subgroup"])
        self.assertEqual(self.result["surface_H1_dimension_over_Q"], 11)
        self.assertEqual(self.result["surface_H1_character_values"], [11, -1])
        self.assertEqual(self.result["mixed_sector_character_values"], [49, 9])
        self.assertEqual(self.result["mixed_H1_character_inner_product"], "265")
        self.assertEqual(self.result["mixed_sector_C2_eigenspace_dimensions"], [29, 20])
        self.assertEqual(self.result["surface_H1_C2_eigenspace_dimensions"], [5, 6])

    def test_vertex_gradient_is_exact(self):
        self.assertEqual(self.result["simplicial_coboundary_rank"], 19)
        self.assertEqual(self.result["mixed_gradient_rank"], 19)
        self.assertTrue(self.result["restricted_gradient_is_exact"])
        self.assertEqual(self.result["induced_H1_map_from_vertex_gradient_rank"], 0)


if __name__ == "__main__":
    unittest.main()
