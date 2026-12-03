import unittest
import numpy as np

from scripts.audit_vesica_jitterbug_stachel_mt_reconstruction import audit, landmark_vertex_sets, reconstruct


class StachelTetrahedralBranchTests(unittest.TestCase):
    def test_interior_geometry_has_eight_panels_twelve_joints(self):
        report = reconstruct(1.0 / 3.0)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["counts"]["triangular_panels"], 8)
        self.assertEqual(report["counts"]["DAP_joints"], 12)
        self.assertEqual(report["counts"]["revolute_axes"], 24)
        self.assertEqual(report["counts"]["distinct_shared_vertices"], 12)
        self.assertEqual(report["counts"]["tetrahedron_edges"], 6)

    def test_all_panels_are_unit_equilateral_triangles(self):
        for lam in (0.1, 0.2, 1.0 / 3.0, 0.4, 0.49):
            report = reconstruct(lam)
            self.assertEqual(report["status"], "PASS")
            self.assertLess(report["residuals"]["max_panel_side_length_error"], 1e-10)

    def test_alternating_normals_give_stachel_dap_angle(self):
        report = reconstruct(1.0 / 3.0)
        expected = np.arccos(1.0 / 3.0)
        self.assertLess(
            abs(report["predicted_geometry"]["oriented_DAP_axis_angle_rad"] - expected),
            1e-12,
        )
        for joint in report["joints"]:
            self.assertAlmostEqual(joint["oriented_axis_angle_rad"], expected, places=10)
            np.testing.assert_allclose(
                joint["axes"][0]["point"], joint["axes"][1]["point"], atol=1e-12
            )

    def test_stachel_landmark_parameter_values(self):
        # r=lambda:(1-lambda); r=1:2 occurs at lambda=1/3.
        report = reconstruct(1.0 / 3.0)
        self.assertEqual(report["parameter"]["edge_division_ratio"], "0.333333333333:0.666666666667")
        self.assertIn("truncated-tetrahedron", report["landmarks"]["lambda_equals_one_third"])
        # The two complementary panels coincide at the octahedral endpoint.
        self.assertRaises(ValueError, reconstruct, 0.5)

    def test_sampled_branch_audit(self):
        report = audit()
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(len(report["sample_reports"]), 5)

    def test_three_landmark_vertex_multiplicities(self):
        landmarks = landmark_vertex_sets()
        self.assertEqual(landmarks["tetrahedron"]["unique_vertex_count"], 4)
        self.assertEqual(landmarks["tetrahedron"]["multiplicity_set"], [6])
        self.assertEqual(landmarks["truncated_tetrahedron"]["unique_vertex_count"], 12)
        self.assertEqual(landmarks["truncated_tetrahedron"]["multiplicity_set"], [2])
        self.assertEqual(landmarks["octahedron"]["unique_vertex_count"], 6)
        self.assertEqual(landmarks["octahedron"]["multiplicity_set"], [4])

    def test_epistemic_label_excludes_physical_validation(self):
        self.assertIn("NOT_CAD_OR_PHYSICAL_METROLOGY", reconstruct(1.0 / 3.0)["epistemic_status"])


if __name__ == "__main__":
    unittest.main()
