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
        sweep = result["regularization_sensitivity"]
        self.assertEqual(len(sweep), 9)
        self.assertEqual(sweep[5]["lambda"], 2.0)
        self.assertLess(max(row["a5_edge_covariance_residual"] for row in sweep), 1e-7)
        self.assertLess(sweep[5]["max_frobenius_holonomy_delta_from_lambda_2"], 1e-12)
        self.assertGreater(
            max(row["max_frobenius_holonomy_delta_from_lambda_2"] for row in sweep),
            1e-6,
        )
        self.assertTrue(all(row["nontrivial_face_holonomy_count"] == 240 for row in sweep))
        alternatives = result["alternative_equivariant_completions"]
        self.assertEqual(len(alternatives), 2)
        self.assertEqual(
            {row["invariant_projector_weight"] for row in alternatives},
            {-0.5, 1.0},
        )
        self.assertLess(max(row["a5_edge_covariance_residual"] for row in alternatives), 1e-7)
        self.assertTrue(all(row["nontrivial_face_holonomy_count"] == 240 for row in alternatives))
        self.assertTrue(all(row["minimum_overlap_singular_value"] > 1e-9 for row in alternatives))
        self.assertGreater(
            max(row["max_frobenius_holonomy_delta_from_isotropic_lambda_2"] for row in alternatives),
            1e-6,
        )


        variational = result["variational_selection"]
        self.assertEqual(variational["edge_count"], 192)
        self.assertEqual(variational["unique_edge_minimizers"], 192)
        self.assertGreater(variational["minimum_secondary_uniqueness_margin"], 1e-10)
        self.assertLess(variational["maximum_reverse_transpose_residual"], 1e-7)
        self.assertLess(variational["a5_covariance_residual"], 1e-7)
        self.assertEqual(variational["nontrivial_square_holonomy_count"], 240)


if __name__ == "__main__":
    unittest.main()
