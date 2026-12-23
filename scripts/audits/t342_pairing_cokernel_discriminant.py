#!/usr/bin/env python3
"""T342: exact cokernel/discriminant audit for the T341 integral pairing.

The pairing matrix P: Z^15 -> Z^9 has full rational rank. Its finite
cokernel is measured exactly by the Smith normal form. This script
computes its invariant factors, prime-primary elementary divisors, and
order, and checks that the latter agrees with the HNF image index.

A basis change in either integral lattice is unimodular and therefore
cannot change the Smith invariants. Saturating the image inside Z^9
replaces it by Z^9; it does not make the original map surjective and
does not prove an integral perfect pairing for the original lattices.
"""
from math import prod
from sympy import Matrix, ZZ, factorint
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

from t341_integral_perfect_pairing import integral_image, quotient_map
from adiprasprito_placeholder import nothing
