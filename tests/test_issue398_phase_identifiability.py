"""Regression witness for the phase-to-Gray identifiability boundary.

The proof is in research/issue_398/phase_to_gray_identifiability_and_calibration_protocol.md.
This test is illustrative numerical verification of the perturbation construction,
not a formal proof assistant certificate.
"""
import unittest


def witness(samples, c=1e-4, steps=10000):
    def p(x):
        out = 1.0
        for a in samples:
            out *= (x - a) ** 2
        return out

    def f(x):
        return x

    def g(x):
        return x + c * p(x)

    values_f = [f(x) for x in samples]
    values_g = [g(x) for x in samples]
    # Use cell midpoints, not interpolation nodes. For dense samples the
    # product polynomial is extremely small, so c must compensate for
    # floating-point subtraction while keeping g increasing.
    grid = [(i + 0.5) / steps for i in range(steps)]
    increments = [g(grid[i + 1]) - g(grid[i]) for i in range(steps - 1)]
    separation = max(abs(f(x) - g(x)) for x in grid)
    return values_f, values_g, min(increments), separation


class PhaseCalibrationIdentifiabilityTests(unittest.TestCase):
    def test_distinct_monotone_interpolants_match_all_finite_samples(self):
        samples = [0.0, 0.2, 0.5, 0.75, 1.0]
        vf, vg, min_increment, separation = witness(samples)
        self.assertEqual(vf, vg)
        self.assertGreater(min_increment, 0.0)
        self.assertGreater(separation, 0.0)

    def test_more_samples_still_leave_unrestricted_smooth_ambiguity(self):
        samples = [i / 20 for i in range(21)]
        # The perturbation polynomial is tiny at this sample density.
        # This scale keeps the numerical witness distinguishable from f(x)=x
        # while its sampled increments remain strictly positive.
        vf, vg, min_increment, separation = witness(samples, c=1e10)
        self.assertEqual(vf, vg)
        self.assertGreater(min_increment, 0.0)
        self.assertGreater(separation, 0.0)

    def test_static_labels_cannot_be_used_as_mechanical_time(self):
        # The repository's calibration protocol deliberately keeps these
        # quantities distinct until synchronized observations are supplied.
        with open(
            "research/issue_398/phase_to_gray_identifiability_and_calibration_protocol.md",
            encoding="utf-8",
        ) as handle:
            note = handle.read()
        self.assertIn("pseudo-arclength", note)
        self.assertIn("physical time", note)
        self.assertIn("synchronized table", note)


if __name__ == "__main__":
    unittest.main()
