import unittest

from scripts.audits.q6_vesica_eight_panel_frame_map import (
    audit, panel_index, panel_label,
)


class VesicaEightPanelFrameMapTests(unittest.TestCase):
    def test_sign_triple_label_map_is_bijection(self):
        labels = [panel_label(t) for t in range(8)]
        self.assertEqual(len(set(labels)), 8)
        self.assertEqual([panel_index(x) for x in labels], list(range(8)))

    def test_eight_frames_and_twelve_hinges(self):
        result = audit(0.5)
        self.assertTrue(result["status"].startswith("PASS"))
        self.assertEqual(result["counts"]["panels"], 8)
        self.assertEqual(result["counts"]["binary_DAP_hinges"], 12)
        self.assertEqual(result["counts"]["distinct_panel_pairs"], 12)

    def test_frames_are_right_handed_and_rigid(self):
        result = audit(0.5)
        self.assertLess(result["residuals"]["max_panel_side_length_error"], 1e-9)
        self.assertLess(result["residuals"]["max_frame_orthogonality_error"], 1e-9)

    def test_six_sector_map_is_not_claimed(self):
        result = audit(0.5)
        self.assertEqual(result["six_sector_boundary"]["status"], "OPEN")
        self.assertEqual(result["epistemic_status"]["physical_phase_transport"], "OPEN")

    def test_optional_phase_data_is_preserved_without_equating_angles(self):
        phases = [0.1 * k for k in range(8)]
        result = audit(0.5, phases)
        self.assertEqual([x["phase_rad"] for x in result["phase_label_crosswalk"]], phases)


if __name__ == "__main__":
    unittest.main()
