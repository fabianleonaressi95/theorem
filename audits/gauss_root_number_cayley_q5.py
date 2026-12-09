#!/usr/bin/env python3
"""Exact audit of the quartic Gauss sum and its Cayley parameter modulo 5.

Convention:
  chi(2) = i, chi(a) = 0 for 5 | a,
  tau(chi) = sum_{a mod 5} chi(a) exp(2*pi*i*a/5),
  W(chi) = tau(chi)/(i*sqrt(5)).

The fifth roots of unity are written in radicals to keep the audit exact
without asking a CAS to simplify a symbolic exponential sum.
"""
import sympy as sp

I = sp.I
r5 = sp.sqrt(5)
x = sp.Symbol("x")

# z1 = exp(2*pi*i/5), z2 = exp(4*pi*i/5), and their conjugates.
z1 = (r5 - 1) / 4 + I * sp.sqrt(10 + 2 * r5) / 4
z2 = -(r5 + 1) / 4 + I * sp.sqrt(10 - 2 * r5) / 4
z3 = sp.conjugate(z2)
z4 = sp.conjugate(z1)

# chi(1)=1, chi(2)=i, chi(3)=-i, chi(4)=-1.
tau = sp.expand(z1 + I * z2 - I * z3 - z4)
tau_expected = -sp.sqrt(10 - 2 * r5) / 2 + I * sp.sqrt(10 + 2 * r5) / 2
assert sp.simplify(tau - tau_expected) == 0
assert sp.simplify(sp.expand_complex(tau * sp.conjugate(tau)) - 5) == 0

W = sp.simplify(tau / (I * r5))
W_re = sp.sqrt(10 + 2 * r5) / (2 * r5)
W_im = sp.sqrt(10 - 2 * r5) / (2 * r5)
assert sp.simplify(W - (W_re + I * W_im)) == 0
assert sp.simplify(W_re**2 + W_im**2 - 1) == 0

kappa = sp.simplify(W_im / (1 + W_re))
kappa_expected = (sp.sqrt(10 - 2 * r5) - 2) / (r5 - 1)
assert sp.simplify(kappa - kappa_expected) == 0
assert sp.simplify(W - (1 + I * kappa_expected) / (1 - I * kappa_expected)) == 0

p = x**4 + 2*x**3 - 6*x**2 - 2*x + 1
assert sp.minimal_polynomial(kappa_expected, x) == p
assert sp.discriminant(p, x) == 32000

print("tau(chi) =", tau_expected)
print("W(chi) =", W_re + I * W_im)
print("kappa =", kappa_expected)
print("minimal polynomial =", p)
print("polynomial discriminant =", sp.discriminant(p, x))
print("numeric kappa =", sp.N(kappa_expected, 30))
print("PASS: exact q=5 Gauss-sum / root-number / Cayley audit")
