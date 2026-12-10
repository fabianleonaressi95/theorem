import unittest

from audits.q6_t243_covariant_weitzenbock import audit


class T243CovariantWeitzenboeckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_covariance_support_geometry_is_exact(self):
        self.assertEqual(self.result["surface_f_vector"], [20, 90, 60])
        self.assertEqual(self.result["link_landmarks_per_vertex"], 9)
        self.assertEqual(self.result["local_covariance_ranks"], [4] * 20)
        self.assertEqual(self.result["local_covariance_kernel_dimensions"], [2] * 20)
        self.assertEqual(self.result["adjacent_support_join_ranks"], {5: 90})
        self.assertEqual(
            self.result["adjacent_support_intersection_dimensions"], {3: 90}
        )

    def test_edge_transport_is_exact_and_compatible(self):
        self.assertEqual(self.result["edge_transport_checks"], 90)
        self.assertEqual(self.result["connection_status"].split(":")[0],
                         "EXACT_CERTIFICATE")

    def test_face_holonomy_is_a_reflection_on_each_fiber(self):
        self.assertEqual(self.result["face_holonomy_orders"], {2: 60})
        self.assertEqual(self.result["face_holonomy_traces_on_fiber"], {2: 60})
        self.assertEqual(self.result["face_holonomy_determinants_on_fiber"], {-1: 60})
        self.assertEqual(self.result["face_holonomy_rank_minus_identity"], {1: 60})

    def test_connection_energy_is_exact(self):
        self.assertEqual(self.result["connection_stiffness_shape"], [80, 80])
        self.assertTrue(self.result["connection_stiffness_symmetric"])

    def test_bundle_valued_covariant_hodge_operators(self):
        self.assertEqual(self.result["bundle_DA0_shape"], [360, 80])
        self.assertEqual(self.result["bundle_DA1_shape"], [240, 360])
        self.assertEqual(self.result["bundle_curvature_defect_shape"], [240, 80])
        self.assertEqual(self.result["bundle_curvature_face_ranks"], {1: 60})
        self.assertEqual(self.result["bundle_hodge_1_shape"], [360, 360])
        self.assertTrue(self.result["bundle_hodge_1_selfadjoint_in_metric"])

    def test_independent_rough_laplacian_and_holonomy_curvature(self):
        self.assertEqual(self.result["rough_laplacian_shape"], [360, 360])
        self.assertTrue(self.result["rough_laplacian_selfadjoint_in_metric"])
        self.assertEqual(self.result["holonomy_curvature_shape"], [360, 360])
        self.assertTrue(self.result["holonomy_curvature_selfadjoint_in_metric"])
        self.assertGreater(self.result["rough_edge_adjacency_count"], 0)
        self.assertEqual(self.result["vertex_star_offdiag_pair_count"], 720)
        self.assertTrue(self.result["vertex_star_support_matches_all_incident_pairs"])
        self.assertEqual(self.result["face_curl_offdiag_pair_count"], 180)
        self.assertTrue(self.result["face_curl_support_matches_face_pairs"])
        self.assertTrue(self.result["hodge_split_exact"])
        self.assertEqual(self.result["star_divergence_shape"], [80, 360])
        self.assertTrue(self.result["star_divergence_matches_metric_adjoint"])
        self.assertTrue(self.result["star_divergence_laplacian_matches_vertex_term"])
        self.assertEqual(self.result["star_divergence_offdiag_pair_count"], 720)
        self.assertEqual(self.result["face_residual_offdiag_pair_count"], 180)
        self.assertFalse(self.result["face_residual_is_block_diagonal"])
        self.assertEqual(self.result["full_star_pair_count"], 720)
        self.assertEqual(self.result["full_star_rough_shape"], [360, 360])
        self.assertTrue(self.result["full_star_rough_selfadjoint_in_metric"])
        self.assertIsInstance(self.result["full_star_candidate_exact"], bool)
        self.assertGreaterEqual(self.result["full_star_residual_nonzero_blocks"], 0)
        self.assertIsInstance(self.result["weitzenboeck_candidate_exact"], bool)
        self.assertGreaterEqual(self.result["weitzenboeck_residual_nonzero_blocks"], 0)

    def test_exact_scalar_hodge_baseline(self):
        self.assertTrue(self.result["D1D0_zero"])
        self.assertEqual(self.result["rank_D0"], 19)
        self.assertEqual(self.result["rank_D1"], 60)
        self.assertEqual(self.result["hodge_1_laplacian_shape"], [90, 90])
        self.assertEqual(self.result["hodge_1_laplacian_rank"], 79)
        self.assertEqual(self.result["hodge_1_harmonic_dimension"], 11)

    def test_weitzenboeck_status_matches_exact_candidate_identity(self):
        if self.result["weitzenboeck_candidate_exact"]:
            self.assertTrue(self.result["weitzenboeck_status"].startswith("EXACT_CERTIFICATE"))
        else:
            self.assertTrue(self.result["weitzenboeck_status"].startswith("OPEN"))


if __name__ == "__main__":
    unittest.main()
