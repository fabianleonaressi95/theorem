import unittest
from fractions import Fraction

import mpmath as mp
import sympy as sp

from scripts.audit_vesica_interval_rank_certificate import (
    T, S2, build_polynomial_jacobian, to_poly_matrix, choose_minor,
    float_bounds_to_interval, interval_abs_upper_fraction,
)


class IntervalRankCertificateTests(unittest.TestCase):
    def test_exact_face_normal_and_turning_identities(self):
        matrix, references, checks = build_polynomial_jacobian()
        self.assertEqual(matrix.shape, (120, 120))
        self.assertEqual(len(references), 24)
        self.assertEqual(len(checks), 8)
        self.assertEqual(sp.factor(S2.subs(T, sp.Rational(1, 2))), sp.Rational(1, 4))
        for item in checks:
            self.assertTrue(all(abs(x) == 1 for x in item["edge_turn_cross"]))

    def test_midpoint_minor_has_dimension_113(self):
        matrix, _, _ = build_polynomial_jacobian()
        polys = to_poly_matrix(matrix)
        rows, cols, smin, smax = choose_minor(polys, 0.5)
        self.assertEqual(len(rows), 113)
        self.assertEqual(len(cols), 113)
        self.assertGreater(smin, 1e-10)
        self.assertGreater(smax, smin)

    def test_float_interval_conversion_encloses_exact_binary_endpoints(self):
        mp.iv.dps = 50
        lower = -0.3
        upper = 0.1
        interval = float_bounds_to_interval(lower, upper)
        lo_exact = Fraction.from_float(lower)
        hi_exact = Fraction.from_float(upper)
        self.assertLessEqual(interval_abs_upper_fraction(interval), max(abs(lo_exact), abs(hi_exact)))
        self.assertLessEqual(Fraction(-1, 1), lo_exact)
        self.assertLessEqual(hi_exact, Fraction(1, 1))


if __name__ == "__main__":
    unittest.main()
