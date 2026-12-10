import unittest

from audits.q6_t242_barycentric_response_johnson_h1 import audit


class T242BarycentricResponseJohnsonH1Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_law_and_surface_geometry_are_used(self):
        self.assertEqual(self.result["surface_f_vector"], [20, 90, 60])
        self.assertEqual(self.result["surface_link_landmarks_per_vertex"], 9)
        self.assertEqual(self.result["mixed_sector_dimension"], 49)
        self.assertEqual(
            self.result["gradient_convention"],
            "exact partial derivatives of the multilinear extension on {0,1}^6",
        )
        self.assertEqual(self.result["susceptibility_law"], "dc/dlambda = Sigma g")
        self.assertTrue(self.result["D1D0_zero"])

    def test_only_closed_responses_descend_to_h1(self):
        self.assertEqual(self.result["edge_response_matrix_shape"], [90, 49])
        self.assertEqual(self.result["face_curvature_matrix_shape"], [60, 49])
        self.assertEqual(self.result["face_curvature_rank"], 0)
        self.assertEqual(self.result["closed_parameter_subspace_dimension"], 49)
        self.assertEqual(self.result["edge_response_rank"], 14)
        self.assertEqual(self.result["closed_edge_cochain_rank"], 14)
        self.assertEqual(self.result["induced_H1_image_rank_mod_exact_cochains"], 0)
        self.assertEqual(self.result["surface_H1_dimension_over_Q"], 11)

    def test_covariance_is_supported_on_local_landmark_spans(self):
        self.assertTrue(self.result["local_covariance_ranks"])
        self.assertTrue(all(0 <= r <= 6 for r in self.result["local_covariance_ranks"]))


if __name__ == "__main__":
    unittest.main()
