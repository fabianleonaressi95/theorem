#!/usr/bin/env python3
"""Exact Artinian--stress bridge audit for the toroidal C4 example.

Uses the definitions in Adiprasito, *Combinatorial Lefschetz Theorems
Beyond Positivity*, §§3.1, 3.3, 3.8, 3.9.

The degree-two Artinian quotient A^2(M) and the geometric stress space
A_2(M) are Weil-dual (not identified).  The radical of the multiplication
pairing A^1(M) x A^2(M) -> A^3(M) is the degree-two interior socle.
The quotient A^2(M)/Soc^2(M) is the degree-two part of B^*(M).

The script also constructs the C4 stress space and checks its natural
extension-by-zero into the torus stress space, dual to restriction
A^2(M) -> A^2(C4).  It does NOT claim that M itself is an envelope of C4.
Requires SymPy.
"""
from __future__ import annotations

from sympy import Matrix, Rational

from adiprasito_torus_c4_degree3_pairing import (
    COLUMNS, D2, D3, FACE_SETS, I3, VID, VERTICES,
    degree2_relations, degree3_relations, quotient_coordinates,
    vname,
)

def c4_data():
    W = [VID[(j, 0)] for j in range(4)]
    cycle_edges = {
        tuple(sorted((W[0], W[1]))),
        tuple(sorted((W[1], W[2]))),
        tuple(sorted((W[2], W[3]))),
        tuple(sorted((W[3], W[0]))),
    }
    monomials = [(v, v) for v in W] + sorted(cycle_edges)
    index = {m: i for i, m in enumerate(monomials)}
    rows = []
    for p in W:
        for r in (0, 1):  # theta_3 restricts to zero on W
            row = [0] * len(monomials)
            for q in W:
                pair = tuple(sorted((p, q)))
                if pair in index:
                    row[index[pair]] += COLUMNS[q][r]
            rows.append(row)
    return W, cycle_edges, monomials, Matrix(rows)


def degree_three_pairing(R2_free):
    T1 = Matrix([[COLUMNS[i][r] for i in range(12)] for r in range(3)])
    _, piv1 = T1.rref()
    free1 = [j for j in range(12) if j not in piv1]

    R3 = degree3_relations()
    R3r, piv3 = R3.rref()
    free3 = [j for j in range(R3.cols) if j not in piv3]
    assert R3.shape == (144, 108) and R3.rank() == 107 and len(free3) == 1
    top = tuple(sorted((VID[(0, 0)], VID[(1, 0)], VID[(1, 1)])))
    top_vec = [0] * len(D3)
    top_vec[D3.index(top)] = 1
    top_scale = quotient_coordinates(R3r, piv3, top_vec)[0]
    assert top_scale != 0

    B = Matrix.zeros(len(free1), len(R2_free))
    for ai, vertex in enumerate(free1):
        for bi, col in enumerate(R2_free):
            product = tuple(sorted(D2[col] + (vertex,)))
            if product in {m for m in D3}:
                e = [0] * len(D3)
                e[D3.index(product)] = 1
                B[ai, bi] = quotient_coordinates(R3r, piv3, e)[0] / top_scale
    return T1, free1, R3, B, top_scale


def main():
    R2 = degree2_relations()
    R2r, piv2 = R2.rref()
    free2 = [j for j in range(R2.cols) if j not in piv2]
    assert R2.shape == (36, 48) and R2.rank() == 33
    assert free2 == [23] + list(range(34, 48))

    # Weil duality: the geometric stress space is ker(Theta on the dual
    # face module), represented in divided-power coordinates by ker(R2).
    stress_basis = R2.nullspace()
    assert len(stress_basis) == 15
    weil_pairing = Matrix([
        [stress[free_col] for stress in stress_basis]
        for free_col in free2
    ])
    assert weil_pairing == Matrix.eye(15)

    # C4 face ring with the restricted rank-two LSOP.
    W, cycle_edges, D2c4, RC4 = c4_data()
    RC4r, pivc4 = RC4.rref()
    freec4 = [j for j in range(RC4.cols) if j not in pivc4]
    assert RC4.shape == (8, 8) and RC4.rank() == 7 and len(freec4) == 1
    stress_c4 = RC4.nullspace()
    assert len(stress_c4) == 1

    # Extend the C4 stress by zero to the 48-dimensional face-monomial
    # coordinates of M and verify it is a torus stress.
    global_index = {m: i for i, m in enumerate(D2)}
    embedded = Matrix.zeros(48, 1)
    for local_col, monomial in enumerate(D2c4):
        embedded[global_index[monomial]] = stress_c4[0][local_col]
    assert R2 * embedded == Matrix.zeros(36, 1)

    # Normalize so that the stress pairs to 1 with [v2*v3].  Its Weil
    # coordinates on the 15 quotient basis classes are then exactly rho^*.
    base_col = free2[0]  # column 23 = v2*v3
    scale = embedded[base_col]
    assert scale != 0
    embedded = embedded / scale
    rho_dual_row = Matrix([[embedded[col] for col in free2]])
    assert rho_dual_row == Matrix([[1] + [0] * 14])

    # The restriction map A^2(M) -> A^2(C4) is therefore [1,0,...,0]
    # in the certified quotient basis; its kernel K is the last 14 axes.
    rho_row = rho_dual_row
    assert rho_row.rank() == 1
    Kdim = 14

    # Rebuild the multiplication pairing and its radical.
    T1, free1, R3, B, top_scale = degree_three_pairing(free2)
    assert len(free1) == 9
    assert B.shape == (9, 15) and B.rank() == 9
    BK = B[:, 1:]
    assert BK.shape == (9, 14) and BK.rank() == 9
    socle2 = B.nullspace()
    assert len(socle2) == 6
    K_radical = BK.nullspace()
    assert len(K_radical) == 5

    # Check the five exact vectors reported in the CI artifact.
    expected = [
        [Rational(3,5), __import__("sympy").Rational(3,2), 0, __import__("sympy").Rational(4,5), __import__("sympy").Rational(3,2), 0, __import__("sympy").Rational(3,5), 1, 0, 0, 0, 0, 0, 0],
        [7, __import__("sympy").Rational(35,6), 0, 4, __import__("sympy").Rational(5,2), 0, __import__("sympy").Rational(5,3), 0, 1, 0, 0, 0, 0, 0],
        [__import__("sympy").Rational(-3,2), __import__("sympy").Rational(-25,12), 0, -1, __import__("sympy").Rational(-5,4), 0, __import__("sympy").Rational(-1,6), 0, 0, 1, 0, 0, 0, 0],
        [0, 5, 1, 4, 5, 0, 0, 0, 0, 0, 1, 0, 0, 0],
        [__import__("sympy").Rational(-33,13), __import__("sympy").Rational(-165,26), 0, __import__("sympy").Rational(-44,13), __import__("sympy").Rational(-75,26), __import__("sympy").Rational(7,13), __import__("sympy").Rational(7,13), 0, 0, 0, 0, 0, 1, 0],
    ]
    assert [list(v) for v in K_radical] == expected
    assert all(BK * v == Matrix.zeros(9, 1) for v in K_radical)

    # The socle is precisely the radical of the A^1 x A^2 -> A^3
    # multiplication pairing.  K + Soc^2 = A^2, so K surjects onto B^2.
    assert 15 - len(socle2) == 9
    assert Kdim + len(socle2) - len(K_radical) == 15
    assert BK.rank() == 9

    # Distinguish the two spaces: full stress dimensions are 15 (torus)
    # and 1 (C4), while the socle-reduced quotient B^2(M) has dimension 9.
    print("ARTINIAN--GEOMETRIC STRESS BRIDGE AUDIT")
    print("field=Q; realization=the certified 3-coordinate realization")
    print("M: f=(12,36,24), chi=0; all maximal-face determinants nonzero (inherited audit)")
    print(f"dim A^2(M) = {48 - R2.rank()}")
    print(f"dim geometric stress A_2(M) = dim ker(M_degree2) = {len(stress_basis)}")
    print(f"Weil duality matrix in quotient/free bases = I_{len(free2)}")
    print(f"C4 degree-two relation matrix = {RC4.shape}, rank={RC4.rank()}")
    print(f"dim A^2(C4) = dim geometric stress A_2(C4) = {len(stress_c4)}")
    print("extension-by-zero C4 stress is a torus stress: PASS")
    print("normalized C4 stress coefficients (global D2 coordinates):")
    print([(i, vname(D2[i][0]) + "*" + vname(D2[i][1]), embedded[i]) for i in range(48) if embedded[i] != 0])
    print("dual restriction rho*: coordinates on A^2(M) basis = " + str(list(rho_dual_row)))
    print("restriction rho: rank=1; kernel dimension=14; basis K=(k01,...,k14)")
    print(f"pairing B: shape={B.shape}, rank={B.rank()}")
    print(f"interior socle in degree 2 = radical(B): dimension {len(socle2)}")
    print(f"dim B^2(M)=dim A^2(M)/Soc^2(M) = {15-len(socle2)}")
    print(f"dim(K intersect Soc^2) = {len(K_radical)}")
    print(f"rank of K in B^2(M) = {BK.rank()}")
    print("K + Soc^2 = A^2(M): PASS; hence K maps onto B^2(M)")
    print("five exact kernel vectors of B_K: PASS (equal to the prior CI artifact)")
    print()
    print("INTERPRETATION")
    print("A_2(M) is the 15-dimensional Weil-dual geometric stress space.")
    print("B^2(M) is the 9-dimensional socle-reduced Artinian quotient.")
    print("A_2(C4) embeds in A_2(M) as the 1-dimensional dual of restriction.")
    print("The 9-dimensional image of K belongs to B^2(M), not to A_2(C4).")
    print("The whole torus M is not an envelope of C4 in degree 2: 15 != 1.")
    print("Existence or nonexistence of a different railway/envelope remains untested.")


if __name__ == "__main__":
    main()
