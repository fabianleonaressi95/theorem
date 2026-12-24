#!/usr/bin/env python3
"""Exact reduced variation using the covariant scalar-torsion convention.

For the coframe diag(N,1,H1,H2), the convention T=(1/2)T^rho_mu_nu
S_rho^mu_nu gives T=-2(ab+A(a+b)).
"""
import sympy as sp

l = sp.symbols("l", real=True)
N, H1, H2, phi = (sp.Function(name) for name in ("N", "H1", "H2", "phi"))
n, h1, h2, ph = N(l), H1(l), H2(l), phi(l)
A, a, b = sp.diff(n, l) / n, sp.diff(h1, l) / h1, sp.diff(h2, l) / h2
M = sp.symbols("M", positive=True)
F = sp.Function("F")(ph)
V = sp.Function("V")(ph)
T = -2 * (a*b + A*(a+b))
L = n*h1*h2*((M**2/2 + F)*T - sp.diff(ph, l)**2/2 - V)


def euler_lagrange(q):
    return sp.diff(L, q) - sp.diff(sp.diff(L, sp.diff(q, l)), l)


actual = [sp.simplify(euler_lagrange(q)/(n*h1*h2)) for q in (n, h1, h2, ph)]
Fp, Vp = sp.diff(F, ph), sp.diff(V, ph)
phip = sp.diff(ph, l)
targets = [
    ((M**2+2*F)*(sp.diff(a,l)+a**2+sp.diff(b,l)+b**2+a*b)
      + 2*Fp*phip*(a+b) - V - phip**2/2)/n,
    ((M**2+2*F)*(sp.diff(A,l)+A**2+sp.diff(b,l)+b**2+A*b)
      + 2*Fp*phip*(A+b) - V - phip**2/2)/h1,
    ((M**2+2*F)*(sp.diff(A,l)+A**2+sp.diff(a,l)+a**2+A*a)
      + 2*Fp*phip*(A+a) - V - phip**2/2)/h2,
    sp.diff(ph,l,2)+(A+a+b)*phip - Vp + Fp*T,
]
residuals = [sp.simplify(x-y) for x,y in zip(actual, targets)]
assert all(x == 0 for x in residuals), residuals

print("PASS: exact reduced Euler–Lagrange equations with covariant T convention.")
print("CONVENTION: T=-2(ab+A(a+b)); full covariant equations audited separately.")
