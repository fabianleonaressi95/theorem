import unittest
from scripts.audit_vesica_jitterbug_case3_spherical_graph import NODES,cube_edges,quotient_graph,audit
class Case3SphericalGraphTests(unittest.TestCase):
 def test_cube_graph_counts(self):
  self.assertEqual(len(NODES),8); self.assertEqual(len(cube_edges()),12)
 def test_case3_quotient_counts(self):
  v,e=quotient_graph(); self.assertEqual(len(v),6); self.assertEqual(len(e),7)
 def test_generic_graph_mobility(self):
  r=audit(samples=12); self.assertEqual(r["status"],"PASS")
  self.assertEqual(r["generic_rank"],7); self.assertEqual(r["generic_nullity_including_rotations"],5)
  self.assertEqual(r["generic_internal_graph_mobility"],2); self.assertEqual(r["mechanical_lift_status"],"OPEN_NOT_TESTED")
if __name__=="__main__": unittest.main()
