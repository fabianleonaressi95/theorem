import math
import unittest

from research.fibonacci_radial_crowns.fibonacci_radial_operator import (
    PHI, audit, build_operator, fibonacci_radii, generalized_eigenvalues,
)


class FibonacciRadialCrownsTests(unittest.TestCase):
    def test_shifted_fibonacci_boundaries_and_thicknesses(self):
        radii = fibonacci_radii(8)
        self.assertEqual(radii, [0.0, 1.0, 2.0, 3.0, 5.0, 8.0, 13.0, 21.0, 34.0])
        self.assertEqual(
            [radii[i + 1] - radii[i] for i in range(8)],
            [1.0, 1.0, 1.0, 2.0, 3.0, 5.0, 8.0, 13.0],
        )

    def test_invalid_geometry_is_rejected(self):
        for count, scale in [(0, 1.0), (3, 0.0), (3, float("inf"))]:
            with self.assertRaises(ValueError):
                fibonacci_radii(count, scale)

    def test_volumes_are_positive_and_telescope(self):
        op = build_operator(8, 1.7)
        self.assertTrue(all(v > 0 for v in op["volumes"]))
        expected = 4 * math.pi * op["radii"][-1] ** 3 / 3
        self.assertAlmostEqual(sum(op["volumes"]), expected, places=9)

    def test_conductances_are_positive(self):
        values = build_operator(8)["conductances"]
        self.assertEqual(len(values), 7)
        self.assertTrue(all(c > 0 and math.isfinite(c) for c in values))

    def test_stiffness_is_symmetric_with_zero_row_sums(self):
        k = build_operator(7)["stiffness"]
        for i in range(7):
            self.assertAlmostEqual(sum(k[i]), 0.0, places=11)
            for j in range(7):
                self.assertAlmostEqual(k[i][j], k[j][i], places=12)

    def test_spectrum_has_one_zero_and_positive_remaining_modes(self):
        values = generalized_eigenvalues(build_operator(8))
        self.assertEqual(len(values), 8)
        self.assertAlmostEqual(values[0], 0.0, places=9)
        self.assertTrue(all(value > 0 for value in values[1:]))

    def test_spectral_scaling_is_inverse_length_squared(self):
        base = generalized_eigenvalues(build_operator(6, 1.0))
        scaled = generalized_eigenvalues(build_operator(6, 2.5))
        for x, y in zip(base, scaled):
            self.assertAlmostEqual(y, x / 6.25, delta=1e-9)

    def test_fibonacci_ratio_converges_to_phi(self):
        radii = fibonacci_radii(18)
        ratios = [radii[i + 1] / radii[i] for i in range(1, len(radii) - 1)]
        self.assertLess(abs(ratios[-1] - PHI), 1e-6)

    def test_audit_marks_finite_ratios_as_nonexact(self):
        report = audit(8)
        self.assertIn("not all phi", report["limiting_statement"])
        self.assertIn("NUMERIC_FINITE_SPECTRUM", report["status"])


if __name__ == "__main__":
    unittest.main()
