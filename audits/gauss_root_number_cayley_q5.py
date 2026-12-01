#!/usr/bin/env python3
"""Exact audit of the quartic Gauss sum and its Cayley parameter modulo 5.

Convention:
  chi(2) = i, chi(a) = 0 for 5 | a,
  tau(chi) = sum_{a mod 5} chi(a) exp(2*pi*i*a/5),
  W(chi) = tau(chi)/(i*sqrt(5)).
"""
import sympy as sp

I = sp.I
zeta = sp.exp(2 * sp.pi * I / 5)
sqrt5 = sp.sqrt(5)
chi = {0: 0, 1: 1, 2: I, 3: -I, 4: -1}

tau = sp.simplify(sum(chi[a] * zeta**a for a in range(5)))
tau_expected = -sp.sqrt(10 - 2 * sqrt5) / 2 + I * sp.sqrt(10 + 2 * sqrt5) / 2
W = sp.simplify(tau / (I * sqrt5))
kappa = sp.simplify(sp.im(W) / (1 + sp.re(W)))
kappa_expected = (sp.sqrt(10 - 2 * sqrt5) - 2) / (sqrt5 - 1)
minimal_polynomial = sp.expand(sp.minimal_polynomial(kappa_expected, sp.Symbol("x")))

assert sp.simplify(tau - tau_expected) == 0
assert sp.simplify(sp.Abs(tau)**2 - 5) == 0
assert sp.simplify(sp.re(W)**2 + sp.im(W)**2 - 1) == 0
assert sp.simplify(kappa - kappa_expected) == 0
assert sp.simplify(W - (1 + I * kappa_expected) / (1 - I * kappa_expected)) == 0
assert minimal_polynomial == sp.Symbol("x")**4 + 2*sp.Symbol("x")**3 - 6*sp.Symbol("x")**2 - 2*sp.Symbol("x") + 1

print("tau(chi) =", tau_expected)
print("W(chi) =", sp.simplify(W))
print("kappa =", kappa_expected)
print("minimal polynomial =", minimal_polynomial)
print("numeric kappa =", sp.N(kappa_expected, 30))
print("PASS: exact q=5 Gauss-sum / root-number / Cayley audit")
