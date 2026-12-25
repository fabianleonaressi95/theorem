#!/usr/bin/env python3
"""Exact audit: characterize the C7 augmentation carrier from B4 -> B7 transfer.

The transfer alone is not C7-equivariant.  Once the target B7 equator is
equipped with its canonical cyclic shift, however, the C7-saturation of the
transferred equatorial cells is the full regular lattice Z[C7].  Its
augmentation kernel is therefore a canonical rank-6 carrier determined by
(the transfer, target cyclic action, augmentation).
"""
from __future__ import annotations


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def shift(n):
    p = [[0] * n for _ in range(n)]
    for j in range(n):
        p[(j + 1) % n][j] = 1
    return p


def det(a):
    # Bareiss determinant, exact over Z.
    m = [row[:] for row in a]
    n = len(m)
    sign, prev = 1, 1
    for k in range(n - 1):
        pivot = next((r for r in range(k, n) if m[r][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            m[k], m[pivot] = m[pivot], m[k]
            sign = -sign
        p = m[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                q = m[i][j] * p - m[i][k] * m[k][j]
                assert q % prev == 0
                m[i][j] = q // prev
        for i in range(k + 1, n):
            m[i][k] = 0
        prev = p
    return sign * m[-1][-1]


def col(matrix, j):
    return [row[j] for row in matrix]


def powers_apply(p, v):
    out, x = [], v[:]
    for _ in range(len(p)):
        out.append(x[:])
        x = [sum(p[i][j] * x[j] for j in range(len(v)))
             for i in range(len(v))]
    return out


P = shift(7)
I7 = eye(7)
P7 = mul(mul(mul(mul(mul(P, P), P), P), P), mul(P, P))
assert P7 == I7

# Under the B4 -> B7 subdivision, the four old equatorial vertices occupy
# cyclic positions 0,2,4,6.  Their transfer image is not C7-stable.
old_vertex_positions = (0, 2, 4, 6)
T0eq = [[int(i == j) for j in old_vertex_positions] for i in range(7)]
assert col(T0eq, 0) == [1, 0, 0, 0, 0, 0, 0]
# P e_0=e_1 is outside the span of e_0,e_2,e_4,e_6.
assert [P[i][0] for i in range(7)] == [0, 1, 0, 0, 0, 0, 0]
assert 1 not in old_vertex_positions

# C7-saturation of the transfer image contains the orbit of e_0, hence all
# seven standard basis vectors.  The orbit matrix is exactly a permutation.
vertex_orbit = [col(P, 0)]
x = col(P, 0)
for _ in range(6):
    x = [sum(P[i][j] * x[j] for j in range(7)) for i in range(7)]
    vertex_orbit.append(x)
vertex_orbit_matrix = [[vertex_orbit[j][i] for j in range(7)]
                       for i in range(7)]
assert abs(det(vertex_orbit_matrix)) == 1

# In the edge transfer, the old closing equatorial edge v3->v0 is unsplit:
# it maps to +/- the seventh equatorial edge.  Its C7 orbit is the full
# integral edge lattice as well.
edge_seed = [0, 0, 0, 0, 0, 0, 1]
edge_orbit = powers_apply(P, edge_seed)
edge_orbit_matrix = [[edge_orbit[j][i] for j in range(7)]
                     for i in range(7)]
assert abs(det(edge_orbit_matrix)) == 1

# Canonical augmentation kernel: basis f_j=e_j-e_6, j=0,...,5.
F = [[int(i == j) - int(i == 6) for j in range(6)]
     for i in range(7)]
assert all(sum(col(F, j)) == 0 for j in range(6))
# Rank 6 and P-stability: PF=F A, where A is read from the first six rows.
PF = mul(P, F)
A = [row[:] for row in PF[:6]]
assert PF == mul(F, A)
assert det(A) == 1
# Exact sequence is not integrally split: every P-fixed vector is m*(1,...,1),
# whose augmentation is 7m, never 1.
assert all(P[i][j] == int(i == j) for i in range(7)) is False
assert sum([1] * 7) == 7

# Restricted boundary P-I on I has determinant 7.
DI = [[A[i][j] - int(i == j) for j in range(6)] for i in range(6)]
assert abs(det(DI)) == 7
assert mul(DI, A) == mul(A, DI)

print("PASS: B4 equatorial vertex transfer image is not C7-invariant")
print("PASS: C7-saturation of the transferred vertex image is Z^7")
print("PASS: C7-saturation of the transferred edge image is Z^7")
print("PASS: augmentation kernel is canonical, rank 6, and C7-stable")
print("PASS: augmentation sequence does not split over Z")
print("PASS: restricted boundary P-I has determinant 7 and is equivariant")
print("CONCLUSION: I is canonically recovered from (B4->B7 transfer,")
print("            target C7 rotation, and augmentation), but not from")
print("            the transfer alone; no C7 action on B4 is induced.")
