import unittest

from scripts.audit_t303b_eight_panel_spin_lift import audit, gray_hamilton_cycles


class T303EightPanelSpinLiftTests(unittest.TestCase):
    def test_cube_has_six_undirected_gray_hamilton_cycles(self):
        self.assertEqual(len(gray_hamilton_cycles()), 6)

    def test_full_frame_spin_lifts_are_central(self):
        report = audit(ds=0.03)
        self.assertEqual(report["status"], "PASS")
        self.assertLess(report["max_SO3_cycle_residual"], 1e-8)
        self.assertLess(report["max_spin_central_residual"], 1e-8)

    def test_reports_both_parity_channels_without_identifying_them_with_fano(self):
        report = audit(ds=0.03)
        self.assertIn("plus_product_channel_spin_signs", report["two_parity_channels"])
        self.assertIn("minus_product_channel_spin_signs", report["two_parity_channels"])
        self.assertEqual(
            report["epistemic"]["identification_of_parity_classes_with_Q6_left_right_FANO_channels"],
            "OPEN",
        )

    def test_pi_over_eight_is_not_assumed(self):
        report = audit(ds=0.03)
        self.assertEqual(report["epistemic"]["pi_over_8_panel_increment"], "NOT_ASSUMED_AND_NOT_DERIVED")


if __name__ == "__main__":
    unittest.main()
