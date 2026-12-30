import unittest
import numpy as np
from scripts.audits.binocular_citti_sarti_texture_lift import METHODS, run, texture_gradient, isophote_tangent

class TextureInducedLiftTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.result=run()
 def test_texture_gradient_nonzero(self):
  for p in ([0.,0.,.95],[.012,-.01,.95],[.025,.02,.95]):
   self.assertGreater(np.linalg.norm(texture_gradient(np.array(p))),1e-8)
 def test_eye_specific_isophote_is_unit_and_tangent(self):
  p=np.array([.01,.008,.95])
  for eye in (np.array([-.032,0.,0.]),np.array([.032,0.,0.])):
   t=isophote_tangent(p,eye); ray=(p-eye)/np.linalg.norm(p-eye)
   self.assertAlmostEqual(np.linalg.norm(t),1.,12)
   self.assertAlmostEqual(float(np.dot(t,ray)),0.,12)
 def test_25_samples_and_finite_bounded_gates(self):
  self.assertEqual(len(self.result["samples"]),25)
  for sample in self.result["samples"]:
   self.assertEqual(set(sample["methods"]),set(METHODS))
   for vals in sample["methods"].values():
    for value in vals.values(): self.assertTrue(np.isfinite(value))
    self.assertGreaterEqual(vals["combined_gate"],0.)
    self.assertLessEqual(vals["combined_gate"],1.)
 def test_eye_swap_aggregate_identity(self):
  for v in self.result["eye_swap_aggregate_residuals"].values(): self.assertLess(v,1e-12)
 def test_widths_explicitly_illustrative(self):
  g=self.result["geometry"]
  self.assertEqual(g["panum_sigma_arcmin_illustrative"],5.)
  self.assertEqual(g["orientation_sigma_degrees_illustrative"],3.)
if __name__=="__main__": unittest.main()
