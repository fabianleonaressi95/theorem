import unittest

from audits.dodeca_icosa_q6_nonradial_metric import audit_nonradial_q6_embedding


class TestQ6NonradialMetric(unittest.TestCase):
    def test_global_a5_equivariant_psd_metric_preserves_icosahedral_orbit(self):
        result = audit_nonradial_q6_embedding()
        self.assertEqual(result["q6_vertices"], 64)
        self.assertEqual(result["q6_a5_orbit_sizes"], (12, 12, 20, 20))
        self.assertEqual(result["selected_icosahedral_orbit_size"], 12)
        self.assertEqual(result["a5_group_order"], 60)
        self.assertEqual(result["embedding_dimension"], 55)
        self.assertEqual(result["gram_rank"], 55)
        self.assertTrue(result["gram_psd"])
        self.assertGreater(result["minimum_distinct_vertex_squared_distance"], 0.0)
        self.assertLess(result["a5_distance_invariance_residual"], 1e-8)
        self.assertLess(result["a5_orthogonality_residual"], 1e-8)
        self.assertLess(result["a5_coordinate_equivariance_residual"], 1e-8)
        self.assertLess(result["selected_12_metric_preservation_residual"], 1e-8)
        self.assertEqual(result["q6_edges"], 192)
        self.assertEqual(result["q6_squares"], 240)
        self.assertEqual(result["square_boundary_edge_occurrences"], 960)
        self.assertTrue(result["all_square_data_finite"])


if __name__ == "__main__":
    unittest.main()
