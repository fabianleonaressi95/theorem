import math
import unittest

import numpy as np

from scripts.audits.t263_gray_frame_transport import audit, _snapshot, _cube_face_cycles


class T263GrayFrameTransportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()
        cls.snap = _snapshot(0.5)

    def test_status_and_counts(self):
        self.assertEqual(self.result["status"], "PASS_NUMERIC_FRAME_TRANSPORT")
        self.assertEqual(self.result["counts"],
                         {"panels": 8, "hinges": 12, "cube_face_cycles": 6})

    def test_frames_rigid_and_oriented(self):
        self.assertLess(self.result["residuals"]["max_frame_orthonormality_error"], 1e-9)
        self.assertLess(self.result["residuals"]["max_frame_determinant_error"], 1e-9)
        for F in self.snap["frames"].values():
            R = F[:3, :3]
            self.assertLess(np.max(np.abs(R.T @ R - np.eye(3))), 1e-9)
            self.assertAlmostEqual(float(np.linalg.det(R)), 1.0, places=9)

    def test_hinge_graph_is_cube_Q3(self):
        for h in self.snap["hinges"]:
            a, b = h["pair"]
            diff = sum(1 for x, y in zip(a, b) if x != y)
            self.assertEqual(diff, 1)
        cycles = _cube_face_cycles(self.snap["labels"])
        self.assertEqual(len(cycles), 6)
        self.assertTrue(all(len(c["panels"]) == 4 for c in cycles))

    def test_frame_field_is_continuous_in_t(self):
        r = self.result["residuals"]
        self.assertTrue(math.isfinite(r["max_frame_lipschitz_per_dt"]))
        self.assertTrue(math.isfinite(r["max_hinge_transform_lipschitz_per_dt"]))
        self.assertLess(r["max_frame_lipschitz_per_dt"], 10.0)
        self.assertLess(r["max_hinge_transform_lipschitz_per_dt"], 20.0)

    def test_joint_axis_angle_invariant(self):
        self.assertTrue(self.result["invariants"]["panel_axis_angle_is_arccos_1_3"])
        self.assertAlmostEqual(self.result["invariants"]["panel_axis_angle_rad"],
                               math.acos(1.0 / 3.0), places=12)

    def test_defect_field_candidate_charge(self):
        d = self.result["defect_field_candidates"]
        self.assertEqual(d["coordination_values"], [2])
        self.assertAlmostEqual(d["total_frank_charge_sr_mean"], 16.0 * math.pi, places=9)
        self.assertAlmostEqual(d["max_abs_joint_defect_sr"], 4.0 * math.pi / 3.0, places=9)
        self.assertEqual(self.result["epistemic_status"]["burgers_dislocation_vector"], "OPEN")
        self.assertEqual(self.result["epistemic_status"]["six_sector_to_eight_panel_map"], "OPEN")


if __name__ == "__main__":
    unittest.main()
