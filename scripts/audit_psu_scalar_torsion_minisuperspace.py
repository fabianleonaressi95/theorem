#!/usr/bin/env python3
"""Exact minisuperspace variation of a nonminimally coupled scalar–torsion model.

Convention: T = 2(ab + A(a+b)) for the diagonal proper-distance coframe.
This is a symmetry-reduced audit only; it is not the full covariant tetrad system.
"""
import sympy as sp

l = sp.symbols("l", real=True)
N, H1, H2, phi = (sp.Function(name) for name in ("N", "H1", "H2", "phi"))
n, h1, h2, ph = N(l), H1(l), H2(l), phi(l)
A, a, b = sp.diff(n, l) / n, sp.diff(h1, l) / h1, sp.diff(h2, l) / h2
M = sp.symbols("M", positive=True)
F = sp.Function("F")(ph)
V = sp.Function("V")(ph)
T = 2 * (a*b + A*(a+b))
L = n*h1*h2*((M**2/2 + F)*T - sp.diff(ph, l)**2/2 - V)


def euler_lagrange(q):
    return sp.diff(L, q) - sp.diff(sp.diff(L, sp.diff(q, l)), l)


actual = [sp.simplify(euler_lagrange(q)/(n*h1*h2)) for q in (n, h1, h2, ph)]
Fp, Vp = sp.diff(F, ph), sp.diff(V, ph)
phip = sp.diff(ph, l)
targets = [
    -((M**2+2*F)*(sp.diff(a,l)+a**2+sp.diff(b,l)+b**2+a*b)
      + 2*Fp*phip*(a+b) + V + phip**2/2)/n,
    -((M**2+2*F)*(sp.diff(A,l)+A**2+sp.diff(b,l)+b**2+A*b)
      + 2*Fp*phip*(A+b) + V + phip**2/2)/h1,
    -((M**2+2*F)*(sp.diff(A,l)+A**2+sp.diff(a,l)+a**2+A*a)
      + 2*Fp*phip*(A+a) + V + phip**2/2)/h2,
    sp.diff(ph,l,2)+(A+a+b)*phip - Vp + Fp*T,
]
residuals = [sp.simplify(x-y) for x,y in zip(actual, targets)]
assert all(x == 0 for x in residuals), residuals

# Constant F must reduce to the diagonal TEGR minisuperspace equations:
constant_F = sp.symbols("F0", real=True)
for i in range(3):
    reduced = sp.simplify(targets[i].subs({F: constant_F, Fp: 0}))
    assert sp.diff(reduced, sp.diff(ph,l)) == 0

print("PASS: exact reduced Euler–Lagrange equations for N, H1, H2, phi.")
print("CONVENTION: T=2(ab+A(a+b)); full covariant tetrad/spin-connection equations remain unaudited.")
