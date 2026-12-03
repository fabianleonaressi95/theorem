import unittest
from scripts.audit_vesica_jitterbug_finite_transport import audit, frame_cocycle_audit, integrate_body_poses
class FiniteTransportTests(unittest.TestCase):
 def test_integrates_all_twenty_body_poses(self):
  r=integrate_body_poses(.25,.75,16)
  self.assertEqual(r["body_count"],20)
  self.assertTrue(r["max_orientation_error_rad"]<1e-2)
  self.assertTrue(r["max_origin_error"]<1e-2)
 def test_panel_graph_has_six_square_cycles_and_cocycle_closes(self):
  r=frame_cocycle_audit(.5)
  self.assertEqual(r["panel_count"],8)
  self.assertEqual(r["adjacency_edge_count"],12)
  self.assertEqual(r["simple_four_cycles"],6)
  self.assertLess(r["max_frame_cocycle_loop_error_rad"],1e-9)
 def test_full_audit_passes_with_correct_epistemic_boundary(self):
  r=audit();self.assertEqual(r["status"],"PASS")
  self.assertIn("one-dimensional",r["geometric_obstruction"])
  self.assertIn("NO_NONZERO_CURVATURE",r["epistemic_status"])
if __name__=="__main__":unittest.main()
