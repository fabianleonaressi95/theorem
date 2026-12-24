#!/usr/bin/env python3
"""Exact standard-library audit of the C7-equivariant solution-space dimension.

Builds the 294 x 63 rational constraint matrix for B V = R_F, computes its
rank over Q, and checks the displayed integral block-circulant solution.
"""
from fractions import Fraction

N = 7
S = (0, 1, 3)

def ix(r, a, d):
    return (r * 3 + a) * 7 + d

rows = []
for i in range(N):
    for a, shift in enumerate(S):
        for k in range(N):
            d = (k - i) % N
            d1 = (d + 1) % N
            plus = [0] * 63
            plus[ix(0, a, d)] += 1
            plus[ix(1, a, d)] += 1
            plus[ix(1, a, d1)] += 1
            rows.append(plus)

            minus = [0] * 63
            minus[ix(0, a, d)] += 1
            minus[ix(2, a, d)] += 1
            minus[ix(2, a, d1)] += 1
            rows.append(minus)

def rank_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        q = a[r][c]
        a[r] = [x / q for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                q = a[i][c]
                a[i] = [x - q*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == m:
            break
    return r

C = [[[0] * 7 for _ in range(3)] for _ in range(3)]
for a in range(3):
    C[0][a] = [1, 0, 0, 0, 0, 0, 0]
C[1][1] = [-1, 0, 1, -1, 1, -1, 1]
C[1][2] = [-1, 0, 0, 0, 1, -1, 1]

# Check B V = R_F in cyclic coefficient form.
for i in range(N):
    for a, shift in enumerate(S):
        for k in range(N):
            d = (k - i) % N
            d1 = (d + 1) % N
            assert C[0][a][d] + C[1][a][d] + C[1][a][d1] == int(k == (i + shift) % N)
            assert C[0][a][d] + C[2][a][d] + C[2][a][d1] == int(k == i)

V = [[0] * 21 for _ in range(21)]
for r in range(3):
    for j in range(N):
        for i in range(N):
            for a in range(3):
                V[7*r+j][3*i+a] = C[r][a][(j-i) % N]

constraint_rank = rank_q(rows)
assert len(rows) == 294
assert constraint_rank == 42
assert 63 - constraint_rank == 21
assert rank_q(V) == 13
assert sum(x != 0 for row in V for x in row) == 91
assert sum(C[r][a][d] != 0 for r in range(3) for a in range(3) for d in range(7)) == 13

print("PASS: exact C7-equivariant solution-space audit")
print("constraints: 294; unknowns: 63; rank_Q: 42; affine dimension: 21")
print("displayed V: rank_Q 13; nonzero matrix entries 91; nonzero cyclic coefficients 13")
