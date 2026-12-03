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
        self.assertLess(r["residuals"]["max_SO2"], 1e-9)
        self.assertLess(r["residuals"]["max_gauge_conjugacy"], 1e-9)
        self.assertLess(r["residuals"]["max_gauge_angle"], 1e-9)

    def test_holonomy_equals_spherical_area(self):
        r = self.report
        self.assertLess(r["residuals"]["max_area_holonomy"], 1e-8)
        self.assertLess(r["initial_configuration"]["absolute_angle_error_rad"], 1e-8)
        self.assertAlmostEqual(
            abs(r["initial_configuration"]["holonomy_angle_deg"]),
            120.0,
            places=7,
        )

    def test_no_physical_torsion_claim(self):
        r = self.report
        self.assertEqual(
            r["classification"]["cartan_torsion"],
            "NOT_COMPUTED; A RANK-TWO CONNECTION/HOLONOMY DOES NOT BY ITSELF DEFINE T=dE+omega^E",
        )
        self.assertEqual(
            r["classification"]["relation_to_issue_400_phi"],
            "STIEFEL_3x2_PANEL_COFRAME_CANDIDATE_ONLY; NOT_THE_CONTINUOUS_FIBRE_COFRAME_phi(y)",
        )


if __name__ == "__main__":
    unittest.main()
