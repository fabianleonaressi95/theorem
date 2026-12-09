"""Regression tests for the 12-parameter Stachel edge-split rigidity audit."""
import unittest

from scripts.audit_vesica_independent_edge_parameter_rigidity import audit


class IndependentEdgeParameterRigidityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_only_uniform_branch_tangent_survives(self):
        self.assertEqual(self.result["status"], "PASS")
        self.assertEqual(self.result["independent_edge_parameters"], 12)
        for sample in self.result["samples"]:
            self.assertEqual(sample["constraint_jacobian_shape"], [23, 12])
            self.assertEqual(sample["rank"], 11)
            self.assertEqual(sample["nullity"], 1)
            self.assertTrue(sample["one_uniform_tangent_only"])
            self.assertLess(sample["null_vector_distance_from_uniform"], 2e-6)

    def test_all_eight_panels_remain_equilateral_at_symmetric_samples(self):
        for sample in self.result["samples"]:
            self.assertLess(sample["max_panel_side_equality_residual"], 2e-12)

    def test_claim_is_limited_to_the_edge_split_ansatz(self):
        self.assertIn("NOT_A_GLOBAL_MOBILITY_PROOF",
                      self.result["epistemic_status"])
        self.assertIn("full 20-body/24-hinge Jacobian",
                      self.result["limitations"])


if __name__ == "__main__":
    unittest.main()
