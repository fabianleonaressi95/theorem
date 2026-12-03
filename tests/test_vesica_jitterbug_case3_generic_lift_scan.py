"""Regression tests for the generic Case-3 graph/incidence screen."""
import unittest
from scripts.audit_vesica_jitterbug_case3_generic_lift_scan import screen


class Case3GenericLiftScreenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = screen()

    def test_generic_graph_points_are_found(self):
        self.assertEqual(self.report["status"], "PASS")
        self.assertGreater(self.report["counts"]["generic_graph_and_incidence_samples"], 0)

    def test_each_generic_sample_preserves_graph_and_incidence_constraints(self):
        for sample in self.report["generic_samples"]:
            self.assertEqual(sample["graph_jacobian_rank"], 7)
            self.assertEqual(sample["panel_plane_matrix_rank"], 24)
            self.assertEqual(sample["panel_plane_matrix_shape"], [24, 44])
            self.assertLess(sample["max_quotient_bar_cosine_residual"], 1e-10)
            self.assertTrue(sample["all_six_quotient_normals_distinct"])

    def test_screen_does_not_claim_a_static_mechanical_lift(self):
        self.assertTrue(all(
            sample["static_panel_metric_feasibility"] == "NOT_TESTED"
            for sample in self.report["samples"]
        ))
        self.assertIn("24 quadratic", self.report["next_gate"])


if __name__ == "__main__":
    unittest.main()
