#!/usr/bin/env python3
"""Exact symbolic audit: Kathara stage, quaternion lift, Ferraris field, pole pairs."""
import sympy as sp

t, Bm, omega = sp.symbols("t Bm omega", real=True)
sqrt2 = sp.sqrt(2)

T = sp.Matrix([[1, 1], [-1, 1]])
R_m45 = sp.Matrix([[sp.sqrt(2)/2, sp.sqrt(2)/2],
                   [-sp.sqrt(2)/2, sp.sqrt(2)/2]])
R_m90 = sp.Matrix([[0, 1], [-1, 0]])

assert sp.simplify(T - sqrt2 * R_m45) == sp.zeros(2)
assert T.T * T == 2 * sp.eye(2)
assert T.det() == 2
assert T**2 == 2 * R_m90

# Quaternion represented as (scalar, k-component), with k^2 = -1.
def qmul(a, b):
    return (sp.simplify(a[0]*b[0] - a[1]*b[1]),
            sp.simplify(a[0]*b[1] + a[1]*b[0]))

q45 = (sp.cos(sp.pi/8), -sp.sin(sp.pi/8))
q90 = qmul(q45, q45)
assert sp.simplify(q90[0] - sp.sqrt(2)/2) == 0
assert sp.simplify(q90[1] + sp.sqrt(2)/2) == 0
q180 = qmul(q90, q90)
assert sp.simplify(q180[0]) == 0
assert sp.simplify(q180[1] + 1) == 0

axes = [sp.Integer(0), 2*sp.pi/3, 4*sp.pi/3]
B = sp.zeros(2, 1)
B_reverse = sp.zeros(2, 1)
for a in axes:
    n = sp.Matrix([sp.cos(a), sp.sin(a)])
    B += Bm * sp.cos(omega*t - a) * n
    B_reverse += Bm * sp.cos(omega*t + a) * n

expected = sp.Matrix([sp.Rational(3, 2)*Bm*sp.cos(omega*t),
                      sp.Rational(3, 2)*Bm*sp.sin(omega*t)])
expected_reverse = sp.Matrix([sp.Rational(3, 2)*Bm*sp.cos(omega*t),
                              -sp.Rational(3, 2)*Bm*sp.sin(omega*t)])
assert all(sp.trigsimp(x) == 0 for x in B - expected)
assert all(sp.trigsimp(x) == 0 for x in B_reverse - expected_reverse)

# Four poles: p=2, so 90 mechanical degrees maps to 180 electrical degrees.
p = sp.Integer(2)
delta_theta_m = -sp.pi/2
delta_theta_e = sp.simplify(p * delta_theta_m)
assert delta_theta_e == -sp.pi

print("PASS: Kathara similarity, quaternion lift, Ferraris field, phase reversal, P=4 angle map")
