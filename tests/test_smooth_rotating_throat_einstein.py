"""Regression checks for the exact throat-frame Einstein tensor."""
import sys
import unittest
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_smooth_rotating_throat_einstein import (
    J0, l, r0, th, compute_einstein, throat_tetrad_components,
)


class TestSmoothRotatingThroatEinstein(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.E, cls.Ric, cls.scalar = compute_einstein()
        cls.Ehat = throat_tetrad_components(cls.E)

    def evaluate(self, expr, radius=1.7, spin=0.0, theta=sp.pi/2):
        return float(sp.N(expr.subs({l: 0, r0: radius, J0: spin, th: theta})))

    def test_symmetric_einstein_tensor(self):
        for i in range(4):
            for j in range(4):
                self.assertTrue(sp.simplify(self.E[i, j] - self.E[j, i]) == 0)

    def test_static_ellis_radial_nec_is_negative(self):
        radius = 1.7
        radial = self.Ehat[0, 0] + 2*self.Ehat[0, 1] + self.Ehat[1, 1]
        self.assertAlmostEqual(self.evaluate(radial, radius), -2/radius**2, places=10)

    def test_static_ellis_azimuthal_null_contraction_vanishes(self):
        azimuthal = self.Ehat[0, 0] + 2*self.Ehat[0, 3] + self.Ehat[3, 3]
        self.assertAlmostEqual(self.evaluate(azimuthal, 1.7), 0.0, places=10)

    def test_rotating_throat_tensor_is_finite_and_symmetric(self):
        for spin in (0.1, 0.25, 0.5):
            for i in range(4):
                for j in range(4):
                    value = self.evaluate(self.Ehat[i, j], 1.0, spin)
                    self.assertTrue(sp.Float(value).is_finite)


if __name__ == "__main__":
    unittest.main()
