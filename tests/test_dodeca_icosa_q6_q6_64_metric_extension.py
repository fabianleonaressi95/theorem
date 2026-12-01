import unittest

from audits.dodeca_icosa_q6_q6_64_metric_extension import audit_q6_64_vertex_extension


class TestQ6SixtyFourVertexMetricExtension(unittest.TestCase):
    def test_radial_euclidean_extension_is_obstructed_but_squares_survive(self):
        result = audit_q6_64_vertex_extension()
        self.assertEqual(result["q6_vertex_count"], 64)
        self.assertEqual(result["signed_a5_order"], 60)
        self.assertTrue(result["radial_extension_impossible"])
        self.assertGreater(result["radial_extension_obstruction_gap"], 0.0)
        self.assertEqual(result["64x64_interpolant_shape"], (64, 64))
        self.assertTrue(result["64x64_interpolant_is_not_squared_euclidean"])
        self.assertLess(result["64x64_centered_gram_min_eigenvalue"], -1e-6)
        self.assertEqual(result["q6_square_count"], 240)
        self.assertEqual(result["q6_square_boundary_edge_count"], 960)
        self.assertEqual(result["signed_a5_images_of_q6_squares"], 240)
        self.assertTrue(result["signed_a5_preserves_all_240_squares"])
        self.assertEqual(result["icosahedral_hamming_two_edge_count"], 30)


if __name__ == "__main__":
    unittest.main()
