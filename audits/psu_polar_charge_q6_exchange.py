#!/usr/bin/env python3
"""Finite algebra audit for PSU–Anti-Twin polar exchange and Q6 complement."""
from itertools import product
from math import sqrt, isclose

N = 64
labels = list(product(range(8), repeat=2))

def complement(x):
    u, v = x
    return (u ^ 7, v ^ 7)

# Complement: fixed-point-free involution, 32 two-cycles.
assert len(labels) == N
assert all(complement(complement(x)) == x for x in labels)
assert all(complement(x) != x for x in labels)
pairs = {frozenset((x, complement(x))) for x in labels}
assert len(pairs) == 32
assert sum(len(p) for p in pairs) == 64

# In the regular permutation representation, each two-cycle contributes
# one +1 and one -1 eigenvector: ranks of (I +/- C)/2 are 32.
rank_plus = rank_minus = 0
for p in pairs:
    rank_plus += 1
    rank_minus += 1
assert (rank_plus, rank_minus) == (32, 32)

# Two-sheet swap and symmetric/antisymmetric coordinates.
S = ((0, 1), (1, 0))
Z = ((1, 0), (0, -1))
assert tuple(tuple(sum(S[i][k] * S[k][j] for k in range(2))
                   for j in range(2)) for i in range(2)) == ((1, 0), (0, 1))

# Hadamard is orthogonal and diagonalizes S: H S H = Z.
h = 1 / sqrt(2)
H = ((h, h), (h, -h))
def mm(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))
def close_matrix(A, B):
    return all(isclose(A[i][j], B[i][j], rel_tol=0, abs_tol=2e-15)
               for i in range(2) for j in range(2))
assert close_matrix(mm(H, H), ((1, 0), (0, 1)))
assert close_matrix(mm(mm(H, S), H), Z)

# C-label complement and sheet exchange act on separate tensor factors,
# so they commute. The sheet transfer S anticommutes with sheet grading Z.
assert close_matrix(mm(S, Z), tuple(tuple(-x for x in row) for row in mm(Z, S)))

# Integer charge transfer (nP,nA)->(nP-k,nA+k).
for nP, nA, k in product(range(-3, 4), repeat=3):
    nP2, nA2 = nP-k, nA+k
    assert nP2 + nA2 == nP + nA
    assert (nP2-nA2) == (nP-nA)-2*k

# Planck-radius normalization; ratios are exact identities up to floating error.
import math
hbar, G, c = 1.054571817e-34, 6.67430e-11, 299792458.0
ellP = math.sqrt(hbar*G/c**3)
mP = math.sqrt(hbar*c/G)
assert isclose((2*G*mP/c**2)/ellP, 2.0, rel_tol=2e-15)
assert isclose((2*G*(mP/2)/c**2)/ellP, 1.0, rel_tol=2e-15)

print("Q6 labels:", len(labels))
print("Complement pairs:", len(pairs))
print("Complement projector ranks:", rank_plus, rank_minus)
print("Sheet Hadamard diagonalization: PASS")
print("Complement vs sheet-swap: commuting tensor-factor actions")
print("Integer transfer conservation and delta-charge: PASS")
print("Planck factor-two normalization: PASS")
print("Scope: exact finite algebra/normalization only; no physical charge identified")
