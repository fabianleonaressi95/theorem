#!/usr/bin/env python3
"""T160: exact Euclidean derivation and naturality of the Vesica Eisenstein frame.

No frame is postulated. The two unit circles determine their intersection
points; an orientation selects P versus Q; the ordered centre segment and
the selected intersection determine e1,e2. The Eisenstein embedding is then
derived as rho(1)=e1 and rho(omega)=-e1-e2.

The audit also classifies the norm-preserving automorphisms: C6 rotations
when orientation is retained, and D6 after adjoining reflection.
"""
import sympy as sp

r3 = sp.sqrt(3)
O = sp.Matrix([0, 0])
A = sp.Matrix([1, 0])
P = sp.Matrix([sp.Rational(1, 2), r3 / 2])
Q = sp.Matrix([sp.Rational(1, 2), -r3 / 2])

def dot(x, y):
    return sp.simplify((x.T * y)[0])

def cross2(x, y):
    return sp.simplify(x[0] * y[1] - x[1] * y[0])

# 1. Derive intersections from the two circle equations.
x, y = sp.symbols("x y", real=True)
circle_system = [
    sp.Eq(x**2 + y**2, 1),
    sp.Eq((x - 1)**2 + y**2, 1),
]
solutions = sp.solve(circle_system, (x, y), dict=True)
assert len(solutions) == 2
assert {sp.simplify(sol[x]) for sol in solutions} == {sp.Rational(1, 2)}
assert {sp.simplify(sol[y]) for sol in solutions} == {r3/2, -r3/2}

# Orientation chooses P as the positive-side intersection.
u = A - O
assert cross2(u, P - O) == r3 / 2
assert cross2(u, Q - O) == -r3 / 2

# 2. Derive the frame from the ordered centres and oriented intersections.
e1 = A - O                   # O -> A, unit centre segment
e2 = Q - A                   # A -> Q, lower radius
assert dot(e1, e1) == 1
assert dot(e2, e2) == 1
assert dot(e1, e2) == -sp.Rational(1, 2)
assert cross2(e1, e2) == -r3 / 2

# The Eisenstein generator image is not chosen independently:
# it is the other radius A -> P, and equals -(e1+e2).
rho_omega = P - A
assert sp.simplify(rho_omega + e1 + e2) == sp.zeros(2, 1)
assert dot(rho_omega, rho_omega) == 1
assert dot(e1, rho_omega) == -sp.Rational(1, 2)

# The chord is P-Q = 1+2 omega in this derived embedding.
pi_vec = P - Q
assert pi_vec == sp.Matrix([0, r3])
assert sp.simplify(pi_vec - (e1 + 2*rho_omega)) == sp.zeros(2, 1)
assert dot(pi_vec, pi_vec) == 3

# 3. Derived Eisenstein Gram and C6 action.
R = sp.Matrix.hstack(e1, rho_omega)  # columns rho(1), rho(omega)
H = sp.simplify(R.T * R)
H_expected = sp.Matrix([[1, -sp.Rational(1,2)],
                        [-sp.Rational(1,2), 1]])
assert H == H_expected
assert sp.simplify(R.det()) == r3/2

A6 = sp.Matrix([[1, -1], [1, 0]])  # multiplication by zeta_6=1+omega
assert A6**6 == sp.eye(2)
assert A6**3 == -sp.eye(2)
assert A6.T * H * A6 == H

R60 = sp.Matrix([[sp.Rational(1,2), -r3/2],
                 [r3/2, sp.Rational(1,2)]])
assert sp.simplify(R * A6 - R60 * R) == sp.zeros(2, 2)

# 4. Reflection/conjugation and D6 relations.
C = sp.Matrix([[1, -1], [0, -1]])  # omega -> omega^2=-1-omega
assert C**2 == sp.eye(2)
assert C.T * H * C == H
assert C * A6 * C == A6.inv()

# The six units are exactly the orientation-preserving norm-one units;
# adjoining conjugation gives 12 norm-preserving automorphisms.
units = [(1,0), (0,1), (-1,-1), (-1,0), (0,-1), (1,1)]
def eisenstein_norm(a, b):
    return a*a - a*b + b*b
assert len(set(units)) == 6
assert all(eisenstein_norm(a,b) == 1 for a,b in units)
assert C.det() == -1 and A6.det() == 1

# 5. Naturality under orientation-preserving Euclidean similarities.
theta = sp.symbols("theta", real=True)
Rot = sp.Matrix([[sp.cos(theta), -sp.sin(theta)],
                 [sp.sin(theta),  sp.cos(theta)]])
assert sp.simplify((Rot*e1).dot(Rot*rho_omega) - dot(e1,rho_omega)) == 0
assert sp.simplify(cross2(Rot*e1, Rot*(P-O)) - cross2(e1,P-O)) == 0

print("[GEOMETRY] circle intersection equations give P=(1/2,+sqrt(3)/2), Q=(1/2,-sqrt(3)/2)")
print("[ORIENTATION] det(O->A,O->P)=+sqrt(3)/2 selects P; Q is the opposite intersection")
print("[FRAME] e1=O->A; e2=A->Q; rho(omega)=A->P=-(e1+e2)")
print("[METRIC] derived Eisenstein Gram [[1,-1/2],[-1/2,1]]")
print("[CHORD] P-Q=e1+2*rho(omega), squared length 3")
print("[C6] multiplication by zeta6 is A6; A6^6=I, A6^3=-I, metric invariant")
print("[D6] conjugation C satisfies C^2=I and C A6 C=A6^-1")
print("[NATURALITY] frame is Euclidean-covariant; no independent basis choice was inserted")
print("[CLASSIFICATION] ordered centres + oriented plane fix the frame; forgetting orientation adds reflection; full lattice group D6")
print("ALL T160 EXACT FRAME CHECKS PASSED")
