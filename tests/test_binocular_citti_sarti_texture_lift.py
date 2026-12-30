import unittest
import numpy as np
from scripts.audits.binocular_citti_sarti_texture_lift import METHODS, run, texture_gradient, texture_isophote_tangent

class TextureInducedLiftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.result=run()
    def test_texture_gradient_is_nonzero_on_patch(self):
        for p in ([0.0,0.0,0.95],[0.012,-0.01,0.95],[0.025,0.02,0.95]):
            self.assertGreater(np.linalg.norm(texture_gradient(np.array(p))),1e-8)
    def test_eye_specific_isophote_lifts_are_unit_and_tangent(self):
        p=np.array([0.01,0.008,0.95])
        for eye in (np.array([-0.032,0.,0.]),np.array([0.032,0.,0.])):
            t=texture_isophote_tangent(p,eye); ray=(p-eye)/np.linalg.norm(p-eye)
            self.assertAlmostEqual(np.linalg.norm(t),1.0,12)
            self.assertAlmostEqual(float(np.dot(t,ray)),0.0,12)
    def test_patch_has_25_finite_samples_and_three_methods(self):
        self.assertEqual(len(self.result["samples"]),25)
        for sample in self.result["samples"]:
            self.assertEqual(set(sample["methods"]),set(METHODS))
            for values in sample["methods"].values():
                for v in values.values(): self.assertTrue(np.isfinite(v))
                self.assertGreaterEqual(values["combined_gate"],0.0)
                self.assertLessEqual(values["combined_gate"],1.0)
    def test_eye_swap_aggregate_identity(self):
        for residual in self.result["eye_swap_aggregate_residuals"].values():
            self.assertLess(residual,1e-12)
    def test_widths_are_explicitly_illustrative(self):
        self.assertEqual(self.result["geometry"]["panum_sigma_arcmin_illustrative"],5.0)
        self.assertEqual(self.result["geometry"]["orientation_sigma_degrees_illustrative"],3.0)

if __name__=="__main__": unittest.main()
