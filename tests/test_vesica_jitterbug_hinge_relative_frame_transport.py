import unittest

import numpy as np

from scripts.audit_vesica_jitterbug_hinge_relative_frame_transport import audit, exp_so3_vector


class HingeRelativeFrameTransportTests(unittest.TestCase):
    def test_rodrigues_exponential_is_proper_rotation(self):
        R = exp_so3_vector([0.3, -0.2, 0.7])
        self.assertLess(np.linalg.norm(R.T @ R - np.eye(3)), 1e-12)
        self.assertAlmostEqual(float(np.linalg.det(R)), 1.0, places=12)

    def test_hinge_ode_integration_converges_to_reconstructed_endpoint(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertLess(
            result["fine"]["max_endpoint_frame_error"],
            result["coarse"]["max_endpoint_frame_error"],
        )
        self.assertLess(result["fine"]["max_endpoint_frame_error"], 2e-4)

    def test_scope_is_one_dimensional_branch(self):
        result = audit()
        self.assertIn("ONE_DIMENSIONAL_M_O_BRANCH", result["epistemic_status"])
        self.assertIn("NO_CURVATURE", result["epistemic_status"])


if __name__ == "__main__":
    unittest.main()
