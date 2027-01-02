#!/usr/bin/env python3
"""Exact rational audit for GEOM-NARESSI-33."""

from fractions import Fraction as F
from itertools import permutations

S3 = list(permutations(range(3)))
Z3 = tuple(tuple(F(0) for _ in range(3)) for _ in range(3))
I3 = tuple(tuple(F(i == j) for j in range(3)) for i in range(3))
I6 = tuple(tuple(F(i == j) for j in range(6)) for i in range(6))

M = tuple(tuple(F(x, 9) for x in row) for row in
          ((-1, -4, 8), (-4, -7, -4), (8, -4, -1)))


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def tr(a):
    return tuple(tuple(a[i][j] for i in range(len(a)))
                 for j in range(len(a[0])))


def neg(a):
    return tuple(tuple(-x for x in row) for row in a)


def add(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(len(a[0])))
                 for i in range(len(a)))


def sign(p):
    inv = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
    return -1 if inv % 2 else 1


def perm_matrix(p):
    # Same convention as GEOM-NARESSI-16/17.
    return tuple(tuple(F(j == p[i]) for j in range(3)) for i in range(3))


def block6(a, b):
    return tuple(tuple((list(a[i]) + list(Z3[i])) if i < 3
                       else (list(Z3[i - 3]) + list(b[i - 3])))
                 for i in range(6))


def E_matrix():
    return tuple(tuple(
        F(0) if (i < 3 and j < 3) or (i >= 3 and j >= 3)
        else (M[i][j - 3] if i < 3 else -M[i - 3][j])
        for j in range(6)) for i in range(6))


def matvec(a, x):
    return tuple(sum(a[i][j] * x[j] for j in range(len(x)))
                 for i in range(len(a)))


def proportional_axis(v, axis):
    return all(v[i] == 0 for i in range(3) if i != axis) and v[axis] in (F(1), F(-1))


assert tr(M) == M
assert mm(M, M) == I3

E = E_matrix()
assert tr(E) == neg(E)
assert mm(E, E) == neg(I6)
assert mm(tr(E), E) == I6

u = (F(1), F(0), F(0))
c1 = u + (F(0), F(0), F(0))
c2 = matvec(E, c1)
assert c2 == (F(0), F(0), F(0), -M[0][0], -M[1][0], -M[2][0])
assert sum(x*x for x in c1) == 1
assert sum(x*x for x in c2) == 1
assert sum(c1[i] * c2[i] for i in range(6)) == 0
assert matvec(E, c1) == c2
assert matvec(E, c2) == tuple(-x for x in c1)

stabilizer = []
planes = set()
for p in S3:
    P = perm_matrix(p)
    R = tuple(tuple(F(sign(p)) * x for x in row) for row in P)
    R2 = mm(mm(M, R), M)
    D = block6(R, R2)
    assert mm(tr(R), R) == I3
    assert mm(D, E) == mm(E, D)
    assert mm(M, R) == mm(R2, M)

    Ru = matvec(R, u)
    if proportional_axis(Ru, 0):
        stabilizer.append(p)

    # The plane is determined by the coordinate axis occupied by R u.
    occupied = next(i for i, x in enumerate(Ru) if x != 0)
    planes.add(occupied)

assert len(stabilizer) == 2
assert len(planes) == 3
assert {p for p in stabilizer} == {(0, 1, 2), (0, 2, 1)}

print("PASS: M is symmetric and M^2=I over exact rationals.")
print("PASS: E is orthogonal, skew, and E^2=-I.")
print("PASS: baseline vectors c1 and Ec1 form an orthonormal oriented 2-frame.")
print("PASS: all six D(sigma) commute with E.")
print("PASS: M intertwines R(sigma) and M R(sigma) M for all six permutations.")
print("PASS: baseline-plane stabilizer has exactly 2 elements (C2).")
print("PASS: S3 orbit of the selected baseline plane has exactly 3 planes.")
print("STATUS: EXACT_CERTIFICATE for the BBGN matrices and this baseline choice.")
print("OPEN: canonical map from this orbit to the Q6 B-axis frame.")
