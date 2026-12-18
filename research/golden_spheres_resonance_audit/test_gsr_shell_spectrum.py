import math
import unittest

from research.golden_spheres_resonance_audit.gsr_shell_spectrum import (
    PHI,
    audit,
    hierarchy,
    shell_l0_fourier,
    spectral_rows,
)


class TestGSRShellSpectrum(unittest.TestCase):
    def test_ten_shells_require_eleven_radii(self):
        rows = hierarchy(1.0, 10)
        self.assertEqual(len(rows), 10)
        self.assertAlmostEqual(float(rows[-1]["inner_radius"]), PHI ** -10)
        self.assertAlmostEqual(
            float(rows[0]["thickness"]) / float(rows[0]["outer_radius"]),
            PHI ** -2,
        )

    def test_volume_telescopes(self):
        report = audit(1.0, 10)
        check = report["volume_sum_check"]
        self.assertLess(check["absolute_residual"], 1e-12)
        self.assertAlmostEqual(
            check["sum_of_shell_volumes"],
            check["telescoped_formula"],
            places=12,
        )

    def test_all_fixed_mode_families_scale_by_phi(self):
        rows = spectral_rows(1.0, 10)
        for previous, current in zip(rows, rows[1:]):
            for key in (
                "k_surface_l1",
                "k_ball_l0_q1",
                "k_shell_l0_q1",
            ):
                self.assertAlmostEqual(
                    current[key] / previous[key], PHI, places=12
                )

    def test_shell_fundamental_differs_from_ball_by_phi_squared(self):
        row = spectral_rows(1.0, 1)[0]
        self.assertAlmostEqual(
            row["k_shell_l0_q1"] / row["k_ball_l0_q1"],
            PHI**2,
            places=12,
        )

    def test_surface_ball_shell_degeneracies_are_not_interchangeable(self):
        row = spectral_rows(1.0, 1)[0]
        self.assertEqual(row["surface_l1_degeneracy"], 3)
        self.assertEqual(row["ball_l0_q1_degeneracy"], 1)
        self.assertEqual(row["shell_l0_q1_degeneracy"], 1)

    def test_invalid_hierarchy_rejected(self):
        with self.assertRaises(ValueError):
            hierarchy(0.0, 10)
        with self.assertRaises(ValueError):
            hierarchy(1.0, 0)

    def test_shell_fourier_zero_and_resonant_limits_are_finite(self):
        a, R = 1.0 / PHI, 1.0
        d = R - a
        p = math.pi / d
        f0 = shell_l0_fourier(0.0, a, R)
        fp = shell_l0_fourier(p, a, R)
        self.assertTrue(math.isfinite(f0))
        self.assertTrue(math.isfinite(fp))
        prefactor = math.sqrt(8.0 * math.pi / d)
        self.assertAlmostEqual(f0, prefactor * (R + a) / p, places=12)
        self.assertAlmostEqual(
            fp,
            prefactor * d * math.cos(p * a) / (2.0 * p),
            places=12,
        )

    def test_shell_fourier_resonant_limit_matches_nearby_values(self):
        a, R = 1.0 / PHI, 1.0
        p = math.pi / (R - a)
        limit = shell_l0_fourier(p, a, R)
        left = shell_l0_fourier(p - 1e-5, a, R)
        right = shell_l0_fourier(p + 1e-5, a, R)
        self.assertLess(abs(left - limit), 1e-4)
        self.assertLess(abs(right - limit), 1e-4)


if __name__ == "__main__":
    unittest.main()
