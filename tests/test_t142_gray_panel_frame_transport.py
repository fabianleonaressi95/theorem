import unittest

from scripts.audit_t142_gray_panel_frame_transport import audit


class T142GrayPanelFrameTransportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit(ds=0.05)

    def test_exact_t142_cycle_sits_inside_eight_panel_contact_cube(self):
        cycle = self.report["T142_cycle"]
        self.assertTrue(cycle["induced_subgraph_is_C6"])
        self.assertEqual(len(cycle["trigram_order"]), 6)
        self.assertEqual(len(cycle["panel_order"]), 6)
        self.assertEqual(len(cycle["omitted_panel_pair"]), 2)
        self.assertTrue(cycle["antipode_XOR7_matches_panel_negation"])

    def test_all_eight_panel_frames_are_continued(self):
        counts = self.report["counts"]
        self.assertEqual(counts["panels"], 8)
        self.assertEqual(counts["panel_frame_samples"], 8 * counts["Gray_path_samples"])
        self.assertGreaterEqual(counts["Gray_path_samples"], 2)
        self.assertEqual(len(self.report["eight_panel_frame_checkpoints"]), 8)

    def test_frames_remain_in_so3_and_panels_remain_rigid(self):
        residuals = self.report["residuals"]
        self.assertLess(residuals["max_SO3_orthogonality_frobenius"], 1e-8)
        self.assertLess(residuals["max_SO3_determinant_error"], 1e-8)
        self.assertLess(residuals["max_rigid_panel_edge_error"], 1e-8)

    def test_gray_parameter_is_not_mislabeled_as_physical_time(self):
        gray = self.report["classification"]
        self.assertEqual(gray["Gray_parameter"], "PSEUDO_ARCLENGTH_NOT_PHYSICAL_TIME")
        self.assertEqual(
            gray["T101_measured_circle_phases_to_Gray_parameter"],
            "OPEN_NOT_INFERRED",
        )
        self.assertEqual(gray["cross_panel_hinge_connection_holonomy"], "NOT_CLAIMED")


if __name__ == "__main__":
    unittest.main()
