import unittest
from fractions import Fraction

from q6_radial_meridian_reduction import (
    audit, audit_dimension, krawtchouk, polarization_spectral_weights,
    polarization_susceptibility, radial_eigenbasis, radial_laplacian
)


class Q6RadialMeridianTests(unittest.TestCase):
    def test_q3_radial_shells_and_weights(self):
        report = audit_dimension(3)
        self.assertEqual(report["radial_shell_sizes"], [1, 3, 3, 1])
        self.assertEqual(report["polarization_spectral_weights"], {2: 6, 4: 6, 6: 2})
        self.assertEqual(report["polarization_norm_squared"], 14)

    def test_krawtchouk_eigenvectors_through_dimension_eight(self):
        for d in range(1, 9):
            for k, vector in enumerate(radial_eigenbasis(d)):
                self.assertEqual(radial_laplacian(d, vector),
                                 [2 * k * x for x in vector])

    def test_weights_sum_to_geometric_norm(self):
        for d in range(1, 9):
            self.assertEqual(sum(polarization_spectral_weights(d).values()),
                             2 * (2 ** d - 1))

    def test_exact_q3_resolvent(self):
        self.assertEqual(polarization_susceptibility(3, Fraction(1, 1)),
                         Fraction(6, 3) + Fraction(6, 5) + Fraction(2, 7))

    def test_gap_is_two_for_all_dimensions(self):
        for d in range(1, 9):
            self.assertEqual(min(polarization_spectral_weights(d)), 2)

    def test_audit_marks_continuum_meridian_open(self):
        self.assertEqual(audit()["continuum_gapless_meridian"], "NOT_DERIVED")


if __name__ == "__main__":
    unittest.main()
