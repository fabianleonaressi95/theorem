#!/usr/bin/env python3
"""T346: rebuild the Artinian quotients and pairing for T345's D12 l.s.o.p.

All quotient and pairing calculations are over exact Q. Integral quotient
lattices are reconstructed as images of the original monomial lattices in
the rational RREF coordinates. The induced D12 actions are checked on A^1,
A^2 and A^3, and the multiplication pairing is tested equivariant with the
actual character on the one-dimensional top degree.

No T341/T343 invariant is imported or assumed to survive the change of l.s.o.p.
"""
from __future__ import annotations

from itertools import combinations, combinations_with_replacement
from math import lcm
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

from adiprasito_torus_c4_degree3_pairing import (
    D1, D2, D3, FACES, I3, I2, SIMPLEX_SETS, VID, VERTICES,
)
from t345_equivariant_lsop_d12 import audit as lsop_audit, simplicial_automorphisms


def quotient_relations(C):
    columns = {i: tuple(int(C[r, i]) for r in range(3)) for i in range(12)}
    R1 = Matrix([[columns[i][r] for i in range(12)] for r in range(3)])

    rows2 = []
    for p in range(12):
        for r in range(3):
            row = [0] * len(D2)
            for q in range(12):
                m = tuple(sorted((p, q)))
                if m in I2:
                    row[I2[m]] += columns[q][r]
            rows2.append(row)
    R2 = Matrix(rows2)

    rows3 = []
    for m in D2:
        for r in range(3):
            row = [0] * len(D3)
            for q in range(12):
                product = tuple(sorted(m + (q,)))
                if product in I3:
                    row[I3[product]] += columns[q][r]
            rows3.append(row)
    R3 = Matrix(rows3)
    return columns, R1, R2, R3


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
    return Q, free


def integral_image(Q):
    den = 1
    for x in Q:
        den = lcm(den, int(x.q))
    H = hermite_normal_form((Q * den).applyfunc(int))
    assert H.rows == H.cols and H.det() != 0
    return den, H


def multiplication_pairing(C, Q3, free1, free2):
    # The chosen triangle fixes a rational normalization of A^3.
    top = tuple(sorted((VID[(0, 0)], VID[(1, 0)], VID[(1, 1)])))
    assert top in I3
    e_top = Matrix([1 if m == top else 0 for m in D3])
    top_scale = (Q3 * e_top)[0]
    assert top_scale != 0

    Bpair = Matrix.zeros(len(free1), len(free2))
    for i, vertex in enumerate(free1):
        for j, col in enumerate(free2):
            mon = tuple(sorted(D2[col] + (vertex,)))
            if mon in I3:
                e = Matrix([1 if m == mon else 0 for m in D3])
                Bpair[i, j] = (Q3 * e)[0] / top_scale
    return Bpair, top, top_scale


def action_on_quotient(Q, free, monomials, permutation):
    T = Matrix.zeros(len(free), len(free))
    free_position = {col: i for i, col in enumerate(free)}
    for j, col in enumerate(free):
        mon = monomials[col]
        image = tuple(sorted(permutation[v] for v in mon))
        image_col = monomials.index(image)
        e = Matrix([1 if k == image_col else 0 for k in range(len(monomials))])
        coords = Q * e
        for i in range(len(free)):
            T[i, j] = coords[i]
    return T


def audit():
    lsop_result, C, orbit = lsop_audit()
    columns, R1, R2, R3 = quotient_relations(C)
    Q1, free1 = quotient_map(R1)
    Q2, free2 = quotient_map(R2)
    Q3, free3 = quotient_map(R3)

    assert R1.rank() == 3
    assert R2.shape == (36, 48)
    assert R3.shape == (144, 108)
    assert len(free1) == 9
    assert len(free2) == 15
    assert len(free3) == 1

    Bpair, top_triangle, top_scale = multiplication_pairing(C, Q3, free1, free2)
    assert Bpair.shape == (9, 15) and Bpair.rank() == 9

    # Recover the actual integral quotient lattices in rational quotient bases.
    d1, H1 = integral_image(Q1)
    d2, H2 = integral_image(Q2)
    d3, H3 = integral_image(Q3)
    assert H1.shape == (9, 9) and H2.shape == (15, 15) and H3.shape == (1, 1)
    top_generator = H3[0, 0] / d3
    top_coordinate = (Q3 * Matrix([1 if m == top_triangle else 0 for m in D3]))[0]
    top_multiplier = top_coordinate / top_generator
    L1, L2 = H1 / d1, H2 / d2
    Pq = (L1.T * Bpair * L2) * top_multiplier
    pairing_denominator = 1
    for x in Pq:
        pairing_denominator = lcm(pairing_denominator, int(x.q))
    integral_pairing = all(x.q == 1 for x in Pq)
    P = Pq.applyfunc(int) if integral_pairing else None

    # Compute all 24 induced actions on A^1, A^2, A^3.
    _, autos = simplicial_automorphisms()
    T1_mats, T2_mats, T3_scalars = [], [], []
    mon1 = D1
    for p in autos:
        T1 = action_on_quotient(Q1, free1, mon1, p)
        T2 = action_on_quotient(Q2, free2, D2, p)
        T3 = action_on_quotient(Q3, free3, D3, p)
        assert T1.det() in (1, -1)
        assert T2.det() in (1, -1)
        assert T3.det() in (1, -1)
        T1_mats.append(T1)
        T2_mats.append(T2)
        T3_scalars.append(T3[0, 0])

    top_character_values = sorted(set(T3_scalars))
    assert len(top_character_values) == 1 or len(top_character_values) == 2
    equivariance_checks = [
        T1.T * Bpair * T2 == T3[0, 0] * Bpair
        for T1, T2, T3 in zip(T1_mats, T2_mats, [
            action_on_quotient(Q3, free3, D3, p) for p in autos
        ])
    ]
    assert all(equivariance_checks)

    if integral_pairing:
        S = smith_normal_form(P, domain=ZZ)
        smith = [abs(int(S[i, i])) for i in range(9)]
        image_basis = hermite_normal_form(P)
        image_index = abs(int(image_basis.det()))
    else:
        smith = None
        image_index = None

    return {
        "T345_lsop_certificate": lsop_result["kind_kleinschmidt_l_sop"],
        "automorphism_group_order": len(autos),
        "orbit": orbit,
        "degree_one_relation_rank": R1.rank(),
        "degree_one_quotient_dimension": Q1.rows,
        "degree_two_relation_shape": R2.shape,
        "degree_two_relation_rank": R2.rank(),
        "degree_two_quotient_dimension": Q2.rows,
        "degree_three_relation_shape": R3.shape,
        "degree_three_relation_rank": R3.rank(),
        "degree_three_quotient_dimension": Q3.rows,
        "pairing_shape": Bpair.shape,
        "pairing_rank_over_Q": Bpair.rank(),
        "integral_quotient_lattice_denominators": [d1, d2, d3],
        "primitive_top_generator_in_RREF_coordinates": str(top_generator),
        "chosen_triangle_top_coordinate": str(top_coordinate),
        "top_unit_multiplier": str(top_multiplier),
        "integral_pairing_matrix": integral_pairing,
        "integral_pairing_common_denominator": pairing_denominator,
        "pairing_smith_invariants": smith,
        "pairing_image_index_in_dual_A1": image_index,
        "D12_action_count": len(autos),
        "top_character_values": [str(x) for x in top_character_values],
        "all_24_pairing_equivariance_checks": all(equivariance_checks),
        "classification": "EXACT_CERTIFICATE over Q; integral Smith data only when pairing matrix is integral",
        "old_T341_T343_invariants_reused": False,
    }


def main():
    result = audit()
    print("T346 D12-EQUIVARIANT ARTINIAN QUOTIENT AND PAIRING AUDIT")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
