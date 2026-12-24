#!/usr/bin/env python3
"""Exact rank and C7-Fourier audit for the two 14x21 incidence operators.

Standard library only. Run:
    python3 scripts/audits/fano_singer_incidence_rank_obstruction.py
"""
from itertools import combinations

N = 7
SHIFTS = (0, 1, 3)
FLAGS = [(i, a) for i in range(N) for a in range(3)]

# R_F: Heawood vertex (point/line) versus Fano flag incidence.
RF = [[0] * 21 for _ in range(14)]
for k, (i, a) in enumerate(FLAGS):
    RF[(i + SHIFTS[a]) % N][k] = 1
    RF[N + i][k] = 1

# B: bipyramid face versus edge incidence.
# Rows F_0+..F_6+, F_0-..F_6-; columns e,t,b families.
B = [[0] * 21 for _ in range(14)]
for i in range(N):
    B[i][i] = 1
    B[N + i][i] = 1
    B[(i - 1) % N][N + i] = 1
    B[i][N + i] = 1
    B[N + (i - 1) % N][2 * N + i] = 1
    B[N + i][2 * N + i] = 1


def det_bareiss(matrix):
    """Exact determinant over Z using fraction-free Bareiss elimination."""
    a = [row[:] for row in matrix]
    n = len(a)
    sign = 1
    previous = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((r for r in range(k + 1, n) if a[r][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot_value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot_value - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot_value
    return sign * a[n - 1][n - 1]


def submatrix(matrix, rows, cols):
    return [[matrix[i][j] for j in cols] for i in rows]


# Upper bound rank(RF) <= 13: the signed all-ones row relation.
left_relation = [1] * N + [-1] * N
assert all(sum(left_relation[r] * RF[r][c] for r in range(14)) == 0
           for c in range(21))

# Lower bound rank(RF) >= 13: explicit 13x13 minor has determinant 1.
rf_rows = tuple(range(13))
rf_cols = (0, 1, 2, 3, 4, 5, 6, 8, 9, 11, 12, 15, 18)
rf_minor_det = det_bareiss(submatrix(RF, rf_rows, rf_cols))
assert rf_minor_det == 1
assert len(left_relation) == 14

# Lower bound rank(B) >= 14: explicit 14x14 minor has determinant -2.
b_cols = tuple(range(14))
b_minor_det = det_bareiss(submatrix(B, range(14), b_cols))
assert b_minor_det == -2
assert all(sum(row) == 3 for row in B)
assert all(sum(B[r][c] for r in range(14)) == 2 for c in range(21))

# C7 Fourier blocks, with z a seventh root of unity.
# RF_k = [[1,z^-k,z^-3k],[1,1,1]]:
# rank 1 for k=0 and rank 2 for k=1,...,6.
# B_k = [[1,1+z^k,0],[1,0,1+z^k]]:
# rank 2 for every k=0,...,6; 1+z^k cannot vanish for a 7th root.
# These symbolic facts yield ranks 13 and 14, respectively.

print("PASS: R_F has the signed all-ones left-kernel relation.")
print(f"PASS: explicit 13x13 minor det={rf_minor_det}; rank(R_F)=13.")
print(f"PASS: explicit 14x14 minor det={b_minor_det}; rank(B)=14.")
print("PASS: row/column degrees of B are 3 and 2.")
print("FOURIER: rank(R_F,k) = 1 (k=0), 2 (k=1,...,6).")
print("FOURIER: rank(B,k) = 2 for every k=0,...,6.")
print("THEOREM: no invertible U,V can satisfy U R_F = B V.")
