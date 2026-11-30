import unittest

import numpy as np

from audits.jitterbug_panel_frames import (
    audit_panel_frame_field, panel_frame, panel_incidence,
)


class JitterbugPanelFrameTests(unittest.TestCase):
    def test_panel_frame_is_right_handed_and_orthonormal(self):
        points = np.array([
            [0.0, 0.0, 0.0],
            [1.0, 0.0, 0.0],
            [0.5, np.sqrt(3.0) / 2.0, 0.0],
        ])
        center, R = panel_frame(points)
        self.assertTrue(np.allclose(center, points.mean(axis=0)))
        self.assertTrue(np.allclose(R.T @ R, np.eye(3), atol=1e-14))
        self.assertAlmostEqual(np.linalg.det(R), 1.0, places=14)

    def test_degenerate_panel_is_rejected(self):
        with self.assertRaises(ValueError):
            panel_frame(np.array([[0., 0., 0.], [1., 0., 0.], [2., 0., 0.]]))

    def test_canonical_panel_incidence_counts(self):
        data = panel_incidence()
        self.assertEqual(data["n_vertices"], 12)
        self.assertEqual(data["n_panels"], 8)
        self.assertEqual(data["panel_vertex_incidences"], 24)
        self.assertTrue(all(len(v) == 3 for v in data["panel_vertices"].values()))
        self.assertEqual(set(data["vertex_panels"]), set(range(12)))

    def test_all_eight_panel_frames_remain_rigid_and_in_so3(self):
        report = audit_panel_frame_field(ds=0.03)
        self.assertEqual(report["counts"]["panels"], 8)
        self.assertEqual(report["counts"]["vertices"], 12)
        self.assertEqual(report["counts"]["struts"], 24)
        self.assertLess(report["residuals"]["max_panel_orthogonality"], 1e-10)
        self.assertLess(report["residuals"]["max_panel_determinant_error"], 1e-10)
        self.assertLess(report["residuals"]["max_panel_edge_length_error"], 1e-9)
        self.assertEqual(
            report["classification"]["Vesica_to_panel_phase_map"],
            "OPEN; no 6-to-8 bijection assumed",
        )


if __name__ == "__main__":
    unittest.main()
