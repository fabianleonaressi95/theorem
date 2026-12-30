import unittest
import numpy as np
from scripts.audits.binocular_zernike_continuous_conic_audit import (
    conic_points, psf, pascal_residual_xy, conic_fit_residual, run
)


class ContinuousConicZernikeTests(unittest.TestCase):
    def test_psf_normalized(self):
        k=psf({(2,0):0.03})
        self.assertTrue(np.all(k>=0))
        self.assertAlmostEqual(float(k.sum()),1.0,places=12)

    def test_exact_conic_points_have_small_pascal_residual(self):
        c=conic_points(6)
        xy=np.column_stack((c[:,0],c[:,1]))
        self.assertLess(pascal_residual_xy(xy),1e-10)

    def test_exact_conic_fit(self):
        c=conic_points(40)
        self.assertLess(conic_fit_residual(c[:,:2]),1e-12)

    def test_run_reports_all_optical_regimes(self):
        r=run()["results"]
        self.assertEqual(set(r),{"ideal","constant","field_varying"})
        for v in r.values():
            self.assertTrue(np.isfinite(v["pascal_residual"]))
            self.assertTrue(np.isfinite(v["landmark_rms_error_px"]))


if __name__=="__main__": unittest.main()
