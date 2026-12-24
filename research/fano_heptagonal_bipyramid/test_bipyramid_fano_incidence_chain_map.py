import unittest

from bipyramid_fano_incidence_chain_map import certificate, matrices, matmul


class IncidenceChainMapTests(unittest.TestCase):
    def test_graph_sizes(self):
        c = certificate()
        self.assertEqual((c["source_vertices"], c["source_edges"]), (35, 42))
        self.assertEqual((c["target_vertices"], c["target_edges"]), (14, 21))

    def test_chain_map_identity(self):
        c = certificate()
        self.assertTrue(c["chain_map_identity"])

    def test_each_target_incidence_has_two_preimages(self):
        self.assertTrue(certificate()["each_target_incidence_has_two_preimages"])

    def test_cycle_ranks(self):
        c = certificate()
        self.assertEqual(c["source_cycle_rank"], 8)
        self.assertEqual(c["target_cycle_rank"], 8)

    def test_induced_h1_rank(self):
        c = certificate()
        self.assertEqual(c["induced_H1_rank_over_Q"], 1)
        self.assertEqual(c["induced_H1_kernel_dimension_over_Q"], 7)

    def test_face_edge_incidence_maps_to_fano_incidence(self):
        sv, se, tv, te, ds, dt, f0, f1 = matrices()
        self.assertEqual(matmul(dt, f1), matmul(f0, ds))


if __name__ == "__main__":
    unittest.main()
