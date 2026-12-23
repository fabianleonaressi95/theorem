#!/usr/bin/env python3
"""T341: exact integral perfect-pairing and hyperbolic splitting audit.

Builds the actual integral quotient lattices in degrees 1, 2 and 3 from
the monomial lattices, then tests whether the induced Adiprasito pairing
B^1 x (A^2/Soc^2) -> A^3 is perfect over Z. If it is unimodular, the
marked pair (u,beta) with pairing one gives an integral hyperbolic plane
and a direct orthogonal summand.

All calculations use exact rational/integer arithmetic.
"""
from math import lcm
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

from adiprasito_torus_c4_degree3_pairing import (
    D3, I3, VID, degree2_relations, degree3_relations, theta_matrix
)
from t326_rank_one_paired_subquotient import build_adiprasito_pairing
from t340_integral_carrier_lattice import BETA


def quotient_map(R):
    Rr, pivots = R.rref()
    free = [j for j in range(R.cols) if j not in pivots]
    Q = Matrix.zeros(len(free), R.cols)
    for j in range(R.cols):
        v = Matrix([[1 if k == j else 0 for k in range(R.cols)]])
        for i, pivot in enumerate(pivots):
            coeff = v[0, pivot]
            if coeff:
                v -= coeff * Rr[i, :]
        assert all(v[0, p] == 0 for p in pivots)
        for i, col in enumerate(free):
            Q[i, j] = v[0, col]
    return Q


def integral_image(Q):
    den = 1
    for x in Q:
        den = lcm(den, int(x.q))
    H = hermite_normal_form((Q * den).applyfunc(int))
    assert H.rows == H.cols and H.det() != 0
    return den, H


def main():
    _, _, B = build_adiprasito_pairing()
    R1 = theta_matrix()
    R2 = degree2_relations()
    R3 = degree3_relations()

    Q1, Q2, Q3 = quotient_map(R1), quotient_map(R2), quotient_map(R3)
    d1, H1 = integral_image(Q1)
    d2, H2 = integral_image(Q2)
    d3, H3 = integral_image(Q3)

    # Integral quotient lattices in the rational RREF coordinates.
    L1, L2 = H1 / d1, H2 / d2
    top_generator = H3[0, 0] / d3
    assert H3.shape == (1, 1) and top_generator != 0

    # B is normalized so the chosen triangle [v0*v1*u1] is the unit
    # of A^3. Convert that normalization to the primitive generator of
    # the actual integral top quotient lattice. If [triangle] = k*g,
    # a pairing value measured in triangle units must be multiplied by k.
    top_triangle = tuple(sorted((VID[(0, 0)], VID[(1, 0)], VID[(1, 1)])))
    top_vector = Matrix([1 if m == top_triangle else 0 for m in D3])
    top_class_coordinate = (Q3 * top_vector)[0]
    assert top_class_coordinate != 0
    top_unit_multiplier = top_class_coordinate / top_generator
    assert top_unit_multiplier.q == 1, (
        "chosen top triangle is not an integral multiple of the primitive "
        "top quotient generator", top_unit_multiplier
    )

    # Pairing matrix in the actual integral bases and primitive top unit.
    Pq = (L1.T * B * L2) * top_unit_multiplier
    assert all(x.q == 1 for x in Pq), ("pairing not integral", Pq)
    P = Pq.applyfunc(int)
    assert P.shape == (9, 15) and P.rank() == 9

    # The image of B2 in the integral dual lattice B1^*.
    image_basis = hermite_normal_form(P)
    assert image_basis.shape == (9, 9)
    image_index = abs(int(image_basis.det()))
    S = smith_normal_form(P, domain=ZZ)
    invariants = [abs(int(S[i, i])) for i in range(9)]
    assert all(d > 0 for d in invariants)

    # Marked u is the first free A1 quotient coordinate; beta is the
    # exact T336 representative. Express both in the actual lattices.
    u = Matrix([1] + [0] * 8)
    u_coords_q = H1.inv() * (d1 * u)
    beta_coords_q = H2.inv() * (d2 * BETA)
    assert all(x.q == 1 for x in u_coords_q)
    assert all(x.q == 1 for x in beta_coords_q)
    u_coords = u_coords_q.applyfunc(int)
    beta_coords = beta_coords_q.applyfunc(int)

    marked_pairing = (u_coords.T * P * beta_coords)[0]

    # Pairing is perfect exactly when image(B2 -> B1*) has index one.
    perfect = image_index == 1 and invariants == [1] * 9

    print("T341 INTEGRAL PERFECT-PAIRING AUDIT")
    print(f"degree_one_relation_rank={R1.rank()}; quotient_rank={Q1.rows}")
    print(f"degree_two_relation_rank={R2.rank()}; quotient_rank={Q2.rows}")
    print(f"degree_three_relation_rank={R3.rank()}; quotient_rank={Q3.rows}")
    print(f"integral_lattice_denominators={(d1, d2, d3)}")
    print(f"primitive_top_generator_in_RREF_coordinates={top_generator}")
    print(f"chosen_top_triangle_coordinate={top_class_coordinate}")
    print(f"top_unit_multiplier={top_unit_multiplier}")
    print(f"integral_pairing_matrix_shape={P.shape}")
    print(f"pairing_smith_invariants={invariants}")
    print(f"pairing_image_index_in_dual_B1={image_index}")
    print(f"pairing_is_perfect_over_Z={perfect}")
    print(f"marked_u_integral_coordinates={list(u_coords)}")
    print(f"marked_beta_integral_coordinates={list(beta_coords)}")
    print(f"marked_pairing_in_integral_top_generator={marked_pairing}")
    print(f"marked_plane_is_integral_hyperbolic={abs(int(marked_pairing)) == 1}")
    print(f"full_integral_symplectic_splitting_certified={perfect and abs(int(marked_pairing)) == 1}")
    print("PASS")


if __name__ == "__main__":
    main()
