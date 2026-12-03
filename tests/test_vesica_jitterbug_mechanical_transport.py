import unittest
from scripts.audit_vesica_jitterbug_mechanical_transport import audit,audit_sample
class MechanicalTransportTests(unittest.TestCase):
 def test_24_hinge_rates(self):
  r=audit_sample(.5); self.assertEqual(r["hinge_axis_count"],24); self.assertEqual(len(r["signed_hinge_rates_per_dt"]),24)
 def test_constraints_and_refinement(self):
  r=audit(); self.assertEqual(r["status"],"PASS")
  self.assertLess(r["max_joint_point_velocity_mismatch"],2e-5)
  self.assertLess(r["max_transverse_relative_angular_velocity"],2e-5)
  self.assertLess(r["finite_difference_refinement"]["max_abs_hinge_rate_difference"],2e-5)
 def test_ray_comparison_is_diagnostic(self):
  r=audit_sample(.5); self.assertEqual(len(r["joint_details"]),12)
  self.assertTrue(all("centroid_ray_vs_mechanical_spin_axis_abs_cosine" in x for x in r["joint_details"]))
if __name__=="__main__":unittest.main()

from scripts.audit_vesica_jitterbug_mechanical_transport import audit, audit_sample


class HeurekaMechanicalTransportTests(unittest.TestCase):
    def test_extracts_24_signed_hinge_rates(self):
        result = audit_sample(0.5)
        self.assertEqual(result["hinge_axis_count"], 24)
        self.assertEqual(len(result["hinge_rates_signed_per_pseudo_arclength"]), 24)

    def test_revolute_constraints_hold_for_tangent(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertLess(result["residuals"]["max_joint_point_velocity_mismatch"], 2e-5)
        self.assertLess(result["residuals"]["max_transverse_relative_angular_velocity"], 2e-5)

    def test_hinge_rates_are_stable_under_step_refinement(self):
        result = audit()
        self.assertLess(result["finite_difference_refinement"]["max_abs_hinge_rate_difference"], 2e-5)

    def test_ray_axis_comparison_is_reported_without_identification_claim(self):
        result = audit_sample(0.5)
        self.assertEqual(len(result["joint_details"]), 12)
        self.assertTrue(all(
            "centroid_ray_vs_mechanical_spin_axis_abs_cosine" in x
            for x in result["joint_details"]
        ))


if __name__ == "__main__":
    unittest.main()
