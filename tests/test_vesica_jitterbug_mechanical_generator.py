import unittest

from scripts.audit_vesica_jitterbug_mechanical_generator import audit, audit_sample


class MechanicalGeneratorTests(unittest.TestCase):
    def test_derives_twelve_dap_generators_from_twenty_four_hinges(self):
        result = audit_sample(0.5)
        self.assertEqual(result["sector_count"], 12)
        self.assertEqual(result["hinge_rate_count"], 24)
        self.assertLess(result["max_generator_identity_residual"], 2e-5)
        self.assertLess(result["max_frame_transition_orthogonality_residual"], 2e-10)
        self.assertLess(result["max_frame_transition_normal_mapping_residual"], 2e-10)

    def test_generator_identity_and_rate_refinement(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertLess(result["residuals"]["max_generator_identity"], 2e-5)
        self.assertLess(result["refinement"]["max_hinge_rate_difference"], 2e-5)

    def test_epistemic_scope_is_instantaneous(self):
        result = audit()
        self.assertIn("NOT_A_FINITE_CONNECTION", result["epistemic_status"])
        self.assertIn("NO_HOLONOMY_OR_CURVATURE_CLAIM", result["epistemic_status"])


if __name__ == "__main__":
    unittest.main()
