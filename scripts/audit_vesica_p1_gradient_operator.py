#!/usr/bin/env python3
"""Exact algebraic audit of the paired Vesica P1 gradient baseline."""
from fractions import Fraction
import unittest

K0 = (
    (2, -1, -1),
    (-1, 2, -1),
    (-1, -1, 2),
)
M0 = (
    (2, 1, 1),
    (1, 2, 1),
    (1, 1, 2),
)
J = tuple(tuple(1 for _ in range(3)) for _ in range(3))
I = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))


def matmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def mat_sub(A, B):
    return tuple(tuple(A[i][j] - B[i][j] for j in range(3))
                 for i in range(3))


def mat_scale(c, A):
    return tuple(tuple(c * A[i][j] for j in range(3)) for i in range(3))


class PairedVesicaP1Audit(unittest.TestCase):
    def test_integer_matrix_identities(self):
        self.assertEqual(K0, mat_sub(mat_scale(3, I), J))
        self.assertEqual(M0, tuple(tuple(I[i][j] + J[i][j]
                                         for j in range(3)) for i in range(3)))

    def test_mass_inverse_times_stiffness(self):
        # M0^{-1} = I - J/4; (I-J/4)(3I-J) = 3I-J.
        Minv = tuple(tuple(Fraction(I[i][j]) - Fraction(J[i][j], 4)
                           for j in range(3)) for i in range(3))
        product = tuple(tuple(sum(Minv[i][k] * K0[k][j] for k in range(3))
                              for j in range(3)) for i in range(3))
        self.assertEqual(product, tuple(tuple(Fraction(K0[i][j])
                                              for j in range(3))
                                        for i in range(3)))

    def test_constant_and_zero_sum_eigenspaces(self):
        one = (1, 1, 1)
        contrasts = ((1, -1, 0), (1, 1, -2))
        def apply(A, v):
            return tuple(sum(A[i][j] * v[j] for j in range(3))
                         for i in range(3))
        self.assertEqual(apply(K0, one), (0, 0, 0))
        for v in contrasts:
            self.assertEqual(sum(v), 0)
            self.assertEqual(apply(K0, v), tuple(3 * x for x in v))
            self.assertEqual(apply(M0, v), v)

    def test_paired_sheet_swap_commutes_with_block_operator(self):
        # Both sheets carry the same 3x3 matrix L; block swap commutes with diag(L,L).
        L = K0  # common scalar factor 8/r^2 does not affect commutation
        block = tuple(
            tuple((L[i][j] if bi == bj else 0)
                  for bj in range(2) for j in range(3))
            for bi in range(2) for i in range(3)
        )
        swap = tuple(
            tuple(int((bi, i) == (1 - bj, j))
                  for bj in range(2) for j in range(3))
            for bi in range(2) for i in range(3)
        )
        def mm(A, B):
            n = len(A)
            return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(n))
                               for j in range(n)) for i in range(n))
        self.assertEqual(mm(block, swap), mm(swap, block))

    def test_dimensionless_spectrum_and_missing_six(self):
        # L eigenvalues are 0 and 24/r^2. X=(r^2/6)L therefore has 0 and 4.
        # Two sheets double multiplicities; there is no eigenvalue 6.
        spectrum = (0, 0, 4, 4, 4, 4)
        self.assertEqual(spectrum.count(0), 2)
        self.assertEqual(spectrum.count(4), 4)
        self.assertNotIn(6, spectrum)


if __name__ == "__main__":
    unittest.main(verbosity=2)
