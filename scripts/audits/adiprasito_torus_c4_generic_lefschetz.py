#!/usr/bin/env python3
"""Exact generic Lefschetz witness for the 4x3 toroidal C4 example.

For this closed triangulated surface M (so d=3), the k=1 Lefschetz map
is multiplication by ell: B^1(M) -> B^2(M).  The script certifies that
the degree-one interior socle vanishes, hence B^1=A^1.  The exact
multiplication pairing A^1 x A^2 -> A^3 identifies B^2 with the dual
of A^1.  Thus this map is an isomorphism iff Q_ell(a,b)=deg(a*b*ell)
is nonsingular on A^1.

All calculations are over Q. A single nonsingular rational witness
proves that the determinant polynomial is not identically zero, hence
the Lefschetz condition holds on a Zariski-open dense set of ell.
Requires SymPy.
"""
from sympy import Matrix

from adiprasito_torus_c4_degree3_pairing import (
    D1, D2, D3, I2, I3, VID, degree2_relations, degree3_relations,
    quotient_coordinates, theta_matrix,
)


def main():
    T1 = theta_matrix()
    _, piv1 = T1.rref()
    free1 = [j for j in range(T1.cols) if j not in piv1]
    assert T1.rank() == 3 and len(free1) == 9

    R2 = degree2_relations()
    R2r, piv2 = R2.rref()
    free2 = [j for j in range(R2.cols) if j not in piv2]
    assert R2.shape == (36, 48) and R2.rank() == 33
    assert len(free2) == 15

    # B^1=A^1: the degree-one interior socle consists of classes killed
    # by every degree-one generator. Build that multiplication map exactly.
    socle1_map = Matrix.zeros(len(free1) * len(free2), len(free1))
    for a_idx, a_vertex in enumerate(free1):
        for b_idx, b_vertex in enumerate(free1):
            mon = tuple(sorted((a_vertex, b_vertex)))
            if mon in I2:
                e = [0] * len(D2)
                e[I2[mon]] = 1
                coords = quotient_coordinates(R2r, piv2, e)
            else:
                coords = [0] * len(free2)
            for q, value in enumerate(coords):
                socle1_map[b_idx * len(free2) + q, a_idx] = value
    assert socle1_map.shape == (len(free1) * len(free2), len(free1))
    assert socle1_map.rank() == 9
    assert socle1_map.nullspace() == []

    R3 = degree3_relations()
    R3r, piv3 = R3.rref()
    free3 = [j for j in range(R3.cols) if j not in piv3]
    assert R3.shape == (144, 108) and R3.rank() == 107
    assert len(free3) == 1

    top = tuple(sorted((VID[(0, 0)], VID[(1, 0)], VID[(1, 1)])))
    top_vec = [0] * len(D3)
    top_vec[D3.index(top)] = 1
    top_scale = quotient_coordinates(R3r, piv3, top_vec)[0]
    assert top_scale != 0

    # Independently certify the perfect pairing A^1 x B^2 -> A^3.
    B = Matrix.zeros(len(free1), len(free2))
    for i, v in enumerate(free1):
        for j, col in enumerate(free2):
            mon = tuple(sorted(D2[col] + (v,)))
            if mon in I3:
                e = [0] * len(D3)
                e[D3.index(mon)] = 1
                B[i, j] = quotient_coordinates(R3r, piv3, e)[0] / top_scale
    assert B.shape == (9, 15) and B.rank() == 9

    # Tensor T[i,j,k] = deg(x_i*x_j*x_k), using the chosen top generator.
    triple = {}
    for i, vi in enumerate(free1):
        for j in range(i, len(free1)):
            vj = free1[j]
            for k, vk in enumerate(free1):
                mon = tuple(sorted((vi, vj, vk)))
                if mon in I3:
                    e = [0] * len(D3)
                    e[D3.index(mon)] = 1
                    triple[(i, j, k)] = (
                        quotient_coordinates(R3r, piv3, e)[0] / top_scale
                    )
                else:
                    triple[(i, j, k)] = 0

    candidates = [
        [1] * 9,
        list(range(1, 10)),
        [i * i + 1 for i in range(9)],
        [2 ** i for i in range(9)],
    ]
    candidates.extend([
        [((i + 1) ** power) for i in range(9)]
        for power in range(2, 10)
    ])

    witness = None
    Q = None
    det = None
    for coeffs in candidates:
        candidate = Matrix.zeros(9, 9)
        for i in range(9):
            for j in range(i, 9):
                value = sum(coeffs[k] * triple[(min(i, j), max(i, j), k)]
                            for k in range(9))
                candidate[i, j] = value
                candidate[j, i] = value
        candidate_det = candidate.det()
        if candidate_det != 0:
            witness, Q, det = coeffs, candidate, candidate_det
            break

    assert witness is not None
    assert Q.rank() == 9
    assert Q == Q.T

    print("GENERIC LEFSCHETZ AUDIT — TOROIDAL C4 SURFACE")
    print("field=Q; M is a closed triangulated 2-manifold (d=3)")
    print(f"dim A^1={len(free1)}; dim A^2={len(free2)}; dim A^3=1")
    print(f"degree-one socle multiplication map rank={socle1_map.rank()}: PASS")
    print("Soc^o_1=0; therefore B^1=A^1: PASS")
    print(f"pairing A^1 x A^2 -> A^3: shape={B.shape}, rank={B.rank()}: PASS")
    print("therefore A^1 x B^2 -> A^3 is perfect: PASS")
    print("ell in A^1 coordinates (basis = free vertex classes):")
    print(witness)
    print("corresponding vertex indices:")
    print([free1[i] for i in range(9)])
    print("Q_ell = [deg(x_i*x_j*ell)]:")
    print(Q)
    print(f"det(Q_ell)={det}")
    print("rank(Q_ell)=9: PASS")
    print("multiplication by ell: B^1 -> B^2 is an isomorphism: PASS")
    print("determinant polynomial is nonzero; Lefschetz elements contain")
    print("a Zariski-open dense subset of A^1: PASS")


if __name__ == "__main__":
    main()
