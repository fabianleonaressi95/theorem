import unittest

import numpy as np

from scripts.build_vesica_heureka_rigid_reference import (
    ALPHA,
    COS_ALPHA,
    build_reference,
)


class HeurekaRigidReferenceGeometryTests(unittest.TestCase):
    def setUp(self):
        self.model = build_reference(0.5)
        self.bodies = {b["body_id"]: b for b in self.model["bodies"]}
        self.joints = self.model["joints"]

    def test_exact_body_and_joint_counts(self):
        self.assertEqual(self.model["body_count"], 20)
        self.assertEqual(self.model["panel_count"], 8)
        self.assertEqual(self.model["dap_count"], 12)
        self.assertEqual(self.model["joint_count"], 24)

    def test_each_panel_is_a_unit_equilateral_triangle(self):
        for body in self.model["bodies"]:
            if body["kind"] != "triangular_panel":
                continue
            vertices = np.asarray(body["local_vertices"])
            lengths = [
                np.linalg.norm(vertices[(i + 1) % 3] - vertices[i])
                for i in range(3)
            ]
            np.testing.assert_allclose(lengths, 1.0, atol=1e-12)

    def test_each_joint_has_coincident_pivots_and_aligned_axes(self):
        for joint in self.joints:
            dap = self.bodies[joint["dap_body"]]
            panel = self.bodies[joint["panel_body"]]
            Rd, td = np.asarray(dap["rotation"]), np.asarray(dap["translation"])
            Rp, tp = np.asarray(panel["rotation"]), np.asarray(panel["translation"])
            pd = Rd @ np.asarray(joint["local_pivot_dap"]) + td
            pp = Rp @ np.asarray(joint["local_pivot_panel"]) + tp
            ad = Rd @ np.asarray(joint["local_axis_dap"])
            ap = Rp @ np.asarray(joint["local_axis_panel"])
            self.assertLess(np.linalg.norm(pd - pp), 1e-10)
            self.assertLess(np.linalg.norm(np.cross(ad, ap)), 1e-10)

    def test_each_dap_has_two_intersecting_axes_at_the_correct_angle(self):
        for dap in self.model["daps"]:
            axes = np.asarray(dap["world_axes"])
            self.assertLess(abs(np.linalg.norm(np.cross(axes[0], axes[1])) - np.sin(ALPHA)), 1e-10)
            self.assertAlmostEqual(float(axes[0] @ axes[1]), COS_ALPHA, places=12)
            self.assertAlmostEqual(dap["axis_dot"], COS_ALPHA, places=12)

    def test_all_shared_edge_vertices_match(self):
        self.assertTrue(self.model["checks"]["all_shared_pivots_coincide"])
        self.assertTrue(all(self.model["checks"].values()))

    def test_non_midpoint_parameters_preserve_rigid_panel_side_lengths(self):
        for t in (0.23, 0.37, 0.71):
            model = build_reference(t)
            for body in model["bodies"]:
                if body["kind"] == "triangular_panel":
                    vertices = np.asarray(body["local_vertices"])
                    lengths = [
                        np.linalg.norm(vertices[(i + 1) % 3] - vertices[i])
                        for i in range(3)
                    ]
                    np.testing.assert_allclose(lengths, 1.0, atol=1e-10)


if __name__ == "__main__":
    unittest.main()
