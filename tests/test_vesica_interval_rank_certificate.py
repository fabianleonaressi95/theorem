import unittest

import mpmath as mp
import sympy as sp

from scripts.audit_vesica_interval_rank_certificate import (
    T, LOWER, UPPER, assert_positive_on_interval,
    build_polynomial_jacobian, to_poly_matrix, choose_minor,
    excludes_zero, exact_positive_lower_bound, certify,
)


class IntervalRankCertificateTests(unittest.TestCase):
    def test_polynomial_matrix_has_expected_shape_and_midpoint_minor(self):
        matrix, references = build_polynomial_jacobian()
        self.assertEqual(matrix.shape, (120, 120))
        self.assertEqual(len(references), 24)
        polys = to_poly_matrix(matrix)
        rows, cols, smin, smax = choose_minor(polys)
        self.assertEqual(len(rows), 113)
        self.assertEqual(len(cols), 113)
        self.assertGreater(smin, 1e-10)
        self.assertGreater(smax, smin)

    def test_entries_are_polynomials(self):
        matrix, _ = build_polynomial_jacobian()
        for i in range(120):
            for j in range(120):
                self.assertTrue(matrix[i, j].is_polynomial())

    def test_transverse_reference_is_nonzero_on_closed_interval(self):
        matrix, references = build_polynomial_jacobian()
        self.assertEqual(matrix.shape, (120, 120))
        for record in references:
            polynomial = sp.Poly(record["q1_norm_sq"], T, domain=sp.QQ)
            self.assertEqual(polynomial.count_roots(LOWER, UPPER), 0)
            self.assertGreater(polynomial.eval(sp.Rational(1, 2)), 0)

    def test_exact_interval_endpoint_comparison(self):
        mp.iv.dps = 50
        tiny_positive = mp.iv.mpf(["1e-400", "2e-400"])
        interval_crossing_zero = mp.iv.mpf(["-1e-400", "2e-400"])
        self.assertTrue(excludes_zero(tiny_positive))
        self.assertFalse(excludes_zero(interval_crossing_zero))
        self.assertGreater(
            mp.mpf(exact_positive_lower_bound(tiny_positive)), 0
        )

    def test_local_minor_cover_certifies_constant_rank_lower_bound(self):
        # A rank-113 polynomial matrix has a constant nonzero 113x113 minor.
        # This exercises the adaptive cover independently of the geometric model.
        mp.iv.dps = 40
        zero = ()
        one = ((0, sp.Rational(1)),)
        matrix = [[one if i == j and i < 113 else zero for j in range(120)]
                  for i in range(120)]
        accepted, failed = certify(matrix, max_depth=2)
        self.assertFalse(failed)
        self.assertTrue(accepted)
        self.assertEqual(accepted[0]["lo"], float(LOWER))
        self.assertEqual(accepted[-1]["hi"], float(UPPER))
        self.assertEqual(len(accepted[0]["minor_rows"]), 113)
        self.assertEqual(len(accepted[0]["minor_columns"]), 113)

    def test_positive_polynomial_root_check_rejects_zero(self):
        with self.assertRaises(ValueError):
            assert_positive_on_interval((T-sp.Rational(1, 2))**2, "test polynomial")


if __name__ == "__main__":
    unittest.main()
