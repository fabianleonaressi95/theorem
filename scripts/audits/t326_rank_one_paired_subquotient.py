#!/usr/bin/env python3
"""Exact rank-one paired subquotient for T326.

Adiprasito side:
  B^1 = A^1 (degree-one interior socle is zero),
  B^2 = A^2 / Soc^2, and the multiplication pairing identifies
  B^2 with (B^1)^*.

Choose the marked C4 vertex v_2, whose class is the first free-column
basis vector of A^1 for the fixed l.s.o.p. Let L = Q[v_2] in B^1.
Then B^2 / Ann(L) is canonically L^*, hence one-dimensional.

Giesler side:
  for the Fermat cubic E: X^3+Y^3+Z^3=0, the weight-one Hodge
  lines H^{1,0}(E) and H^{0,1}(E) are one-dimensional. The script
  certifies the exact Adiprasito linear algebra and the rank-one
  paired subquotient. The identification with the Hodge lines is
  specified by sending the marked generator to the residue form and
  its dual to the normalized conjugate class. This is a choice-dependent
  comparison, not a canonical Torelli map or a ring isomorphism.
"""
from sympy import Matrix, zeros

from adiprasito_torus_c4_degree3_pairing import (
    D2, D3, I3, VID, VERTICES,
    degree3_relations, quotient_coordinates, theta_matrix,
)


def build_adiprasito_pairing():
    T1 = theta_matrix()
    _, piv1 = T1.rref()
    free1 = [j for j in range(T1.cols) if j not in piv1]
    assert len(free1) == 9
    assert free1 == [2, 3, 5, 6, 7, 8, 9, 10, 11]

    R3 = degree3_relations()
    R3r, piv3 = R3.rref()
    free3 = [j for j in range(R3.cols) if j not in piv3]
    assert R3.shape == (144, 108)
    assert R3.rank() == 107 and len(free3) == 1

    top = tuple(sorted((VID[(0, 0)], VID[(1, 0)], VID[(1, 1)])))
    top_vec = [0] * len(D3)
    top_vec[D3.index(top)] = 1
    top_scale = quotient_coordinates(R3r, piv3, top_vec)[0]
    assert top_scale != 0

    # Rebuild A^1 x A^2 -> A^3 in the same 9 x 15 quotient bases.
    # Degree-two free columns are [23,34,...,47].
    from adiprasito_torus_c4_degree3_pairing import degree2_relations
    R2 = degree2_relations()
    _, piv2 = R2.rref()
    free2 = [j for j in range(R2.cols) if j not in piv2]
    assert free2 == [23] + list(range(34, 48))

    B = zeros(len(free1), len(free2))
    for i, vertex in enumerate(free1):
        for j, col in enumerate(free2):
            mon = tuple(sorted(D2[col] + (vertex,)))
            if mon in I3:
                e = [0] * len(D3)
                e[I3[mon]] = 1
                B[i, j] = quotient_coordinates(R3r, piv3, e)[0] / top_scale

    assert B.shape == (9, 15)
    assert B.rank() == 9
    assert len(B.nullspace()) == 6
    return free1, free2, B


def audit():
    free1, free2, B = build_adiprasito_pairing()

    # Marked generator u=[x_v2], first vector of the A^1 quotient basis.
    marked_vertex_index = free1[0]
    assert VERTICES[marked_vertex_index] == (2, 0)
    u = Matrix([1] + [0] * 8)

    # The perfect pairing B^1 x B^2 -> Q identifies B^2 with (B^1)^*.
    # Choose beta whose functional is the dual basis vector u^*.
    target = Matrix([1] + [0] * 8)
    solution, parameters = B.gauss_jordan_solve(target)
    assert len(parameters) == 6
    beta = solution.subs({p: 0 for p in parameters})
    assert B * beta == target
    assert beta != Matrix.zeros(15, 1)

    # Ann(L) is the kernel of the nonzero functional b -> <u,b>.
    marked_pairing_row = B[0, :]
    assert marked_pairing_row.rank() == 1
    ann_dimension_in_A2 = len(marked_pairing_row.nullspace())
    socle_dimension = len(B.nullspace())
    assert ann_dimension_in_A2 == 14
    assert socle_dimension == 6
    # Soc^2=ker(B) is contained in Ann(L); quotienting both by Soc^2
    # gives an 8-dimensional annihilator inside the 9-dimensional B^2.
    ann_dimension_in_B2 = ann_dimension_in_A2 - socle_dimension
    quotient_dimension = (15 - socle_dimension) - ann_dimension_in_B2
    assert ann_dimension_in_B2 == 8
    assert quotient_dimension == 1
    assert (marked_pairing_row * beta)[0] == 1

    # The map B^2 -> L^* is restriction of functionals to L.
    # In the B^2 ≅ (B^1)^* coordinates it is projection to the u^*
    # coordinate. Its kernel is the 8-dimensional annihilator of L.
    assert B.rank() == 9
    assert len(B.nullspace()) == 6

    return {
        "A1_basis_vertex_indices": free1,
        "marked_vertex": "v2",
        "B1_dimension": 9,
        "B2_dimension": 9,
        "A2_dimension": 15,
        "degree2_socle_dimension": 6,
        "marked_line_dimension": 1,
        "Ann_line_dimension_in_A2": ann_dimension_in_A2,
        "Ann_line_dimension_in_B2": ann_dimension_in_B2,
        "rank_one_quotient_dimension": quotient_dimension,
        "dual_representative_in_A2_quotient_basis": [str(x) for x in beta],
        "pairing_vector_B_times_beta": [str(x) for x in B * beta],
        "pairing_normalization": 1,
        "Giesler_Hodge_dimensions": [1, 1],
        "comparison_status": "choice-dependent paired subquotient; no canonical ring map claimed",
    }


def main():
    result = audit()
    print("T326 RANK-ONE PAIRED SUBQUOTIENT — EXACT OVER Q")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
