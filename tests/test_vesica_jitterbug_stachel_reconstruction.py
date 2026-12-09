import unittest
import numpy as np

from scripts.audit_vesica_jitterbug_stachel_reconstruction import audit, reconstruct


class StachelAnalyticalReconstructionTests(unittest.TestCase):
    def test_exact_counts_and_face_geometry(self):
        report = reconstruct(0.5)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["counts"]["triangular_face_links"], 8)
        self.assertEqual(report["counts"]["octahedron_edge_DAP_links"], 12)
        self.assertEqual(report["counts"]["revolute_axes"], 24)
        self.assertLess(report["residuals"]["max_face_side_length_error"], 1e-10)
        self.assertLess(report["residuals"]["max_ternary_axis_parallelism_error"], 1e-10)
        self.assertLess(report["residuals"]["max_ternary_axis_spacing_error"], 1e-10)

    def test_binary_axes_intersect_and_have_stachel_angle(self):
        report = reconstruct(0.3819660112501051)
        self.assertEqual(report["status"], "PASS")
        self.assertLess(report["residuals"]["max_binary_axis_angle_error"], 1e-10)
        for joint in report["joints"]:
            p = np.asarray(joint["axes"][0]["point"])
            q = np.asarray(joint["axes"][1]["point"])
            np.testing.assert_allclose(p, q, atol=1e-12)

    def test_geometry_is_constant_across_motion_parameter(self):
        report = audit()
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(len(report["sample_reports"]), 5)
        self.assertTrue(all(x["counts"]["revolute_axes"] == 24
                            for x in report["sample_reports"]))

    def test_epistemic_label_does_not_claim_physical_validation(self):
        self.assertIn("NOT_CAD_OR_PHYSICAL_METROLOGY", reconstruct(0.5)["epistemic_status"])


if __name__ == "__main__":
    unittest.main()
