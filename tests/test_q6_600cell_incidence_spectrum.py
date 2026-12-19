import unittest
import numpy as np

from audits.q6_600cell_incidence_spectrum import (
    full_audit,
    h4_roots,
    six_hundred_cell_graph,
    q6_antipodal_square_pair_graph,
    oriented_incidence,
)


class TestQ6600CellIncidenceSpectrum(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = full_audit()

    def test_exact_h4_root_and_600_cell_edge_counts(self):
        roots, adjacency = six_hundred_cell_graph()
        self.assertEqual(len(h4_roots()), 120)
        self.assertEqual(adjacency.shape, (120, 120))
        self.assertEqual(set(adjacency.sum(axis=1)), {12})
        self.assertEqual(int(adjacency.sum() // 2), 720)

    def test_q6_antipodal_pair_graph(self):
        pairs, adjacency = q6_antipodal_square_pair_graph()
        self.assertEqual(len(pairs), 120)
        self.assertEqual(adjacency.shape, (120, 120))
        self.assertTrue(np.array_equal(adjacency, adjacency.T))
        self.assertEqual(set(adjacency.sum(axis=1)), {16})
        self.assertEqual(int(adjacency.sum() // 2), 960)

    def test_oriented_incidence_laplacians(self):
        _, h4_adj = six_hundred_cell_graph()
        _, q6_adj = q6_antipodal_square_pair_graph()
        h4_inc, h4_edges = oriented_incidence(h4_adj)
        q6_inc, q6_edges = oriented_incidence(q6_adj)
        self.assertEqual(h4_inc.shape, (120, 720))
        self.assertEqual(q6_inc.shape, (120, 960))
        self.assertEqual(np.linalg.matrix_rank(h4_inc @ h4_inc.T), 119)
        self.assertEqual(np.linalg.matrix_rank(q6_inc @ q6_inc.T), 119)

    def test_degree_obstruction_is_exact(self):
        self.assertEqual(self.result["600_cell_degree_set"], (12,))
        self.assertEqual(self.result["q6_pair_graph_degree_set"], (16,))
        self.assertFalse(self.result["same_degree_profile"])
        self.assertEqual(self.result["status"]["graph_isomorphism"],
                         "PROVED_OBSTRUCTED_BY_DEGREE")

    def test_spectral_fingerprints_are_reported_as_numeric(self):
        self.assertFalse(self.result["same_laplacian_spectrum_numeric"])
        self.assertEqual(self.result["status"]["laplacian_eigenvalues"],
                         "NUMERIC_EIGENSOLVER")


if __name__ == "__main__":
    unittest.main()
