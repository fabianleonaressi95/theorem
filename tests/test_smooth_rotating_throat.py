import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_smooth_rotating_throat import fields


class TestSmoothRotatingThroat(unittest.TestCase):
    def test_throat_is_regular_and_minimal(self):
        r, rp, rpp, omega, omegap, g = fields(0.0, np.pi/3, 1.0, 0.1)
        self.assertAlmostEqual(r, 1.0)
        self.assertAlmostEqual(rp, 0.0)
        self.assertAlmostEqual(rpp, 1.0)
        self.assertAlmostEqual(omega, 0.0)
        self.assertAlmostEqual(omegap, 0.2)
        self.assertAlmostEqual(np.linalg.det(g), -np.sin(np.pi/3)**2)

    def test_parity_and_asymptotic_falloff(self):
        r0, J0, theta = 1.0, 0.1, np.pi/2
        for l in (0.2, 1.0, 3.0, 10.0):
            *_, gp = fields(l, theta, r0, J0)
            *_, gm = fields(-l, theta, r0, J0)
            self.assertAlmostEqual(gp[0,0], gm[0,0], places=13)
            self.assertAlmostEqual(gp[0,3], -gm[0,3], places=13)
            self.assertAlmostEqual(gp[1,1], gm[1,1], places=13)
        l = 1000.0
        *_, g = fields(l, theta, r0, J0)
        self.assertAlmostEqual(g[0,3]*l/(-2*J0), 1.0, places=5)

    def test_lorentzian_signature_and_radial_inverse(self):
        for l in np.linspace(-10, 10, 41):
            for theta in np.linspace(0.1, np.pi-0.1, 9):
                *_, g = fields(l, theta, 1.0, 0.5)
                eig = np.linalg.eigvalsh(g)
                self.assertEqual(np.count_nonzero(eig < 0), 1)
                self.assertAlmostEqual(np.linalg.inv(g)[1,1], 1.0)


if __name__ == "__main__":
    unittest.main()
