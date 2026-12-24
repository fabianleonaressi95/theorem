import unittest

from q6_singer_fano_incidence_expansion import audit


class Q6SingerFanoExpansionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = audit()

    def test_q6_fiber_partition(self):
        c = self.c
        self.assertEqual(c["q6_total_states"], 64)
        self.assertEqual(c["diagonal_kernel_states_excluded"], 8)
        self.assertEqual(c["nonkernel_states"], 56)
        self.assertTrue(c["each_nonzero_fiber_has_eight_states"])

    def test_expanded_graph_counts_and_eightfold_incidence(self):
        c = self.c
        self.assertEqual(c["source_expanded_incidence_graph_vertices"], 63)
        self.assertEqual(c["source_expanded_incidence_graph_edges"], 168)
        self.assertEqual(c["target_levi_graph_vertices"], 14)
        self.assertEqual(c["target_levi_graph_edges"], 21)
        self.assertTrue(c["each_target_incidence_has_eight_lifts"])

    def test_chain_map_and_equivariant_section(self):
        c = self.c
        self.assertTrue(c["chain_map_identity_dF1_equals_F0d"])
        self.assertTrue(c["section_is_chain_map"])
        self.assertTrue(c["F_after_G_is_identity_on_C0"])
        self.assertTrue(c["F_after_G_is_identity_on_C1"])

    def test_h1_map_is_split_surjective(self):
        c = self.c
        self.assertEqual(c["source_H1_rank"], 106)
        self.assertEqual(c["target_H1_rank"], 8)
        self.assertTrue(c["induced_H1_map_is_surjective"])
        self.assertEqual(c["induced_H1_rank"], 8)
        self.assertEqual(c["induced_H1_kernel_rank"], 98)

    def test_singer_equivariance_and_characters(self):
        c = self.c
        self.assertTrue(c["singer_order_7"])
        self.assertTrue(c["singer_equivariance_of_map_and_section"])
        self.assertEqual(c["source_H1_character"], [106, 1, 1, 1, 1, 1, 1])
        self.assertEqual(c["target_H1_character"], [8, 1, 1, 1, 1, 1, 1])
        self.assertEqual(c["kernel_H1_character"], [98, 0, 0, 0, 0, 0, 0])


if __name__ == "__main__":
    unittest.main()
