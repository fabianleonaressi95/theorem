import unittest

from audits.dodeca_icosa_q6_grassmann_connection import audit_q6_grassmann_connection


class TestQ6GrassmannConnection(unittest.TestCase):
    def test_a5_covariant_nontrivial_discrete_connection(self):
        result = audit_q6_grassmann_connection()
        self.assertEqual(result["q6_vertices"], 64)
        self.assertEqual(result["q6_edges"], 192)
        self.assertEqual(result["q6_square_faces"], 240)
        self.assertEqual(result["ambient_embedding_dimension"], 55)
        self.assertEqual(result["local_frame_dimension"], 6)
        self.assertEqual(result["a5_group_order"], 60)
        self.assertGreater(result["minimum_regularized_adjacent_overlap_singular_value"], 1e-9)
        self.assertLess(result["edge_transport_reverse_transpose_residual"], 1e-8)
        self.assertLess(result["a5_edge_transport_covariance_residual"], 1e-7)
        self.assertLess(result["square_holonomy_orthogonality_residual"], 1e-7)
        self.assertGreater(result["square_holonomy_nontrivial_count"], 0)


if __name__ == "__main__":
    unittest.main()
