#!/usr/bin/env python3
"""T159 exact bridge: classical Vesica quotient -> K7 isotropic glue subgroup.

This audit deliberately distinguishes:
  * the Vesica common chord pi, which is the RELATION killed in E/(pi);
  * the normalized centre segment 1, whose quotient class generates E/(pi);
  * the K7 glue class h=[s*t], which generates an order-three subgroup.

The resulting map is
    Psi : Z[omega] -> <h> subset L0*/L0,
    Psi(a+b*omega) = (a+b) h.
It has kernel (pi), hence induces a C6-equivariant isomorphism
    Z[omega]/(pi) -> <h>.

It is mathematically impossible for a map factoring through this quotient
to send the chord pi itself to h: pi is zero in the quotient. The older
proposal Psi([Q]-[P])=h must therefore be replaced by the quotient map
above (or by a separately defined, non-quotient chain map).

All calculations below are exact over Z and Q using SymPy.
"""
from __future__ import annotations

import sympy as sp

# ---------------------------------------------------------------------
# Eisenstein arithmetic: a + b*w, w^2 = -w - 1
# ---------------------------------------------------------------------
def emul(x, y):
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def econj(x):
    a, b = x
    return (a - b, -b)


def enorm(x):
    a, b = x
    return a * a - a * b + b * b


one = (1, 0)
w = (0, 1)
w2 = (-1, -1)
pi = (1, 2)                         # 1 + 2*w
zeta6 = (1, 1)                      # 1 + w = -w^2

assert emul(w, w) == w2
assert emul(pi, econj(pi)) == (3, 0)
assert enorm(pi) == 3
assert emul(w, (1, -1)) == pi      # pi = w*(1-w)

# Classical Vesica in normalized coordinates:
# A=0, B=1, P=1+w, Q=1+w^2, so P-Q=pi.
P = (1, 1)
Q = (0, -1)
assert (P[0] - Q[0], P[1] - Q[1]) == pi
assert enorm((P[0] - Q[0], P[1] - Q[1])) == 3
# The oriented centre segment AB is 1 and is not the chord relation.
assert one == (1, 0)

# The canonical quotient evaluation: w -> 1 in F_3.
def ev3(x):
    return (x[0] + x[1]) % 3


assert ev3(pi) == 0
assert ev3(one) == 1
assert ev3(w) == 1
assert ev3(zeta6) == 2             # -1 in F_3
# Kernel proof: if a+b=3m, then
# a+b*w = m*3 + b*(w-1), with 3=pi*bar(pi), w-1=-pi*w^2.
assert emul(pi, econj(pi)) == (3, 0)
assert emul(pi, w2) == (1, -1)      # pi*w^2 = 1-w
# Therefore ker(ev3)=(pi); quotient has exactly three elements.

M_pi = sp.Matrix([[1, -2], [2, -1]])
assert M_pi.det() == 3

# ---------------------------------------------------------------------
# K7 trace lattice and Galois action in b=(1,t,t^2,s,st,st^2)
# ---------------------------------------------------------------------
A = sp.Matrix([
    [1, -2,  3,  0,  0,  0],
    [0,  0, -1,  0,  0,  0],
    [0,  1, -1,  0,  0,  0],
    [0,  0,  0, -1,  2, -3],
    [0,  0,  0,  0,  0,  1],
    [0,  0,  0,  0, -1,  1],
])
G = sp.Matrix([
    [ 6, -2, 10,  0,   0,   0],
    [-2, 10, -8,  0,   0,   0],
    [10, -8, 26,  0,   0,   0],
    [ 0,  0,  0, 18,  -6,  30],
    [ 0,  0,  0, -6,  30, -24],
    [ 0,  0,  0, 30, -24,  78],
])
I6 = sp.eye(6)
assert A**6 == I6
assert A.T * G * A == G
assert G.det() == 4_148_928

# L0=C (+) E, with C=<1,t,t^2,s> and E=<e1,e2>.
e1 = sp.Matrix([0, 0, 0, -1,  2, 1])
e2 = sp.Matrix([0, 0, 0, -2, -1, 1])
C = sp.eye(6)[:, :4]
B = C.row_join(e1).row_join(e2)
g = sp.Matrix([0, 0, 0, 0, 1, 0])       # g=s*t

assert B.det() == 3
G0 = B.T * G * B
assert G0 == G0.T
assert all(int(x) % 2 == 0 for x in G0.diagonal())
assert G0.det() == 9 * G.det()

# g belongs to L0^*: all pairings with the integral basis of L0 are integral.
pairings = B.T * G * g
assert pairings == sp.Matrix([0, 0, 0, -6, 42, -42])
assert all(x.q == 1 for x in pairings)

# The class h=[g] has exact order 3: 3g is in L0, g is not.
coords_g = B.gauss_jordan_solve(g)[0]
assert coords_g == sp.Matrix([0, 0, 0, sp.Rational(-1, 3),
                              sp.Rational(1, 3), sp.Rational(-1, 3)])
assert 3 * g == e1 - e2 - sp.eye(6)[:, 3]
assert any(x.q != 1 for x in coords_g)
assert (g.T * G * g)[0] == 30
assert (g.T * G * g)[0] % 2 == 0      # isotropic discriminant class

# Adjoining g to L0 gives the full integral lattice: replace s by g.
B_full = sp.Matrix.hstack(C[:, 0], C[:, 1], C[:, 2], g, e1, e2)
assert abs(B_full.det()) == 1

# sigma preserves L0, and sigma(h)=-h because sigma(g)+g=-e2 in L0.
def integral_L0_coordinates(v):
    c = B.gauss_jordan_solve(v)[0]
    return all(x.q == 1 for x in c)


assert all(integral_L0_coordinates((A * B)[:, j]) for j in range(6))
assert A * g + g == -e2
assert integral_L0_coordinates(A * g + g)

# ---------------------------------------------------------------------
# Integral lift to the K7 overlattice
# ---------------------------------------------------------------------
# Define the Z-linear lift F(a+b*w)=(a+b)g into O_K7.
# It is not a ring homomorphism and is not an isometry.
# Crucially, F(pi)=3g=e1-e2-s, the integral glue relation.
def lift_to_k7(x):
    return (x[0] + x[1]) * g


assert lift_to_k7(one) == g
assert lift_to_k7(w) == g
assert lift_to_k7(pi) == 3 * g
assert lift_to_k7(pi) == e1 - e2 - sp.eye(6)[:, 3]

# The lift is C6-equivariant after projection to A(L0): on generators
# F(zeta6*x)-sigma(F(x)) belongs to L0.
def integral_L0_coordinates(v):
    c = B.gauss_jordan_solve(v)[0]
    return all(x.q == 1 for x in c)


assert integral_L0_coordinates(lift_to_k7(emul(zeta6, one)) - A * lift_to_k7(one))
assert integral_L0_coordinates(lift_to_k7(emul(zeta6, w)) - A * lift_to_k7(w))

# ---------------------------------------------------------------------
# The quotient-to-glue map and its exact properties
# ---------------------------------------------------------------------
# Define Psi(a+b*w)=(a+b)h. This is additive and surjective.
# Its kernel is {a+b*w : a+b=0 mod 3}=(pi), by the exact kernel proof above.
# Thus it induces an isomorphism E/(pi) -> H=<h>.
assert ev3(one) == 1
assert ev3(w) == 1
assert ev3(pi) == 0

# C6 equivariance: zeta6 acts as -1 on E/(pi), sigma acts as -1 on H.
assert ev3(zeta6) == 2
assert A * g + g == -e2

# The chord relation must map to zero; the normalized centre segment maps to h.
assert ev3(pi) == 0
assert ev3(one) == 1

print("[Vesica] P=1+w, Q=1+w^2, P-Q=pi=1+2w, N(pi)=3")
print("[Eisenstein] det(M_pi)=3; ker(a+bw -> a+b mod 3)=(pi)")
print("[K7] g=st lies in L0*, order([g])=3, norm(g)=30 (isotropic mod 2Z)")
print("[K7] 3g=e1-e2-s; adjoining g to L0 gives a unimodular basis of O_K7")
print("[C6] zeta6 acts by -1 on E/(pi); sigma([g])=-[g]")
print("[LIFT] F(a+bw)=(a+b)st is Z-linear; F(pi)=3st=e1-e2-s")
print("[LIFT] C6-equivariant modulo L0 (exact membership checks on generators)")
print("[MAP] Psi(a+bw)=(a+b)[st] has kernel (pi)")
print("[MAP] induced E/(pi) ~= <[st]> is an exact C6-equivariant isomorphism")
print("[SCOPE] chord pi maps to glue vector 3st in O_K7 and to 0 in A(L0); centre segment 1 maps to [st].")
print("ALL T159 QUOTIENT-TO-GLUE CHECKS PASSED")
