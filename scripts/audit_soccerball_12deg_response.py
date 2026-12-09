#!/usr/bin/env python3
"""Exact audit of the truncated-icosahedron 12-degree curvature wedges.

All angle and counting identities are rational/integer arithmetic.
This script checks the local defect, Gauss--Bonnet sum, Euler data,
and the vertex-count normalization in f(x).
"""
from fractions import Fraction

V, E, F = 60, 90, 32
PENTAGON_ANGLE = 108
HEXAGON_ANGLE = 120
DEFECT = 360 - (PENTAGON_ANGLE + 2 * HEXAGON_ANGLE)
M = 360 // DEFECT

assert DEFECT == 12
assert M == 30
assert V == 2 * M
assert V - E + F == 2
assert V * DEFECT == 720
assert Fraction(V * DEFECT, 180) == 4  # total defect / 180 degrees = 4 pi

assert 4 * M == 2 * V == 120
assert 8 * M == 4 * V == 240

def f(x):
    x = Fraction(x)
    return Fraction(1, 2) + x / (2 * V) + x * x / (4 * V)

def f_reference(x):
    x = Fraction(x)
    return Fraction(1, 2) + x / 120 + x * x / 240

for x in (Fraction(-2), Fraction(-1), Fraction(0), Fraction(1), Fraction(2), Fraction(12)):
    assert f(x) == f_reference(x)

print("PASS: truncated-icosahedron curvature wedge audit")
print(f"local defect = {DEFECT} degrees at each of {V} vertices")
print(f"angular units per full turn = 360/{DEFECT} = {M}")
print(f"vertex count = 2*{M} = {V}")
print(f"total defect = {V * DEFECT} degrees = 4*pi")
print(f"Euler characteristic = {V}-{E}+{F} = {V-E+F}")
print(f"normalization: 120=4*{M}=2V; 240=8*{M}=4V")
for x in (0, 1, 2, 12):
    print(f"f({x}) = {f(x)} = {float(f(x)):.12g}")
print("LIMITATION: x's physical definition and Maxwell derivation remain open.")
