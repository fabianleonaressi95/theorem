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
