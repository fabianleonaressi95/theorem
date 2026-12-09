import unittest

from audits.dodeca_icosa_q6_psi_metric_lift import audit_a5_metric_lift


class TestA5PsiMetricLift(unittest.TestCase):
    def test_reynolds_metric_is_a5_invariant_euclidean_metric(self):
        result = audit_a5_metric_lift()
        self.assertEqual(result["group_order"], 60)
        self.assertFalse(result["original_psi_metric_is_A5_invariant"])
        self.assertGreater(result["original_psi_metric_max_A5_distortion"], 0.1)
        self.assertLess(result["reynolds_metric_A5_invariance_residual"], 1e-9)
        self.assertTrue(result["squared_euclidean_certificate"])
        self.assertTrue(result["is_metric"])
        self.assertEqual(result["centered_gram_rank"], 6)
        self.assertEqual(result["six_dimensional_coordinate_shape"], (12, 6))
        self.assertLess(result["orthogonal_representation_residual"], 1e-8)
        self.assertLess(result["orthogonality_residual"], 1e-8)
        self.assertEqual(result["reynolds_metric_pair_classes"]["edge"]["count"], 30)
        self.assertEqual(
            result["reynolds_metric_pair_classes"]["other_nonantipodal"]["count"], 30
        )
        self.assertEqual(result["reynolds_metric_pair_classes"]["antipodal"]["count"], 6)
        self.assertLess(result["closed_form_residual"], 1e-9)
        self.assertTrue(result["edge_class_matches_q6_hamming_two_graph"])
        self.assertTrue(result["three_pair_classes_are_exact_a5_orbits"])
        self.assertEqual(result["a5_pair_orbit_sizes"], {"edge": 30, "other_nonantipodal": 30, "antipodal": 6})


if __name__ == "__main__":
    unittest.main()
