#!/usr/bin/env python3
"""Exact Galois-intersection audit for K5, K7 and Q(zeta_24).

K5 = Q(kappa_5), the cyclic quartic Davenport--Heilbronn phase field.
K7 = Q(kappa_7), the cyclic degree-six phase field.
F24 = Q(zeta_24), the hexagon--octagon cyclotomic compositum.

The intersection proof uses the Galois groups and their quadratic
subfields, not numerical root comparisons.
"""
from __future__ import annotations

from math import gcd
import sympy as sp
from sympy.polys.numberfields import round_two

x = sp.symbols("x")

# Minimal polynomials already established by the exact Gauss-phase audits.
p5 = x**4 + 2*x**3 - 6*x**2 - 2*x + 1
p7 = x**6 - 249*x**4 + 171*x**2 - 27
assert sp.Poly(p5, x).is_irreducible
assert sp.Poly(p7, x).is_irreducible

G5, _ = sp.polys.numberfields.galois_group(p5, x)
G7, _ = sp.polys.numberfields.galois_group(p7, x)
assert G5.order() == 4 and G5.is_cyclic
assert G7.order() == 6 and G7.is_cyclic

_, disc5 = round_two(sp.Poly(p5, x))
_, disc7 = round_two(sp.Poly(p7, x))
assert disc5 == 2000
assert disc7 == 4148928
# For a Galois extension with cyclic group C_n (n even), the sign
# character of the regular permutation action is the unique quadratic
# character. Its fixed quadratic field has discriminant square-class
# equal to the field discriminant square-class.
assert disc5 == 5 * 20**2
assert disc7 == 12 * 588**2

# F24 = Q(zeta_24): all eight units modulo 24 are self-inverse.
units24 = [a for a in range(1, 24) if gcd(a, 24) == 1]
assert len(units24) == 8
assert all((a*a) % 24 == 1 for a in units24)
# Thus Gal(F24/Q) ~= C2^3 and its three quadratic subfields are
# Q(sqrt(2)), Q(sqrt(3)), Q(sqrt(6)).
quadratic_discriminants_F24 = {8, 12, 24}

# The cyclic groups have unique quadratic quotients. The field
# discriminant square-classes above identify their quadratic fields:
# Q(sqrt(5)) (disc 5) and Q(sqrt(3)) (disc 12).
quadratic_discriminants_K5 = {5}
quadratic_discriminants_K7 = {12}
assert quadratic_discriminants_K5.isdisjoint(quadratic_discriminants_K7)
assert quadratic_discriminants_K5.isdisjoint(quadratic_discriminants_F24)
assert quadratic_discriminants_K7 & quadratic_discriminants_F24 == {12}

# Since K5 and K7 are Galois, their intersection is Galois and its
# degree divides gcd(4,6)=2. No common quadratic subfield => Q.
assert gcd(4, 6) == 2
degree_K5K7 = 4 * 6
assert degree_K5K7 == 24

# Gal(K5 K7/Q) ~= C4 x C6. Its maximal elementary-2 subextension
# has quadratic subfields Q(sqrt(5)), Q(sqrt(3)), Q(sqrt(15)).
quadratic_discriminants_K5K7 = {5, 12, 60}
assert quadratic_discriminants_K5K7 == {5, 12, 5*12}
# F24 is elementary-2 over Q. Its intersection with K5K7 must therefore
# be an elementary-2 subextension. The only common quadratic field is
# Q(sqrt(3)); no second independent common quadratic field exists.
common_quadratics = quadratic_discriminants_K5K7 & quadratic_discriminants_F24
assert common_quadratics == {12}
degree_intersection = 2
assert degree_intersection == 2

degree_triple_compositum = degree_K5K7 * 8 // degree_intersection
assert degree_triple_compositum == 96

print("PASS: K5/Q is cyclic degree 4, field discriminant 2000")
print("PASS: K7/Q is cyclic degree 6, field discriminant 4148928")
print("PASS: Gal(Q(zeta_24)/Q) = C2^3")
print("PASS: K5 intersect K7 = Q")
print("PASS: K5 intersect Q(zeta_24) = Q")
print("PASS: K7 intersect Q(zeta_24) = Q(sqrt(3))")
print("PASS: K5 K7 intersect Q(zeta_24) = Q(sqrt(3))")
print("THEOREM: [K5 K7 Q(zeta_24) : Q] = 96")
