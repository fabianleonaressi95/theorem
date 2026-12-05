import unittest

from scripts.audit_vesica_interval_rank_certificate import (
    build_polynomial_jacobian, to_poly_matrix, eval_float, choose_minor,
)


class IntervalRankCertificateTests(unittest.TestCase):
    def test_polynomial_matrix_has_expected_shape_and_midpoint_rank(self):
        matrix, _ = build_polynomial_jacobian()
        self.assertEqual(matrix.shape, (120, 120))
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


if __name__ == "__main__":
    unittest.main()
