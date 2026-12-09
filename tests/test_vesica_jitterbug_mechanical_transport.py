"""Regression tests for the HEUREKA M_O hinge-rate extraction audit."""
import unittest

from scripts.audit_vesica_jitterbug_mechanical_transport import audit, audit_sample


class MechanicalTransportTests(unittest.TestCase):
    def test_extracts_24_signed_hinge_rates_and_dap_geometry(self):
        result = audit_sample(0.5)
        self.assertEqual(result["hinge_axis_count"], 24)
        self.assertEqual(len(result["signed_hinge_rates_per_dt"]), 24)
        self.assertEqual(len(result["hinge_rates_signed_per_pseudo_arclength"]), 24)
        self.assertLess(result["max_abs_dap_axis_cosine_minus_one_third"], 2e-8)

    def test_revolute_constraints_and_refinement(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertLess(result["max_joint_point_velocity_mismatch"], 2e-5)
        self.assertLess(result["max_transverse_relative_angular_velocity"], 2e-5)
        self.assertLess(
            result["finite_difference_refinement"]["max_abs_hinge_rate_difference"],
            2e-5,
        )
        self.assertLess(result["max_abs_dap_axis_cosine_minus_one_third"], 2e-8)

    def test_hinge_rates_reconstruct_relative_panel_spin(self):
        result = audit_sample(0.5)
        self.assertEqual(len(result["joint_details"]), 12)
        self.assertLess(result["max_hinge_rate_reconstruction_residual"], 2e-5)
        for item in result["joint_details"]:
            direct = item["relative_panel_angular_velocity_vector_per_pseudo_arclength"]
            from_hinges = item["hinge_rate_reconstruction_vector"]
            self.assertLess(
                sum((a-b)**2 for a,b in zip(direct, from_hinges))**0.5,
                2e-5,
            )
            self.assertEqual(len(item["dap_axes_world"]), 2)
            self.assertEqual(len(item["panel_ids"]), 2)

    def test_ray_axis_comparison_remains_diagnostic(self):
        result = audit_sample(0.5)
        self.assertTrue(all(
            "centroid_ray_vs_mechanical_spin_axis_abs_cosine" in item
            for item in result["joint_details"]
        ))


if __name__ == "__main__":
    unittest.main()
