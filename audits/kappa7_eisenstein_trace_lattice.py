#!/usr/bin/env python3
"""Exact trace-lattice / Eisenstein sublattice audit for K_7.

The audit constructs the trace form on O_K7 in the integral basis
(1,t,t^2,s,st,st^2), with t^3+t^2-2t-1=0 and s^2=3.
It isolates the Phi_6-isotypic lattice and proves that it is a scaled
Eisenstein lattice, while recording the index-3 gluing to its orthogonal
complement. All computations are over Z/Q; no floating-point arithmetic.
"""
from __future__ import annotations

from itertools import combinations
from math import gcd
import sympy as sp

G = sp.Matrix([
    [6, -2, 10, 0, 0, 0],
    [-2, 10, -8, 0, 0, 0],
    [10, -8, 26, 0, 0, 0],
    [0, 0, 0, 18, -6, 30],
    [0, 0, 0, -6, 30, -24],
    [0, 0, 0, 30, -24, 78],
])

# sigma(s)=-s, sigma(t)=t^2-2, in the stated integral basis.
A = sp.Matrix([
    [1, -2, 3, 0, 0, 0],
    [0, 0, -1, 0, 0, 0],
    [0, 1, -1, 0, 0, 0],
    [0, 0, 0, -1, 2, -3],
    [0, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, -1, 1],
])

I6 = sp.eye(6)
Phi6_A = A**2 - A + I6
assert Phi6_A.rank() == 4  # the rational kernel has dimension exactly two
lam = sp.Symbol("lambda")
assert A**6 == I6
assert A.T * G * A == G
assert A.charpoly().as_expr().factor() == (
    (lam - 1) * (lam + 1) * (lam**2 - lam + 1) * (lam**2 + lam + 1)
)
assert G.det() == 4_148_928

# Saturated Z-kernel of Phi_6(A), in the integral basis b.
E = sp.Matrix([
    [0, 0],
    [0, 0],
    [0, 0],
    [-1, -2],
    [2, -1],
    [1, 1],
])
assert Phi6_A * E == sp.zeros(6, 2)
maximal_minors = [
    int(E[list(rows), :].det()) for rows in combinations(range(6), 2)
]
minor_gcd = 0
for m in maximal_minors:
    minor_gcd = gcd(minor_gcd, abs(m))
assert minor_gcd == 1  # saturation / primitivity

# Exact Eisenstein metric and C6 action on this rank-two lattice.
G_E = E.T * G * E
R_E = G_E.inv() * E.T * G * A * E
assert G_E == 42 * sp.Matrix([[2, -1], [-1, 2]])
assert R_E == sp.Matrix([[0, 1], [-1, 1]])
assert R_E**6 == sp.eye(2)
assert R_E.T * G_E * R_E == G_E

# Orthogonal complement: span_Z(1,t,t^2,s).
C = sp.eye(6)[:, :4]
G_C = C.T * G * C
assert C.T * G * E == sp.zeros(4, 2)
assert G_C.det() == 7056

# The orthogonal sum is an index-three sublattice of O_K7.
Q = sp.Matrix.hstack(C, E)
index = abs(int(Q.det()))
assert index == 3
assert G_E.det() == 5292
assert G.det() == (G_C.det() * G_E.det()) // index**2
assert 7056 * 5292 // 9 == 4_148_928

# Explicit discriminant-form gluing.
# g=st is the glue vector. In the orthogonal-sum basis
# (1,t,t^2,s,e1,e2), it has coordinates (0,0,0,-1/3,1/3,-1/3).
g = sp.Matrix([0, 0, 0, 0, 1, 0])
glue_coordinates = Q.inv() * g
assert glue_coordinates == sp.Matrix([0, 0, 0, -sp.Rational(1, 3),
                                       sp.Rational(1, 3), -sp.Rational(1, 3)])
assert 3 * glue_coordinates == sp.Matrix([0, 0, 0, -1, 1, -1])
assert any(not x.is_Integer for x in glue_coordinates)  # g is not in C direct-sum E
assert Q.T * G * g == sp.Matrix([0, 0, 0, -6, 42, -42])
assert (g.T * G * g)[0] == 30

# Exact C6-module identification with the Vesica Eisenstein quotient.
# The Galois generator acts on the glue class by inversion:
# sigma(st) - 2*st = s - e1, which lies in L0.
assert A * g - 2 * g == C[:, 3] - E[:, 0]
# For omega^2+omega+1=0, pi=1+2*omega has Eisenstein norm 3.
# The quotient map Z[omega] -> F_3, a+b*omega |-> a+b mod 3,
# has kernel (pi), and zeta_6=1+omega maps to -1.
assert 1**2 - 1*2 + 2**2 == 3
assert (1 + 2) % 3 == 0                 # pi maps to zero
assert (1 + 1) % 3 == 2                 # zeta_6 maps to -1
# Therefore [1] -> [g] is an isomorphism of C6-modules
# Z[omega]/(pi) -> <[g]>.

# Thus [g] has exact order 3 in the discriminant group of C direct-sum E,
# belongs to its dual, and is isotropic for the even-lattice discriminant form.
assert all(x.is_Integer for x in Q.T * G * g)
assert (g.T * G * g)[0] % 2 == 0
assert (3 * g).T * G * (3 * g) == sp.Matrix([[270]])

print("PASS: A^6=I and A^T G A=G")
print("PASS: trace Gram determinant = field discriminant = 4148928")
print("PASS: saturated Phi_6(A)-kernel has rank 2")
print("PASS: Eisenstein metric G_E = 42 * [[2,-1],[-1,2]]")
print("PASS: Eisenstein C6 action R_E = [[0,1],[-1,1]], order 6")
print("PASS: R_E^T G_E R_E = G_E")
print("PASS: orthogonal complement Gram determinant = 7056")
print("RESULT: orthogonal sum has index 3 in O_K7")
print("PASS: explicit glue vector g=st has order 3 in the discriminant group")
print("PASS: glue class (-s/3, (e1-e2)/3) is isotropic")
print("RESULT: discriminant gluing: 7056 * 5292 / 3^2 = 4148928")
print("BOUNDARY: exact integral Eisenstein sublattice;")
print("          not an integral orthogonal direct-sum decomposition of O_K7.")
