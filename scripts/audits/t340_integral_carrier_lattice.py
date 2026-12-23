#!/usr/bin/env python3
"""T340: exact integral-lattice audit for the T326 marked Hesse carrier.

This audit distinguishes the integral quotient lattice from the rational
RREF coordinate space. It computes the Smith invariants of the degree-two
Artinian relation lattice, the image lattice in the 15-dimensional quotient
coordinates, and the saturation/primitive status of the T336 marked beta.

It deliberately does not infer a full integral symplectic splitting from
the rank-two calculation.
"""
from functools import reduce
from math import gcd, lcm
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

from adiprasito_torus_c4_degree3_pairing import D2, degree2_relations
from t326_rank_one_paired_subquotient import build_adiprasito_pairing

BETA = Matrix([
    0, 72, 100, 0, 48, 60, -7, 8, 0, 0, 0, 0, 39, 0, 0
])


def quotient_coordinate_matrix():
    R2 = degree2_relations()
    R2r, pivots = R2.rref()
    free = [j for j in range(R2.cols) if j not in pivots]
    assert R2.shape == (36, 48)
    assert R2.rank() == 33 and len(free) == 15

    # Columns give the rational quotient coordinates of each integral
    # degree-two monomial. This is the map Z^48 -> Q^15, not Z^15 -> Q^15.
    Qmap = Matrix.zeros(15, 48)
    for j in range(48):
        v = Matrix([[1 if k == j else 0 for k in range(48)]])
        for row_index, pivot in enumerate(pivots):
            coeff = v[0, pivot]
            if coeff:
                v -= coeff * R2r[row_index, :]
        assert all(v[0, p] == 0 for p in pivots)
        for i, col in enumerate(free):
            Qmap[i, j] = v[0, col]
    return R2, Qmap


def integer_image_lattice(Qmap):
    den = 1
    for x in Qmap:
        den = lcm(den, int(x.q))
    scaled = (Qmap * den).applyfunc(int)
    H = hermite_normal_form(scaled)
    assert H.shape == (15, 15) and H.det() != 0
    return den, H


def main():
    free1, free2, B = build_adiprasito_pairing()
    R2, Qmap = quotient_coordinate_matrix()
    assert len(free2) == 15
    assert B.shape == (9, 15) and B.rank() == 9
    assert B * BETA == Matrix([1] + [0] * 8)

    # Smith invariants of the integral relation sublattice in Z^48.
    S = smith_normal_form(R2, domain=ZZ)
    smith = [abs(int(S[i, i])) for i in range(min(S.rows, S.cols))
             if S[i, i] != 0]
    torsion = [d for d in smith if d > 1]

    # The actual free quotient lattice in RREF coordinates is the image
    # of Z^48 under Qmap. Compute a basis and coordinates of beta in it.
    den, H = integer_image_lattice(Qmap)
    beta_scaled = den * BETA
    lattice_coordinates = H.inv() * beta_scaled
    assert all(x.q == 1 for x in lattice_coordinates)
    coords = [int(x) for x in lattice_coordinates]
    content = reduce(gcd, (abs(x) for x in coords), 0)
    assert content > 0

    # Saturation index of Z*beta in its rational line inside the actual
    # quotient lattice equals the gcd/content of its lattice coordinates.
    primitive = (content == 1)
    pairing = B * BETA

    print("T340 INTEGRAL CARRIER LATTICE AUDIT")
    print(f"degree2_relation_matrix={R2.shape}; rank_Q={R2.rank()}")
    print(f"smith_nonzero_invariants={smith}")
    print(f"degree2_quotient_torsion_invariants={torsion}")
    print(f"quotient_coordinate_denominator={den}")
    print(f"integral_quotient_lattice_basis_det_abs={abs(int(H.det()))}")
    print(f"beta_lattice_coordinates={coords}")
    print(f"beta_primitive_in_integral_quotient_lattice={primitive}")
    print(f"beta_line_saturation_index={content}")
    print(f"B_beta={list(pairing)}")
    print("STATUS: exact arithmetic audit of degree-two lattice and marked beta")
    print("BOUNDARY: no full ambient integral symplectic splitting is inferred")
    print("PASS")


if __name__ == "__main__":
    main()
