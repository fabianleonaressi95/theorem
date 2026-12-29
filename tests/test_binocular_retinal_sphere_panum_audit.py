import math
import unittest
import numpy as np
from scripts.audits.binocular_retinal_sphere_panum_audit import (
    eye_frame, visual_direction, stereographic_south_chart, gnomonic_chart,
    vieth_muller_circle, binocular_disparity, panum_weight, run
)


class BinocularRetinalSpherePanumTests(unittest.TestCase):
    def test_direction_is_unit(self):
        d = visual_direction([0.1, 0.0, 1.0], [-0.032, 0.0, 0.0])
        self.assertAlmostEqual(float(np.linalg.norm(d)), 1.0, places=14)

    def test_spherical_charts_are_finite(self):
        d = visual_direction([0.1, 0.0, 1.0], [-0.032, 0.0, 0.0])
        self.assertTrue(np.all(np.isfinite(stereographic_south_chart(d))))
        frame = eye_frame([-0.032, 0.0, 0.0], [0.0, 0.0, 1.0])
        self.assertTrue(np.all(np.isfinite(gnomonic_chart(d, frame))))

    def test_ideal_horopter_has_zero_disparity(self):
        a, f = 0.032, 1.0
        left, right = [-a, 0.0, 0.0], [a, 0.0, 0.0]
        fixation = [0.0, 0.0, f]
        residuals = [abs(binocular_disparity(p, left, right, fixation))
                     for p in vieth_muller_circle(a, f) if p[2] >= 0.0]
        self.assertLess(max(residuals), 1e-12)

    def test_panum_kernel_is_bounded_and_monotone(self):
        sigma = math.radians(5.0/60.0)
        vals = [panum_weight(x, sigma) for x in (0.0, sigma, 2*sigma)]
        self.assertAlmostEqual(vals[0], 1.0)
        self.assertGreater(vals[1], vals[2])
        self.assertGreaterEqual(vals[2], 0.0)

    def test_invalid_sigma_rejected(self):
        with self.assertRaises(ValueError):
            panum_weight(0.0, 0.0)

    def test_run_has_explicit_scope(self):
        self.assertIn("parameterized Panum", run()["scope"])


if __name__ == "__main__":
    unittest.main()
