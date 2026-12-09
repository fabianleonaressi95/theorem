#!/usr/bin/env python3
"""Exact audit: Eisenstein sublattice + isotropic glue inside O_{K_7}.

K_7 = Q(s,t), s^2 = 3, t^3 + t^2 - 2t - 1 = 0  (t = 2cos(2pi/7)).
Integral basis b = (1, t, t^2, s, s t, s t^2).

Claims verified (all exact integer/rational arithmetic):

  1. Trace form: G_ij = Tr_{K/Q}(b_i b_j) is certified INDEPENDENTLY
     by summing over the six embeddings (t -> 2cos(2 pi k/7),
     k = 1,2,3 ; s -> +-sqrt(3)) at 80 digits and rounding to Z.
     det G = 4,148,928 = 49^2 * 12^3 = disc(K_7): the power basis
     is a Z-basis of the full ring of integers (index 1).

  2. Galois action sigma: s -> -s, t -> t^2 - 2, matrix A in basis
     b satisfies A^6 = I and A^T G A = G (C6 acts by isometries).

  3. Phi_6-isotypic plane = ker(A^2 - A + I) is rank 2 with basis
     e1 = s(-1 + 2t + t^2), e2 = s(-2 - t + t^2).  The restricted
     trace form is
         G_E = [[84,-42],[-42,84]] = 42 * [[2,-1],[-1,2]],
     i.e. the quadratic form 84 (a^2 - a b + b^2): the Eisenstein
     norm scaled by 84.  sigma acts as R_E = [[0,1],[-1,1]] with
     R_E^6 = I, R_E^T G_E R_E = G_E.  The plane is saturated
     (gcd of 2x2 minors of its coordinate matrix = 1).

  4. Orthogonal complement C = <1, t, t^2, s> has Gram determinant
     7056 and E^T G C = 0 (rational orthogonal splitting).

  5. GLUE: g = s t generates the index-3 extension.  Exactly
         3 g = e1 - e2 - s,
     so g in L0^* (all pairings integral: (g,.) =
     (0,0,0,-6,30,-24) in basis b), g not in L0, class of order 3.
     Decomposition g = -s/3 + (e1 - e2)/3 has component norms
     2 and 28, total 30 = 0 mod 2: the glue class is ISOTROPIC.
     Hence O_{K_7} = { x in L0^* : [x] in <h> }, h = ([−s/3],
     [(e1−e2)/3]), and disc(O) = disc(L0)/|H|^2 =
     7056*5292/9 = 4,148,928.

OPEN (not claimed): a map sending the Vesica chord 1+2 omega
(N(1+2 omega) = 3 in Z[omega]) to the glue class h.  |h| = 3 is a
 discriminant-group ORDER while N = 3 is a NORM; identifying them
 requires an explicit integral map, not an invariant coincidence.
"""
import sympy as sp
import mpmath as mp
from itertools import product

mp.mp.dps = 80

# ---------------- exact matrices in basis b -------------------------
# b = (1, t, t^2, s, s t, s t^2)
A = sp.Matrix([[1, -2, 3, 0, 0, 0],
               [0, 0, -1, 0, 0, 0],
               [0, 1, -1, 0, 0, 0],
               [0, 0, 0, -1, 2, -3],
               [0, 0, 0, 0, 0, 1],
               [0, 0, 0, 0, -1, 1]])
G = sp.Matrix([[6, -2, 10, 0, 0, 0],
               [-2, 10, -8, 0, 0, 0],
               [10, -8, 26, 0, 0, 0],
               [0, 0, 0, 18, -6, 30],
               [0, 0, 0, -6, 30, -24],
               [0, 0, 0, 30, -24, 78]])
I6 = sp.eye(6)

# ---------------- 1. independent trace-form certification ---------
# embeddings: t_k = 2 cos(2 pi k/7), k=1,2,3 ; s = +-sqrt(3)
emb = []
for k in (1, 2, 3):
    tk = 2 * mp.cos(2 * mp.pi * k / 7)
    for sg in (1, -1):
        emb.append((tk, sg * mp.sqrt(3)))

# element coords -> value under embedding
def ev(c, tk, sk):
    # poly part: c0 + c1 t + c2 t^2 ; s-part: (c3 + c4 t + c5 t^2) * s
    p = c[0] + c[1] * tk + c[2] * tk**2
    q = c[3] + c[4] * tk + c[5] * tk**2
    return p + sk * q

maxerr = mp.mpf(0)
for i in range(6):
    for j in range(6):
        # b_i b_j coords: multiply basis elements
        ei = [1 if r == i else 0 for r in range(6)]
        ej = [1 if r == j else 0 for r in range(6)]
        # product coords via multiplication table built numerically per embedding
        tr = mp.mpf(0)
        for tk, sk in emb:
            tr += ev(ei, tk, sk) * ev(ej, tk, sk)
        err = abs(tr - mp.mpf(int(G[i, j])))
        maxerr = max(maxerr, err)
print(f"[1] trace-form check vs 6 embeddings: max |Tr - G_ij| = {mp.nstr(maxerr,3)}")
assert maxerr < mp.mpf("1e-60")
assert G.det() == 4148928 == 49**2 * 12**3
print(f"    det G = {G.det()} = 49^2*12^3  (power basis = full O_K7, index 1)")

# ---------------- 2. Galois isometry --------------------------------
assert A**6 == I6
assert A.T * G * A == G
print("[2] A^6 = I,  A^T G A = G   (C6 acts by exact isometries)")

# ---------------- 3. Eisenstein plane --------------------------------
Phi6 = A**2 - A + I6
e1 = sp.Matrix([0, 0, 0, -1, 2, 1])   # s(-1+2t+t^2)
e2 = sp.Matrix([0, 0, 0, -2, -1, 1])  # s(-2-t+t^2)
assert Phi6 * e1 == sp.zeros(6, 1) and Phi6 * e2 == sp.zeros(6, 1)
E = sp.Matrix.hstack(e1, e2)
GE = E.T * G * E
R_E = sp.Matrix([[0, 1], [-1, 1]])
assert GE == sp.Matrix([[84, -42], [-42, 84]])
assert R_E**6 == sp.eye(2) and R_E.T * GE * R_E == GE
assert A * E == E * R_E          # sigma restricts to R_E exactly
# saturation: gcd of 2x2 minors of the s-part coordinate matrix
import math
M2 = sp.Matrix([[-1, -2], [2, -1], [1, 1]])
gmin = 0
for i in range(3):
    for j in range(i + 1, 3):
        gmin = math.gcd(gmin, abs(int(M2.extract([i, j], [0, 1]).det())))
assert gmin == 1
print("[3] ker(A^2-A+I) plane: G_E = 42*[[2,-1],[-1,2]],  R_E^6=I,",
      "R_E^T G_E R_E = G_E,  A|_E = R_E,  saturated (gcd minors = 1)")
print(f"    quadratic form: 84(a^2-ab+b^2) = Eisenstein norm x 84,")
print(f"    det G_E = {GE.det()} = 42^2 * 3")

# ---------------- 4. orthogonal complement ---------------------------
C = sp.Matrix.hstack(sp.Matrix([1, 0, 0, 0, 0, 0]),
                     sp.Matrix([0, 1, 0, 0, 0, 0]),
                     sp.Matrix([0, 0, 1, 0, 0, 0]),
                     sp.Matrix([0, 0, 0, 1, 0, 0]))
GC = C.T * G * C
assert (E.T * G * C).is_zero_matrix
print(f"[4] complement C=<1,t,t^2,s>: det G_C = {GC.det()},  E^T G C = 0")

# ---------------- 5. isotropic glue of order 3 ----------------------
g = sp.Matrix([0, 0, 0, 0, 1, 0])          # s t
s = sp.Matrix([0, 0, 0, 1, 0, 0])
assert 3 * g == e1 - e2 - s                 # the gluing relation
assert g == -s / 3 + (e1 - e2) / 3
pair = (G * g)
assert all(int(pair[i]) == pair[i] for i in range(6))
assert (e1.dot(G * g), e2.dot(G * g), g.dot(G * g)) == (42, -42, 30)
n_C = sp.Rational(1, 9) * s.dot(G * s)
n_E = sp.Rational(1, 9) * (e1 - e2).dot(G * (e1 - e2))
assert (n_C, n_E, n_C + n_E) == (2, 28, 30)
assert (n_C + n_E) % 2 == 0                  # isotropic mod 2Z
# g not in L0: coords in basis (1,t,t2,s,e1,e2) have denominator 3
B = sp.Matrix.hstack(C, E)
coords = B.gauss_jordan_solve(g)[0]
assert any(sp.denom(t) == 3 for t in coords)
disc_check = GC.det() * GE.det() // 9
assert GC.det() * GE.det() == 9 * G.det()
print("[5] glue g = s t:  3g = e1-e2-s,  pairings integral,")
print(f"    (g,e1)=42, (g,e2)=-42, (g,g)=30;  components norms 2 + 28 = 30")
print(f"    class order 3, ISOTROPIC (30 = 0 mod 2);")
print(f"    O_K7 = {{x in L0* : [x] in <h>}},  disc = {GC.det()}*{GE.det()}/9")
print(f"    = {disc_check} = det G  [index-3 isotropic gluing VERIFIED]")

print("\nALL CHECKS PASSED")
print("OPEN: integral map from Vesica chord 1+2*omega (N=3) to glue")
print("class h -- norm-vs-order distinction requires an explicit map.")
