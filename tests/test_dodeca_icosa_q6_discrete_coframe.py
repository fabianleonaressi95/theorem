import unittest

from audits.dodeca_icosa_q6_discrete_coframe import audit_discrete_coframe_transport


class TestQ6DiscreteCoframeTransport(unittest.TestCase):
    def test_coframe_is_compatible_with_dodecahedral_chain_lift(self):
        result = audit_discrete_coframe_transport()
        self.assertEqual(result["ambient_dimension"], 55)
        self.assertEqual(result["q6_vertices"], 64)
        self.assertEqual(result["q6_edges"], 192)
        self.assertEqual(result["q6_squares"], 240)
        self.assertEqual(result["dodecahedral_dual_vertices"], 20)
        self.assertEqual(result["dodecahedral_dual_edges"], 30)
        self.assertEqual(result["dodecahedral_pentagonal_faces"], 12)
        self.assertLess(result["coframe_chain_map_integral_residual"], 1e-8)
        self.assertLess(result["all_12_pentagonal_coframe_loop_closures"], 1e-8)
        self.assertLess(result["all_240_q6_square_coframe_closures"], 1e-8)
        self.assertLess(result["trivial_connection_square_holonomy_max_residual"], 1e-12)
        self.assertLess(result["antipodal_coframe_covariance_residual"], 1e-8)
        self.assertLess(result["antipodal_orthogonal_representation_residual"], 1e-8)
        self.assertLess(result["antipodal_orthogonality_residual"], 1e-8)
        self.assertGreater(result["square_parallelogram_defect_nonzero_count"], 0)


if __name__ == "__main__":
    unittest.main()
