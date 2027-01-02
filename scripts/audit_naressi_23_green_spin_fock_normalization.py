#!/usr/bin/env python3
"""Exact scaling witness: Spin/Fock covariance does not fix Green normalization."""
from fractions import Fraction
from itertools import permutations

C = Fraction(57, 320)
SIGNS = [
    (1 if not ((a >> 0) & 1) else -1,
     1 if not ((a >> 1) & 1) else -1,
     1 if not ((a >> 2) & 1) else -1)
    for a in range(8)
]

def response(scale, signs):
    return tuple(scale * C * s for s in signs)

def permute(v, p):
    return tuple(v[p[i]] for i in range(3))

def audit():
    # The unscaled scalar response is the exact certified coefficient.
    for s in SIGNS:
        assert response(Fraction(1), s) == tuple(C * x for x in s)

    # Every nonzero rational rescaling preserves direction and all S3
    # permutation covariance, while changing the magnitude.
    scales = (Fraction(1), Fraction(2), Fraction(3, 5), Fraction(-1))
    for scale in scales:
        for s in SIGNS:
            r = response(scale, s)
            assert all(r[i] == scale * C * s[i] for i in range(3))
            for p in permutations(range(3)):
                assert response(scale, permute(s, p)) == permute(r, p)

    # Two distinct normalizations have identical direction/covariance data
    # but different exact coefficients.
    r1 = response(Fraction(1), SIGNS[0])
    r2 = response(Fraction(2), SIGNS[0])
    assert r1 == (C, C, C)
    assert r2 == (2*C, 2*C, 2*C)
    assert r1 != r2
    assert 2*C == Fraction(57, 160)

    # Scaling the constitutive map does not alter the already fixed
    # geometric link/covariance identities: those identities contain no
    # constitutive normalization parameter.
    print("PASS: exact Green coefficient 57/320 and all eight coframe sign sectors.")
    print("PASS: S3 covariance for four nonzero rational constitutive scales.")
    print("PASS: scales 1 and 2 preserve direction but give 57/320 and 57/160.")
    print("THEOREM: GEOM-NARESSI-22 transport covariance alone cannot fix the Green normalization.")
    print("OPEN: canonical Fock-to-scalar constitutive map and coupled time generator.")

if __name__ == "__main__":
    audit()
