#!/usr/bin/env python3
"""Exact degree-three pairing audit for the 4x3 toroidal C4 example.

This computes the Artinian Stanley--Reisner quotient
  A = Q[Delta]/(theta_1,theta_2,theta_3)
in degrees 1, 2, and 3, using exact rational row reduction.

It then constructs the multiplication pairing
  A^1 x A^2 -> A^3
and its restriction to K = ker(rho_bar) in the previously certified
15-element degree-two monomial basis.  The radical is the kernel of this
pairing matrix.  This is an Artinian-quotient calculation; it does not
assert that the resulting quotient is automatically identical to every
geometric stress/envelope construction in Adiprasito's paper.
Requires: sympy.
"""
from __future__ import annotations

from itertools import combinations, combinations_with_replacement
from sympy import Matrix

VERTICES = [(j, i) for i in range(3) for j in range(4)]
VID = {v: i for i, v in enumerate(VERTICES)}


def vname(i: int) -> str:
    j, row = VERTICES[i]
    return ("v", "u", "w")[row] + str(j)


def ordered_face(face):
    return tuple(sorted(face))


def build_faces():
    faces = []
    for i in range(3):
        for j in range(4):
            jp, ip = (j + 1) % 4, (i + 1) % 3
            faces.append(tuple(VID[x] for x in ((j, i), (jp, i), (jp, ip))))
            faces.append(tuple(VID[x] for x in ((j, i), (jp, ip), (j, ip))))
    return [ordered_face(f) for f in faces]


FACES = build_faces()
FACE_SETS = {frozenset(f) for f in FACES}
EDGE_SETS = {
    frozenset(e)
    for f in FACES
    for e in combinations(f, 2)
}
SIMPLEX_SETS = (
    {frozenset((i,)) for i in range(12)}
    | EDGE_SETS
    | FACE_SETS
)


def coefficient_columns():
    cols = {}
    for j in range(4):
        cols[VID[(j, 0)]] = (
            (1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)
        )[j]
        t = j + 1
        cols[VID[(j, 1)]] = (t, t * t, 1)
        t = j + 5
        cols[VID[(j, 2)]] = (t, t * t, 1)
    return cols


COLUMNS = coefficient_columns()


def is_face_monomial(m):
    return frozenset(m) in SIMPLEX_SETS


def degree2_monomials():
    return [(i, i) for i in range(12)] + [
        tuple(e) for e in sorted(
            (tuple(sorted(e)) for e in EDGE_SETS),
            key=lambda e: (e[0], e[1])
        )
    ]


def degree3_monomials():
    return [
        m for m in combinations_with_replacement(range(12), 3)
        if is_face_monomial(m)
    ]


D1 = [(i,) for i in range(12)]
D2 = degree2_monomials()
D3 = degree3_monomials()
I2 = {m: j for j, m in enumerate(D2)}
I3 = {m: j for j, m in enumerate(D3)}


def theta_matrix():
    # Rows are theta_1, theta_2, theta_3; columns follow VERTICES.
    return Matrix([[COLUMNS[i][r] for i in range(12)] for r in range(3)])


def degree2_relations():
    # Each row is x_p * theta_r, in the ordered degree-two monomial basis.
    rows = []
    for p in range(12):
        for r in range(3):
            row = [0] * len(D2)
            for q in range(12):
                m = tuple(sorted((p, q)))
                if m in I2:
                    row[I2[m]] += COLUMNS[q][r]
            rows.append(row)
    return Matrix(rows)


def degree3_relations():
    # Each row is m * theta_r for m in the 48-dimensional degree-two
    # face-monomial basis.  There are 48*3 = 144 relations, not 108.
    rows = []
    for m in D2:
        for r in range(3):
            row = [0] * len(D3)
            for q in range(12):
                product = tuple(sorted(m + (q,)))
                if product in I3:
                    row[I3[product]] += COLUMNS[q][r]
            rows.append(row)
    return Matrix(rows)


def quotient_coordinates(reduced_rref, pivots, vector):
    """Return coordinates in the free-column quotient basis."""
    v = Matrix([list(vector)])
    for row_index, pivot_col in enumerate(pivots):
        coeff = v[0, pivot_col]
        if coeff:
            v -= coeff * reduced_rref[row_index, :]
    free = [j for j in range(reduced_rref.cols) if j not in pivots]
    assert all(v[0, p] == 0 for p in pivots)
    return [v[0, j] for j in free]


def main():
    assert len(VERTICES) == 12
    assert len(FACES) == 24
    assert len(EDGE_SETS) == 36
    assert len(D2) == 48
    assert len(D3) == 108

    # Degree one.
    T1 = theta_matrix()
    T1_rref, piv1 = T1.rref()
    free1 = [j for j in range(12) if j not in piv1]
    assert T1.rank() == 3 and len(free1) == 9

    # Degree two: reproduce the exact certified quotient basis and K.
    R2 = degree2_relations()
    R2_rref, piv2 = R2.rref()
    free2 = [j for j in range(48) if j not in piv2]
    assert R2.shape == (36, 48)
    assert R2.rank() == 33
    assert len(free2) == 15
    expected_free2 = [23] + list(range(34, 48))
    assert free2 == expected_free2, (free2, expected_free2)

    # Degree three.
    R3 = degree3_relations()
    R3_rref, piv3 = R3.rref()
    free3 = [j for j in range(108) if j not in piv3]
    assert R3.shape == (144, 108)
    assert R3.rank() == 107
    assert len(free3) == 1

    # Normalize A^3 using the nonzero triangle class [v0*v1*u1], as
    # suggested in the mathematical setup.  The free monomial from RREF
    # is only a computational coordinate; it need not itself be a face.
    top_triangle = tuple(sorted((VID[(0, 0)], VID[(1, 0)], VID[(1, 1)])))
    assert top_triangle in I3, top_triangle
    top_vector = [0] * len(D3)
    top_vector[I3[top_triangle]] = 1
    top_scale = quotient_coordinates(R3_rref, piv3, top_vector)[0]
    assert top_scale != 0

    # Construct A^1 x A^2 -> A^3 in quotient bases.  A degree-three
    # monomial is represented by its standard basis vector in Q^108;
    # quotient_coordinates reduces it modulo row(R3).  Divide by top_scale
    # so the class [v0*v1*u1] is the chosen unit generator of A^3.
    B = Matrix.zeros(len(free1), len(free2))
    for a_idx, vertex in enumerate(free1):
        for b_idx, m2_col in enumerate(free2):
            m2 = D2[m2_col]
            product = tuple(sorted(m2 + (vertex,)))
            if product in I3:
                e = [0] * len(D3)
                e[I3[product]] = 1
                coords = quotient_coordinates(R3_rref, piv3, e)
                B[a_idx, b_idx] = coords[0] / top_scale

    # K is spanned by the 14 free degree-two monomials other than column 23.
    k_positions = list(range(1, 15))
    BK = B[:, k_positions]
    rank_B = B.rank()
    rank_BK = BK.rank()
    radical_dim = B.cols - rank_B
    intersection_dim = len(k_positions) - rank_BK

    print("DEGREE-THREE ARTINIAN PAIRING AUDIT")
    print(f"f=(12,36,24); chi=0")
    print(f"dim A^1 = 12 - rank(theta) = {12 - T1.rank()} (rank theta={T1.rank()})")
    print(f"degree-two relation matrix: {R2.shape}, rank={R2.rank()}, dim A^2={48-R2.rank()}")
    print(f"degree-three relation matrix: {R3.shape}, rank={R3.rank()}, dim A^3={108-R3.rank()}")
    print(f"degree-three RREF free monomial: {D3[free3[0]]} = " +
          "*".join(vname(i) for i in D3[free3[0]]))
    print("chosen A^3 generator: [v0*v1*u1]")
    print(f"[v0*v1*u1] in free-monomial coordinates: {top_scale}")
    print(f"pairing matrix B: {B.shape}, rank_Q={rank_B}")
    print(f"restricted matrix B_K: {BK.shape}, rank_Q={rank_BK}")
    print(f"dim Rad(A^2) = {radical_dim}")
    print(f"dim(K intersect Rad(A^2)) = {intersection_dim}")
    print(f"dim image(K in A^2/Rad) = {rank_BK}")
    print("K basis order:")
    for pos, col in enumerate(k_positions, 1):
        print(f"  k{pos:02d}: column {free2[col]} = " +
              "*".join(vname(i) for i in D2[free2[col]]))

    print("B_K exact matrix:")
    print(BK)
    print("kernel basis of B_K (coordinates in k01,...,k14):")
    null_basis = BK.nullspace()
    for vec in null_basis:
        print(list(vec))

    # Additional sanity checks: the selected A^1 and A^2 classes span their
    # quotients, and every reported matrix is over Q.
    assert len(free1) == 9
    assert len(free2) == 15
    assert len(free3) == 1
    assert B.shape == (9, 15)
    assert BK.shape == (9, 14)


if __name__ == "__main__":
    main()
