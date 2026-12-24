#!/usr/bin/env python3
"""Exact C7-equivariant factorization B V = R_F (standard library only)."""
from fractions import Fraction

N = 7
SHIFTS = (0, 1, 3)

# R_F: Heawood vertices (points, lines) by Fano flags (interleaved i,a).
RF = [[0] * 21 for _ in range(14)]
for i in range(N):
    for a, shift in enumerate(SHIFTS):
        RF[(i + shift) % N][3 * i + a] = 1
        RF[N + i][3 * i + a] = 1

# B: bipyramid faces (plus, minus) by edges (e,t,b).
B = [[0] * 21 for _ in range(14)]
for i in range(N):
    B[i][i] = B[N + i][i] = 1
    B[(i - 1) % N][N + i] = B[i][N + i] = 1
    B[N + (i - 1) % N][2 * N + i] = B[N + i][2 * N + i] = 1

# A C7-equivariant convolution V: flag coordinates -> bipyramid-edge coordinates.
# V[(family,j),(flag(i,a))] = coeff[family,a][j-i mod 7].
COEFF = {
    (0, 0): (1, 0, 0, 0, 0, 0, 0),  # e from a=0
    (0, 1): (1, 0, 0, 0, 0, 0, 0),  # e from a=1
    (0, 2): (1, 0, 0, 0, 0, 0, 0),  # e from a=2
    (1, 0): (0, 0, 0, 0, 0, 0, 0),  # t from a=0
    (1, 1): (-1, 0, 1, -1, 1, -1, 1),
    (1, 2): (-1, 0, 0, 0, 1, -1, 1),
    (2, 0): (0, 0, 0, 0, 0, 0, 0),  # b-family unused
    (2, 1): (0, 0, 0, 0, 0, 0, 0),
    (2, 2): (0, 0, 0, 0, 0, 0, 0),
}
V = [[0] * 21 for _ in range(21)]
for family in range(3):
    for j in range(N):
        for i in range(N):
            for a in range(3):
                V[7 * family + j][3 * i + a] = COEFF[(family, a)][(j - i) % N]

# Exact matrix product B V = R_F.
BV = [[sum(B[r][k] * V[k][c] for k in range(21))
       for c in range(21)] for r in range(14)]
assert BV == RF

# C7-equivariance: shift edge family index and flag base index simultaneously.
for family in range(3):
    for j in range(N):
        for i in range(N):
            for a in range(3):
                lhs = V[7 * family + j][3 * i + a]
                rhs = V[7 * family + (j + 1) % N][3 * ((i + 1) % N) + a]
                assert lhs == rhs

def rank_over_q(matrix):
    """Exact Gaussian elimination over Q."""
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = len(a), len(a[0])
    pivot_row = 0
    for col in range(n):
        pivot = next((r for r in range(pivot_row, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        value = a[pivot_row][col]
        a[pivot_row] = [x / value for x in a[pivot_row]]
        for r in range(m):
            if r != pivot_row and a[r][col]:
                factor = a[r][col]
                a[r] = [a[r][c] - factor * a[pivot_row][c]
                        for c in range(n)]
        pivot_row += 1
        if pivot_row == m:
            break
    return pivot_row

rank_v = rank_over_q(V)
assert rank_v == 13

print("PASS: B V = R_F exactly over the integers.")
print("PASS: V is C7-equivariant (block-circulant convolution).")
print("PASS: rank_Q(V)=13; V is necessarily non-invertible.")
print("POSITIVE RESULT: the Fano incidence operator factors through B equivariantly.")
