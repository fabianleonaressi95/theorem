#!/usr/bin/env python3
"""Exact Artinian-reduction audit for the 4x3 toroidal triangulation.

Model
-----
Vertices are v_j=(j,0), u_j=(j,1), w_j=(j,2), with j mod 4 and
the row index mod 3.  Each grid square is split along
(j,i)--(j+1,i+1).

The coefficient columns c_p define three linear forms theta_r.  The
degree-two part of the Stanley--Reisner ring has the 48 monomials
x_p^2 and x_p*x_q for edges pq.  The 36 rows of M are x_p*theta_r,
one for each vertex p and each r=0,1,2.  Thus A^2 is Q^48 / row(M).

The script computes rank and RREF over Q, and obtains a canonical quotient
basis from the non-pivot columns.  Restriction to the induced C4 sends
every non-cycle monomial to zero and all four cycle-edge monomials to
the unique degree-two generator of A^2(C4).

This is a Stanley--Reisner Artinian-reduction computation.  It does not by
itself identify this quotient with Adiprasito's geometric stress algebra.
Requires: sympy.
"""
from __future__ import annotations

import argparse
from itertools import combinations
from sympy import Matrix


def vertex_order():
    return [(j, i) for i in range(3) for j in range(4)]


VERTICES = vertex_order()
VERTEX_INDEX = {v: i for i, v in enumerate(VERTICES)}


def vname(p):
    j, i = p
    return ("v", "u", "w")[i] + str(j)


def ordered_pair(a, b):
    return tuple(sorted((a, b), key=VERTEX_INDEX.__getitem__))


def build_faces():
    faces = []
    for i in range(3):
        for j in range(4):
            jp, ip = (j + 1) % 4, (i + 1) % 3
            faces.append(((j, i), (jp, i), (jp, ip)))
            faces.append(((j, i), (jp, ip), (j, ip)))
    return faces


FACES = build_faces()
EDGES = sorted(
    {ordered_pair(a, b) for face in FACES for a, b in combinations(face, 2)},
    key=lambda e: (VERTEX_INDEX[e[0]], VERTEX_INDEX[e[1]]),
)
MONOMIALS = [(p, p) for p in VERTICES] + EDGES
MONOMIAL_INDEX = {m: i for i, m in enumerate(MONOMIALS)}


def coefficient_columns():
    cols = {}
    for j in range(4):
        cols[(j, 0)] = Matrix([1, 0, 0]) if j == 0 else (
            Matrix([0, 1, 0]) if j == 1 else (
                Matrix([-1, 0, 0]) if j == 2 else Matrix([0, -1, 0])
            )
        )
        t = j + 1
        cols[(j, 1)] = Matrix([t, t * t, 1])
        t = j + 5
        cols[(j, 2)] = Matrix([t, t * t, 1])
    return cols


COLUMNS = coefficient_columns()


def build_multiplication_matrix():
    """Rows x_p*theta_r; columns are degree-two face monomials."""
    rows = []
    labels = []
    for p in VERTICES:
        for r in range(3):
            row = [0] * len(MONOMIALS)
            for q in VERTICES:
                monomial = ordered_pair(p, q)
                if monomial in MONOMIAL_INDEX:
                    row[MONOMIAL_INDEX[monomial]] += COLUMNS[q][r]
            rows.append(row)
            labels.append((p, r))
    return Matrix(rows), labels


def verify_complex():
    assert len(VERTICES) == 12
    assert len(set(tuple(sorted(f, key=VERTEX_INDEX.__getitem__)) for f in FACES)) == 24
    assert len(EDGES) == 36
    assert len(VERTICES) - len(EDGES) + len(FACES) == 0

    # Every edge belongs to exactly two triangles.
    incidences = {e: 0 for e in EDGES}
    for face in FACES:
        for edge in combinations(face, 2):
            incidences[ordered_pair(*edge)] += 1
    assert set(incidences.values()) == {2}

    # Every vertex link is a single cycle (the local PL-manifold condition).
    for p in VERTICES:
        link_edges = set()
        for face in FACES:
            if p in face:
                other = [q for q in face if q != p]
                link_edges.add(ordered_pair(other[0], other[1]))
        link_vertices = {q for edge in link_edges for q in edge}
        degrees = {
            q: sum(q in edge for edge in link_edges)
            for q in link_vertices
        }
        assert len(link_vertices) >= 3
        assert all(degree == 2 for degree in degrees.values())
        start = next(iter(link_vertices))
        reached = {start}
        frontier = [start]
        while frontier:
            current = frontier.pop()
            for edge in link_edges:
                if current in edge:
                    neighbor = edge[0] if edge[1] == current else edge[1]
                    if neighbor not in reached:
                        reached.add(neighbor)
                        frontier.append(neighbor)
        assert reached == link_vertices

    # The induced subcomplex on v_0,...,v_3 has precisely the four C4 edges.
    W = {(j, 0) for j in range(4)}
    induced_edges = {e for e in EDGES if e[0] in W and e[1] in W}
    expected = {
        ordered_pair((0, 0), (1, 0)),
        ordered_pair((1, 0), (2, 0)),
        ordered_pair((2, 0), (3, 0)),
        ordered_pair((3, 0), (0, 0)),
    }
    assert induced_edges == expected
    assert not any(set(face).issubset(W) for face in FACES)


def verify_lsop():
    determinants = []
    for face in FACES:
        det = Matrix.hstack(*(COLUMNS[p] for p in face)).det()
        assert det != 0
        determinants.append(int(det))
    return determinants


def restriction_value(monomial):
    """Coefficient of [x_v0*x_v1] after restriction and C4 reduction."""
    a, b = monomial
    if a[1] != 0 or b[1] != 0 or a == b:
        return 0
    edge = {a, b}
    cycle_edges = [
        {(0, 0), (1, 0)},
        {(1, 0), (2, 0)},
        {(2, 0), (3, 0)},
        {(3, 0), (0, 0)},
    ]
    return 1 if edge in cycle_edges else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", action="store_true", help="print the full 36x48 multiplication matrix")
    parser.add_argument("--rref", action="store_true", help="print the full exact RREF")
    args = parser.parse_args()

    verify_complex()
    determinants = verify_lsop()
    M, row_labels = build_multiplication_matrix()
    rank = M.rank()
    reduced, pivots = M.rref()
    free_columns = [j for j in range(len(MONOMIALS)) if j not in pivots]

    assert M.shape == (36, 48)
    assert rank == 33
    assert len(free_columns) == 15

    quotient_basis = [MONOMIALS[j] for j in free_columns]
    image_values = [restriction_value(m) for m in quotient_basis]
    assert sum(value != 0 for value in image_values) == 1
    kernel_basis = [
        m for m, value in zip(quotient_basis, image_values) if value == 0
    ]
    assert len(kernel_basis) == 14

    print("COMPLEX")
    print(f"f=(f0,f1,f2)=({len(VERTICES)},{len(EDGES)},{len(FACES)})")
    print(f"Euler characteristic={len(VERTICES)-len(EDGES)+len(FACES)}")
    print("induced subcomplex on W: C4")
    print()
    print("LSOP")
    print(f"24 face determinants={determinants}")
    print("all determinants nonzero: PASS")
    print()
    print("DEGREE TWO MULTIPLICATION MATRIX")
    print(f"shape={M.shape}; rank_Q={rank}; nullity={M.cols-rank}")
    print(f"dim A^2(Sigma')={M.cols-rank}")
    print()
    print("QUOTIENT BASIS (non-pivot monomial columns)")
    for idx, m in zip(free_columns, quotient_basis):
        print(f"column {idx:2d}: {vname(m[0])}*{vname(m[1])} -> restriction {restriction_value(m)}")
    print()
    print("KERNEL BASIS (14 classes; exact monomial representatives)")
    for k, m in enumerate(kernel_basis, 1):
        print(f"k{k:02d} = [{vname(m[0])}*{vname(m[1])}]")
    print()
    print("RESTRICTION")
    print(f"rank_Q(rho_bar)={sum(value != 0 for value in image_values)}")
    print(f"dim ker(rho_bar)={len(kernel_basis)}")
    print("target generator: [x_v0*x_v1]")
    print("rho_bar([x_v2*x_v3]) = [x_v0*x_v1]")

    if args.matrix:
        print()
        print("MATRIX (rows ordered by vertex, then theta_1/theta_2/theta_3)")
        print(M)
    if args.rref:
        print()
        print("EXACT RREF OVER Q")
        print(reduced)


if __name__ == "__main__":
    main()
