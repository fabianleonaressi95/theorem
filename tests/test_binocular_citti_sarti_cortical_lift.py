import unittest
import numpy as np
from scripts.audits.binocular_citti_sarti_cortical_lift import run, retinal_isophote_pose, align_line_angle

class CorticalTextureLiftTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.out=run()
 def test_isophote_pose_finite_and_pi_periodic(self):
  p=np.array([.01,.008,.95]); e=np.array([-.032,0.,0.]); f=np.array([0.,0.,1.])
  pose=retinal_isophote_pose(p,e,f)
  self.assertEqual(pose.shape,(3,))
  self.assertTrue(np.all(np.isfinite(pose)))
  self.assertGreaterEqual(pose[2],0.)
  self.assertLess(pose[2],np.pi)
 def test_line_angle_alignment(self):
  self.assertAlmostEqual(align_line_angle(.02+np.pi,.03),.02+np.pi- np.pi,places=10)
 def test_40_neighbor_edges_and_finite_kernel(self):
  self.assertEqual(len(self.out["edges"]),40)
  for e in self.out["edges"]:
   for k in ("left_cortical_kernel","right_cortical_kernel","panum_endpoint_gate","binocular_edge_score"):
    self.assertTrue(np.isfinite(e[k]))
   self.assertGreaterEqual(e["panum_endpoint_gate"],0.)
   self.assertLessEqual(e["panum_endpoint_gate"],1.)
 def test_kernel_mass(self): self.assertLess(self.out["kernel_diagnostics"]["mass_error"],1e-10)
 def test_eye_swap_invariance(self): self.assertLess(self.out["eye_swap_mean_residual"],1e-12)
if __name__=="__main__": unittest.main()
