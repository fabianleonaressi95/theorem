#!/usr/bin/env python3
"""Exact q=13 quartic Gauss-phase audit in Q(zeta_52).

Convention:
  2 is a primitive root mod 13;
  chi(2)=i, so chi is primitive quartic and odd;
  tau=sum_{a mod 13} chi(a) exp(2*pi*i*a/13);
  W=tau/(i*sqrt(13));
  kappa=Im(W)/(1+Re(W)).

All calculations below take place exactly in Q[z]/(Phi_52(z)).
The resultant certifies the quartic polynomial; a numerical check only
selects the positive real conjugate associated with this convention.
"""
from __future__ import annotations

import sympy as sp
from sympy.polys.numberfields import round_two

z, y, x = sp.symbols("z y x")
Phi = sp.cyclotomic_poly(52, z)
modulus = sp.Poly(Phi, z, domain=sp.QQ)


def reduce(expr):
    return sp.rem(
        sp.Poly(sp.expand(expr), z, domain=sp.QQ), modulus
    ).as_expr()


# z = exp(2*pi*i/52), so i=z^13 and z^4=exp(2*pi*i/13).
i = z**13
legendre = lambda a: 1 if pow(a % 13, 6, 13) == 1 else -1
sqrt13 = reduce(sum(legendre(a) * z**(4*a) for a in range(1, 13)))
assert reduce(sqrt13**2) == 13

# 2 is primitive modulo 13. chi(2^k)=i^k.
tau = reduce(sum(z**(13*k + 4*pow(2, k, 13)) for k in range(12)))
W = reduce(tau * sp.invert(i * sqrt13, Phi, z))
Wbar = reduce(W.subs(z, z**51))
assert reduce(W * Wbar) == 1

# For |W|=1, Cayley coordinate kappa=Im(W)/(1+Re(W))
# equals (W-Wbar)/(i*(2+W+Wbar)).
numerator = reduce(W - Wbar)
denominator = reduce(i * (2 + W + Wbar))
assert sp.gcd(
    sp.Poly(denominator, z, domain=sp.QQ), modulus
).degree() == 0

p13 = y**4 - 6*y**3 - 6*y**2 + 6*y + 1
resultant = sp.resultant(Phi, sp.expand(denominator*y - numerator), z)
assert sp.factor(resultant) == sp.Rational(2**24, 13**6) * p13**6
assert sp.Poly(p13, y).is_irreducible

# Field invariants: polynomial discriminant vs number-field discriminant.
p13x = x**4 - 6*x**3 - 6*x**2 + 6*x + 1
poly_disc = sp.discriminant(p13x, x)
_, field_disc = round_two(sp.Poly(p13x, x))
assert poly_disc == 562432
assert field_disc == 35152
assert poly_disc == 16 * field_disc
G13, _ = sp.polys.numberfields.galois_group(p13x, x)
assert G13.order() == 4 and G13.is_cyclic
assert field_disc == 13 * 52**2

# Numerical branch identification is only a label, not the proof.
znum = sp.exp(2*sp.pi*sp.I/52)
taunum = sum(
    sp.I**k * znum**(4*pow(2, k, 13)) for k in range(12)
)
Wnum = complex(sp.N(taunum / (sp.I*sp.sqrt(13)), 40))
kappanum = Wnum.imag / (1 + Wnum.real)
assert abs(kappanum - 0.7420559691808208) < 1e-14

print("PASS: exact quartic Gauss sum in Q(zeta_52)")
print("PASS: |W|=1 and exact Cayley resultant")
print("MINPOLY: X^4 - 6 X^3 - 6 X^2 + 6 X + 1")
print("GALOIS: C4; unique quadratic subfield Q(sqrt(13))")
print("DISCRIMINANTS: polynomial 562432; field 35152 = 13*52^2")
print("CONDUCTOR: 52 (conductor-discriminant formula)")
print("KAPPA13 positive real conjugate =", format(kappanum, ".16f"))
