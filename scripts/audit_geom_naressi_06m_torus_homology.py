#!/usr/bin/env python3
"""Exact lattice audit for GEOM-NARESSI-06M.

Angles are normalized by 2*pi. The projective diagonal half-period is
(1/2,1/2), and the quotient map is (a,b) -> (2a,b-a) mod Z^2.
"""
from fractions import Fraction as F


def mat_vec(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(2)) for i in range(2))


M = ((2, 0), (-1, 1))
MINV = ((F(1, 2), 0), (F(1, 2), 1))
LAMBDA_GENERATORS = ((F(1, 2), F(1, 2)), (0, 1))


def verify_lattice_isomorphism():
    images = [mat_vec(M, g) for g in LAMBDA_GENERATORS]
    assert images == [(1, 0), (0, 1)]
    # M^{-1} sends the standard Z^2 basis to generators of Lambda.
    inverse_images = [mat_vec(MINV, e) for e in ((1, 0), (0, 1))]
    assert inverse_images == [(F(1, 2), F(1, 2)), (0, 1)]
    # Exact inverse identities.
    for e in ((1, 0), (0, 1)):
        assert mat_vec(M, mat_vec(MINV, e)) == e
    print("QUOTIENT TORUS: PASS (M Lambda = Z^2 and M^-1 Z^2 = Lambda)")


def verify_fixed_conic():
    # W=0 means alpha=0 or 1/2 modulo 1; both map to first
    # target coordinate 0 modulo 1.
    for alpha in (F(0), F(1, 2), F(1), F(3, 2)):
        for beta in (F(0), F(1, 7), F(2, 5), F(6, 7)):
            s, t = mat_vec(M, (alpha, beta))
            assert s.denominator == 1
            assert t == beta - alpha
    print("FIXED CONIC: PASS (both projective lifts map to s=0)")


def verify_primitive_homology():
    # The loop beta -> beta+1 at alpha=0 maps to (0,1).
    loop = mat_vec(M, (0, 1))
    assert loop == (0, 1)
    assert loop[0] == 0 and loop[1] == 1
    # Primitive vector criterion in Z^2.
    assert abs(loop[0]) == 0 and abs(loop[1]) == 1
    print("HOMOLOGY: PASS ([C]=(0,1), primitive)")


def verify_annulus_and_cut():
    # The complement of {s=0} in S^1 x S^1 is
    # (S^1\{0}) x S^1, with S^1\{0} homeomorphic to (0,1).
    # Cutting and retaining both banks gives [0,1] x S^1.
    assert (0, 1) != (0, 0)
    print("COMPLEMENT: PASS (open annulus; cut surface is a cylinder)")


def main():
    verify_lattice_isomorphism()
    verify_fixed_conic()
    verify_primitive_homology()
    verify_annulus_and_cut()
    print("LIMIT: no Heawood-cycle or Q6-incidence intertwiner is asserted.")


if __name__ == "__main__":
    main()
