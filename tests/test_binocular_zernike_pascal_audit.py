import unittest
import numpy as np
from scripts.audits.binocular_zernike_pascal_audit import (
    conic_points, project_point, pascal_residual, fit_conic_residual,
    unit, horopter_circle, run
)


class BinocularZernikePascalAuditTests(unittest.TestCase):
    def test_epipolar_incidence(self):
        left, right = np.array([-0.032, 0.0, 0.0]), np.array([0.032, 0.0, 0.0])
        for point in conic_points(center=(0.0, 0.0, 1.25), radius=0.12):
            residual = abs(np.dot(right-left, np.cross(unit(point-left), unit(point-right))))
            self.assertLess(residual, 1e-12)

    def test_central_projection_preserves_conic_and_pascal(self):
        fixation = np.array([0.0, 0.0, 1.0])
        for center in (np.array([-0.032, 0.0, 0.0]), np.array([0.032, 0.0, 0.0])):
            image = np.array([project_point(p, center, fixation)[0]
                              for p in conic_points(center=(0.0, 0.0, 1.25), radius=0.12)])
            self.assertLess(fit_conic_residual(image), 1e-12)
            self.assertLess(pascal_residual(image), 1e-10)

    def test_vieth_muller_circle(self):
        horopter_circle(a=0.032, fixation_z=1.0)
        c = (1.0-0.032**2)/2.0
        radius = np.sqrt(0.032**2+c**2)
        for p in (np.array([-0.032, 0.0]), np.array([0.032, 0.0]), np.array([0.0, 1.0])):
            self.assertAlmostEqual(np.linalg.norm(p-np.array([0.0, c])), radius, places=12)

    def test_optical_psf_finite(self):
        metrics = run()["optical_psf"]
        for eye in ("L", "R"):
            self.assertTrue(np.isfinite(metrics[eye]["strehl_ratio"]))
            self.assertGreater(metrics[eye]["strehl_ratio"], 0.0)
            self.assertLessEqual(metrics[eye]["strehl_ratio"], 1.0+1e-12)


if __name__ == "__main__":
    unittest.main()
