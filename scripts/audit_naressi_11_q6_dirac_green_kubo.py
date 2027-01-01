#!/usr/bin/env python3
"""Exact rational audit of the Q6 Dirac source and Green kernel.

Standard library only. Vertices are bit tuples in {0,1}^6.
The Green kernel is the Moore-Penrose inverse of the positive graph
Laplacian L=6I-A, restricted to the mean-zero subspace.
"""
from fractions import Fraction
from itertools import product
from math import comb

N = 6
VERTICES = list(product((0, 1), repeat=N))
INDEX = {x: i for i, x in enumerate(VERTICES)}
M = len(VERTICES)
assert M == 64

def hamming(x, y):
    return sum(a != b for a, b in zip(x, y))

def krawtchouk(k, d):
    return sum(
        (-1) ** j * comb(d, j) * comb(N - d, k - j)
        for j in range(k + 1)
        if j <= d and k - j <= N - d
    )

def green_by_distance(d):
    return sum((Fraction(krawtchouk(k, d), 128 * k)
                for k in range(1, N + 1)), Fraction(0))

EXPECTED = [
    Fraction(1517, 7680),
    Fraction(257, 7680),
    Fraction(29, 7680),
    Fraction(-11, 1536),
    Fraction(-33, 2560),
    Fraction(-127, 7680),
    Fraction(-49, 2560),
]
G_DIST = [green_by_distance(d) for d in range(N + 1)]
assert G_DIST == EXPECTED, (G_DIST, EXPECTED)

# Build all 64x64 entries exactly from Hamming distance.
G = [[G_DIST[hamming(x, y)] for y in VERTICES] for x in VERTICES]

# Symmetry and zero row/column sums.
for i in range(M):
    assert all(G[i][j] == G[j][i] for j in range(M))
    assert sum(G[i], Fraction(0)) == 0
for j in range(M):
    assert sum((G[i][j] for i in range(M)), Fraction(0)) == 0

# Exact Green equation: L G = I - (1/64)11^T.
for i, x in enumerate(VERTICES):
    for j, p in enumerate(VERTICES):
        lap = 6 * G[i][j]
        for axis in range(N):
            y = list(x)
            y[axis] ^= 1
            lap -= G[INDEX[tuple(y)]][j]
        target = (Fraction(63, 64) if x == p else Fraction(-1, 64))
        assert lap == target, (x, p, lap, target)

# The source delta_p - 1/64 has zero sum; its Green response is G(.,p).
for p_index, p in enumerate(VERTICES):
    rho = [Fraction(int(x == p), 1) - Fraction(1, 64) for x in VERTICES]
    assert sum(rho, Fraction(0)) == 0
    response = [
        sum((G[i][j] * rho[j] for j in range(M)), Fraction(0))
        for i in range(M)
    ]
    assert response == [G[i][p_index] for i in range(M)]

# Point-source OU Green-Kubo diagonal benchmark:
# integral C(t)dt = (sigma^2/gamma) <rho_p,G rho_p>.
assert G_DIST[0] == Fraction(1517, 7680)

# Check the Walsh multiplicities and inverse spectral weights.
assert [comb(6, k) for k in range(7)] == [1, 6, 15, 20, 15, 6, 1]
assert sum(comb(6, k) for k in range(7)) == 64

print("PASS: exact Walsh/Krawtchouk Green kernel on Q6.")
for d, value in enumerate(G_DIST):
    print(f"distance {d}: {value}")
print("PASS: all 64 Green columns have zero mean.")
print("PASS: exact matrix identity L G = I - (1/64) 11^T.")
print("PASS: all 64 centered Dirac sources solve L u = delta_p - 1/64.")
print("PASS: point-source OU Green-Kubo coefficient = 1517/7680.")
print("STATUS: finite-graph identities exact; physical GK identification conditional.")
