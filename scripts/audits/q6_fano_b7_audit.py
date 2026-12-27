#!/usr/bin/env python3
"""Exact, dependency-free audit for the combinatorial core of Q6/B7 Dossier 21.

Run:
    python3 scripts/audits/q6_fano_b7_audit.py

This script checks integer incidence identities, the cyclic flag bijection,
and the constant rank-7 cellular cochain complex on the 7-gonal bipyramid.
It deliberately does NOT claim to audit the curved transport model.
"""
from fractions import Fraction
from itertools import combinations

N_VERTICES = 9
APEX_PLUS, APEX_MINUS = 7, 8
EQUATOR = tuple(range(7))
DIFF = {0, 1, 3}


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(col) for col in zip(*a)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def determinant_bareiss(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[n - 1][n - 1]


def rank_over_q(matrix):
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [x / scale for x in a[rank]]
        for r in range(m):
            if r != rank and a[r][col]:
                factor = a[r][col]
                a[r] = [a[r][c] - factor * a[rank][c] for c in range(n)]
        rank += 1
        if rank == m:
            break
    return rank


def incidence_matrix():
    return [[int((i - j) % 7 in DIFF) for j in range(7)]
            for i in range(7)]


def cyclic_permutation():
    p = [[0] * 7 for _ in range(7)]
    for i in range(7):
        p[(i + 1) % 7][i] = 1
    return p


def check_fano():
    n = incidence_matrix()
    nt = transpose(n)
    gram = matmul(n, nt)
    target = [[2 * int(i == j) + 1 for j in range(7)] for i in range(7)]
    assert gram == target, "NN^T != 2I + J"
    assert all(sum(row) == 3 for row in n), "point degree is not 3"
    assert all(sum(nt_row) == 3 for nt_row in nt), "line size is not 3"
    det = determinant_bareiss(n)
    assert abs(det) == 24, f"|det N| != 24: got {det}"

    p = cyclic_permutation()
    p7 = identity(7)
    for _ in range(7):
        p7 = matmul(p, p7)
    assert p7 == identity(7), "P^7 != I"
    assert matmul(p, n) == matmul(n, p), "PN != NP"
    return det


def b7_cells():
    edges = set()
    for i in EQUATOR:
        j = (i + 1) % 7
        edges.add(tuple(sorted((i, j))))
        edges.add(tuple(sorted((APEX_PLUS, i))))
        edges.add(tuple(sorted((APEX_MINUS, i))))
    triangles = set()
    for i in EQUATOR:
        j = (i + 1) % 7
        triangles.add(tuple(sorted((APEX_PLUS, i, j))))
        triangles.add(tuple(sorted((APEX_MINUS, i, j))))
    return sorted(edges), sorted(triangles)


def check_flag_bijection():
    # Each edge is sent to one incident point-line pair on the corresponding line.
    flags = set()
    edge_images = set()
    for i in EQUATOR:
        line = frozenset((i, (i + 1) % 7, (i + 3) % 7))
        assignments = (
            (("equator", i), i),
            (("plus", i), (i + 1) % 7),
            (("minus", i), (i + 3) % 7),
        )
        for edge_label, point in assignments:
            assert point in line
            edge_images.add(edge_label)
            flags.add((point, i))
    assert len(edge_images) == 21
    assert len(flags) == 21
    assert len({(point, line) for point, line in flags}) == 21
    return len(flags)


def cellular_boundary_matrices():
    edges, triangles = b7_cells()
    edge_index = {e: k for k, e in enumerate(edges)}
    d0 = [[0] * N_VERTICES for _ in edges]
    for k, (u, v) in enumerate(edges):
        d0[k][u], d0[k][v] = -1, 1

    d1 = [[0] * len(edges) for _ in triangles]
    for t_idx, (a, b, c) in enumerate(triangles):
        for coefficient, edge in (
            (1, (b, c)), (-1, (a, c)), (1, (a, b))
        ):
            d1[t_idx][edge_index[edge]] = coefficient
    return d0, d1


def check_constant_rank7():
    d0, d1 = cellular_boundary_matrices()
    assert len(d0) == 21 and len(d0[0]) == 9
    assert len(d1) == 14 and len(d1[0]) == 21
    assert all(x == 0 for row in matmul(d1, d0) for x in row), "d1*d0 != 0"

    r0, r1 = rank_over_q(d0), rank_over_q(d1)
    assert (r0, r1) == (8, 13), f"unexpected scalar ranks {(r0, r1)}"
    # Tensoring with the 7-dimensional constant fibre gives seven copies.
    R0, R1 = 7 * r0, 7 * r1
    h0 = 7 * (9 - r0)
    h1 = 7 * (21 - r0 - r1)
    h2 = 7 * (14 - r1)
    assert (R0, R1, h0, h1, h2) == (56, 91, 7, 0, 7)
    return R0, R1, (h0, h1, h2)


def main():
    det = check_fano()
    flags = check_flag_bijection()
    ranks = check_constant_rank7()
    print("PASS: Fano incidence NN^T = 2I + J")
    print(f"PASS: det(N) = {det}; |det(N)| = 24")
    print("PASS: P^7 = I and PN = NP")
    print(f"PASS: cyclic edge-to-flag bijection ({flags} flags)")
    print("PASS: B7 cellular boundary d1*d0 = 0")
    print("PASS: scalar ranks (8, 13); rank-7 ranks (56, 91)")
    print(f"PASS: rank-7 cohomology dimensions {ranks[2]}")
    print("NOT AUDITED: curved transport and covariant defect D1^nabla D0^nabla")


if __name__ == "__main__":
    main()
