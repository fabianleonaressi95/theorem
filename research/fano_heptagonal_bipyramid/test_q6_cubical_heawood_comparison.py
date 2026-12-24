import unittest
from q6_cubical_heawood_comparison import audit

class Q6CubicalHeawoodComparisonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = audit()

    def test_cube_cell_counts_and_chain_identity(self):
        c = self.c
        self.assertEqual(c["cubical_q6_vertices_C0"], 64)
        self.assertEqual(c["cubical_q6_edges_C1"], 192)
        self.assertEqual(c["cubical_q6_squares_C2"], 240)
        self.assertTrue(c["d1_d2_is_zero_over_Z"])

    def test_exact_cubical_h1_vanishes(self):
        c = self.c
        self.assertEqual(c["rank_d1_over_Q_from_connectedness"], 63)
        self.assertEqual(c["rank_d2_mod_prime"], 129)
        self.assertEqual(c["rank_d2_over_Q_exact"], 129)
        self.assertEqual(c["cubical_2_skeleton_H1_rank"], 0)
        self.assertTrue(c["ordinary_cubical_1_hodge_laplacian_is_positive_definite"])

    def test_graph_homology_is_a_different_complex(self):
        c = self.c
        self.assertEqual(c["cube_1_skeleton_cycle_rank_before_filling_squares"], 129)
        self.assertEqual(c["q6_fano_expanded_incidence_graph_beta1"], 106)
        self.assertEqual(c["heawood_graph_beta1"], 8)
        self.assertEqual(c["T369_graph_kernel_rank"], 98)
        self.assertTrue(c["no_cubical_to_heawood_H1_surjection"])

if __name__ == "__main__":
    unittest.main()
