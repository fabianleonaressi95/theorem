"""Tests for the induced tangent-plane connection on the Vesica C6."""
import unittest

from scripts.audit_vesica_panel_tangent_bundle import audit


class VesicaPanelTangentBundleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit(ds=0.05)

    def test_connection_is_SO2_and_gauge_covariant(self):
        r = self.report
        self.assertEqual(r["status"], "PASS")
        self.assertLess(r["residuals"]["max_SO2_residual"], 1e-9)
        self.assertLess(r["residuals"]["gauge_conjugacy_residual"], 1e-9)
        self.assertLess(r["residuals"]["gauge_angle_residual_rad"], 1e-9)

    def test_antipodal_cancellation_makes_holonomy_trivial(self):
        r = self.report
        self.assertLess(r["residuals"]["antipodal_normal_residual"], 1e-10)
        self.assertLess(r["residuals"]["paired_link_rotation_residual"], 1e-10)
        self.assertLess(r["residuals"]["half_transport_squared_identity_residual"], 1e-9)
        self.assertLess(r["residuals"]["full_ambient_holonomy_residual"], 1e-9)
        self.assertLess(r["along_gray_path"]["max_abs_holonomy_angle_rad"], 1e-9)

    def test_no_physical_torsion_claim(self):
        r = self.report
        self.assertEqual(r["classification"]["cartan_torsion"], "NOT_COMPUTED")
        self.assertEqual(
            r["classification"]["relation_to_issue_400_phi"],
            "STIEFEL_3x2_PANEL_COFRAME_CANDIDATE_ONLY; NOT_THE_CONTINUOUS_FIBRE_COFRAME_phi(y)",
        )


if __name__ == "__main__":
    unittest.main()
