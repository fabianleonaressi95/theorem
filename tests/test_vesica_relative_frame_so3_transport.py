"""Regression tests for path-ordered relative-frame integration."""
import unittest

from scripts.audit_vesica_relative_frame_so3_transport import audit


class RelativeFrameSO3TransportTests(unittest.TestCase):
    def test_integrated_relative_frames_match_direct_endpoint_frames(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["sector_count"], 12)
        self.assertLess(
            result["max_fine_integrated_vs_direct_endpoint_frobenius"], 2e-4
        )
        self.assertLess(result["max_coarse_vs_fine_endpoint_frobenius"], 2e-4)

    def test_endpoint_transporters_are_rotations(self):
        result = audit()
        self.assertLess(
            result["endpoint_transporter"]["max_orthogonality_defect"], 2e-10
        )
        self.assertLess(
            result["endpoint_transporter"]["max_abs_determinant_minus_one"],
            2e-10,
        )

    def test_report_does_not_claim_holonomy(self):
        result = audit()
        self.assertIn("NOT_CLOSED_LOOP_HOLONOMY", result["epistemic_status"])
        self.assertIn("open interval", result["holonomy_boundary"])


if __name__ == "__main__":
    unittest.main()
