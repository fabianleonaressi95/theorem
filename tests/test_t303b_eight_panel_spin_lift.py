import unittest

from scripts.audit_t303b_eight_panel_spin_lift import audit, gray_hamilton_cycles


class T303EightPanelSpinLiftTests(unittest.TestCase):
    def test_cube_has_six_undirected_gray_hamilton_cycles(self):
        self.assertEqual(len(gray_hamilton_cycles()), 6)

    def test_full_frame_gray_cycles_have_nontrivial_spin_lift(self):
        report = audit(ds=0.03)
        self.assertEqual(report["status"], "PASS")
        self.assertLess(report["max_SO3_cycle_residual"], 1e-8)
        self.assertLess(report["max_spin_central_residual"], 1e-8)
        self.assertEqual(report["eight_panel_cube_cycle"]["spin_signs_across_all_cycles_and_checkpoints"], [-1])
        self.assertTrue(report["eight_panel_cube_cycle"]["invariant_across_all_six_cycles"])
        self.assertLess(report["max_eight_panel_edge_angle_residual_degrees"], 1e-7)
        self.assertLess(report["max_eight_panel_quaternion_scalar_residual"], 1e-7)

    def test_parity_channel_pi_edges_are_marked_ambiguous(self):
        report = audit(ds=0.03)
        channels = report["two_parity_channels"]
        self.assertEqual(channels["plus_product_ambiguous_cycle_count"], 15)
        self.assertEqual(channels["minus_product_ambiguous_cycle_count"], 15)
        self.assertEqual(channels["plus_product_defined_spin_signs"], [])
        self.assertEqual(channels["minus_product_defined_spin_signs"], [])
        for row in report["checkpoints"]:
            for key in ("right_product_plus", "left_product_minus"):
                for cycle in row["four_panel_channel_cycles"][key]:
                    if cycle["exact_pi_branch_edges"]:
                        self.assertIsNone(cycle["spin_central_sign"])
                        self.assertEqual(cycle["principal_lift_status"], "AMBIGUOUS_PI_EDGE")
                    else:
                        self.assertIsNotNone(cycle["spin_central_sign"])
                        self.assertEqual(cycle["principal_lift_status"], "CANONICAL_PRINCIPAL_LIFT")

    def test_parity_classes_are_not_identified_with_fano_channels(self):
        report = audit(ds=0.03)
        self.assertEqual(
            report["epistemic"]["identification_of_parity_classes_with_Q6_left_right_FANO_channels"],
            "OPEN",
        )

    def test_pi_over_eight_is_not_assumed(self):
        report = audit(ds=0.03)
        self.assertEqual(report["epistemic"]["pi_over_8_panel_increment"], "NOT_ASSUMED_AND_NOT_DERIVED")


if __name__ == "__main__":
    unittest.main()
