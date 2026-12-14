import math
import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.special import erfc

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_fps_kerr_horizon_shift import solve_case


class TestFPSKerrHorizonShift(unittest.TestCase):
    def test_spherical_limit_is_analytic(self):
        for mu in (3.0, 4.0):
            row = solve_case(0.0, mu, 40)
            self.assertAlmostEqual(row["h_pole"], -2.0 * float(erfc(mu)), places=14)
            self.assertEqual(row["h_pole"], row["h_equator"])

    def test_rotating_reference_case(self):
        row = solve_case(0.9, 3.0, 160, tol=1e-8)
        self.assertTrue(math.isfinite(row["h_pole"]))
        self.assertTrue(math.isfinite(row["h_equator"]))
        self.assertAlmostEqual(row["h_pole"], 3.2408508e-3, delta=2e-9)
        self.assertAlmostEqual(row["h_equator"], 1.6255399e-3, delta=2e-9)
        self.assertLess(row["max_rms_residual"], 1.1e-8)
        self.assertLess(row["max_boundary_residual"], 1e-12)


if __name__ == "__main__":
    unittest.main()
