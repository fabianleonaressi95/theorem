import importlib.util
from pathlib import Path
import unittest, subprocess, sys, json
SCRIPT=Path(__file__).resolve().parents[1]/"scripts/audits/geom_naressi_06ah_spin3_hinge_lift.py"
class Spin3HingeLiftTests(unittest.TestCase):
 def test_geometric_spin_lift_and_cycle_products(self):
  raw=subprocess.check_output([sys.executable,str(SCRIPT)],text=True)
  d=json.loads(raw)
  self.assertEqual(d["face_count"],14)
  self.assertEqual(d["dual_edge_count"],21)
  self.assertLess(d["max_SO3_orthogonality_residual"],1e-9)
  self.assertLess(d["max_Spin_to_SO3_lift_residual"],1e-9)
  self.assertEqual(len(d["cycle_holonomies"]),8)
if __name__=="__main__": unittest.main()
