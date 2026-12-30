#!/usr/bin/env python3
"""Exact finite certificate for a 64-point antipodal sampling of S^2.

Vertices are sign vectors s in {-1,+1}^6.  The integer 3x6 matrix A is
specified by its columns below, and Phi(s) = A s / ||A s||.
The assertions use integer arithmetic only; no floating-point tolerance
is involved in the distinct-ray certificate.
"""
from itertools import product
from math import gcd

SIGNS = list(product((-1, 1), repeat=6))
# Columns of A:
COLUMNS = (
    (1, -2, 1),
    (-1, -2, -1),
    (-3, 0, -3),
    (-2, 1, 1),
    (1, 1, 1),
    (-3, -1, 3),
)


def image(s):
    return tuple(sum(s[i] * COLUMNS[i][j] for i in range(6))
                 for j in range(3))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


VECTORS = [image(s) for s in SIGNS]
assert len(SIGNS) == 64
assert len(set(SIGNS)) == 64
assert all(v != (0, 0, 0) for v in VECTORS)

# Every projective collision is precisely the complement/antipode pair.
collisions = []
for i in range(64):
    for j in range(i + 1, 64):
        if cross(VECTORS[i], VECTORS[j]) == (0, 0, 0):
            collisions.append((i, j))
            assert SIGNS[j] == tuple(-x for x in SIGNS[i])
            assert VECTORS[j] == tuple(-x for x in VECTORS[i])

assert len(collisions) == 32
assert len({frozenset(pair) for pair in collisions}) == 32

# Exact rank-three certificate: the first three columns have determinant  ?
a, b, c = COLUMNS[:3]
det = (
    a[0] * (b[1] * c[2] - b[2] * c[1])
    - b[0] * (a[1] * c[2] - a[2] * c[1])
    + c[0] * (a[1] * b[2] - a[2] * b[1])
)
# The first three happen to be dependent; certify rank three using a
# nonzero 3x3 minor among all six columns.
minor = None
for i in range(6):
    for j in range(i + 1, 6):
        for k in range(j + 1, 6):
            x, y, z = COLUMNS[i], COLUMNS[j], COLUMNS[k]
            d = (
                x[0] * (y[1] * z[2] - y[2] * z[1])
                - y[0] * (x[1] * z[2] - x[2] * z[1])
                + z[0] * (x[1] * y[2] - x[2] * y[1])
            )
            if d:
                minor = (i, j, k, d)
                break
        if minor:
            break
    if minor:
        break
assert minor is not None

print("PASS: 64 nonzero images; exactly 32 antipodal ray pairs.")
print(f"PASS: rank(A)=3, certified minor columns={minor[0:3]}, det={minor[3]}.")
print("All collision checks use exact integer arithmetic.")
