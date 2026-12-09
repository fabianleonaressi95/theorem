#!/usr/bin/env python3
"""Exact G1/G2 gates for the PSU–Anti-Twin sheet algebra and Q6 2-skeleton.

Pure Python, no third-party dependencies. Run:
    python scripts/audits/psu_q6_interface_gates.py

G2 certifies an abstract cubical 2-skeleton chain complex. It does NOT certify
that Q6 is a 2D manifold, a geometrically local 2D lattice, or a topological
phase to which a (2+1)D boundary theorem can automatically be applied.
"""
from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations, product


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def transpose(a):
    return [list(row) for row in zip(*a)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def matadd(a, b):
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def matscale(c, a):
    return [[c * x for x in row] for row in a]


def matrix_equal(a, b):
    return a == b


def gf2_rank(matrix):
    """Rank over F_2, with rows represented as integer bitsets."""
    pivots = {}
    for row in matrix:
        x = row
        while x:
            pivot = x.bit_length() - 1
            if pivot in pivots:
                x ^= pivots[pivot]
            else:
                pivots[pivot] = x
                break
    return len(pivots)


def g1_sheet_algebra():
    # Dimensionless charge generator Q/q0. q0 is an external scale.
    J = [[0, 1], [1, 0]]
    Q = [[1, 0], [0, -1]]
    I = identity(2)
    P_plus = [[Fraction(1, 2), 0], [0, Fraction(1, 2)]]
    P_minus = [[Fraction(1, 2), 0], [0, Fraction(1, 2)]]
    P_plus[0][0] += Fraction(1, 2)
    P_minus[1][1] -= Fraction(1, 2)

    assert matrix_equal(matmul(J, J), I)
    assert matrix_equal(matmul(matmul(J, Q), J), matscale(-1, Q))
    assert matrix_equal(matmul(Q, Q), I)
    assert matrix_equal(matmul(P_plus, P_plus), P_plus)
    assert matrix_equal(matmul(P_minus, P_minus), P_minus)
    assert matrix_equal(matmul(P_plus, P_minus), [[0, 0], [0, 0]])
    assert matrix_equal(matadd(P_plus, P_minus), I)
    assert matrix_equal(matmul(matmul(J, P_plus), J), P_minus)
    assert matrix_equal(matmul(matmul(J, P_minus), J), P_plus)

    # For H0=diag(h_plus,h_minus), conjugation by J swaps the entries.
    # Exhaustive integer sample checks the exact iff condition on scalars.
    for hp in range(-3, 4):
        for hm in range(-3, 4):
            H0 = [[hp, 0], [0, hm]]
            exchanged = matmul(matmul(J, H0), J)
            invariant = matrix_equal(exchanged, H0)
            assert invariant == (hp == hm)

    return {
        "J_squared_equals_I": True,
        "JQJ_equals_minus_Q": True,
        "Q_squared_equals_I": True,
        "projectors_idempotent_orthogonal_complete": True,
        "J_exchanges_projectors": True,
        "H0_exchange_invariant_iff_equal_diagonal_blocks": True,
        "charge_scale": "q0 (dimensionful scale not fixed)",
    }


def q6_cubical_2_skeleton():
    n = 6
    vertices = list(product((0, 1), repeat=n))
    vertex_id = {v: i for i, v in enumerate(vertices)}

    # Positively oriented edges: coordinate i increases from 0 to 1.
    edges = []
    edge_id = {}
    for v in vertices:
        for i in range(n):
            if v[i] == 0:
                w = list(v)
                w[i] = 1
                w = tuple(w)
                edge_id[(v, i)] = len(edges)
                edges.append((v, w, i))

    # Positively oriented squares I_i x I_j, i<j.
    squares = []
    for v in vertices:
        for i, j in combinations(range(n), 2):
            if v[i] == 0 and v[j] == 0:
                squares.append((v, i, j))

    # Integer boundary matrices:
    # D0: C1 -> C0, each edge [v,w] maps to w-v.
    D0 = [[0 for _ in edges] for _ in vertices]
    for e, (v, w, _axis) in enumerate(edges):
        D0[vertex_id[v]][e] = -1
        D0[vertex_id[w]][e] = +1

    # D1: C2 -> C1,
    # d(I_i x I_j) = e_j(v+e_i)-e_j(v)-e_i(v+e_j)+e_i(v).
    D1 = [[0 for _ in squares] for _ in edges]
    for f, (v, i, j) in enumerate(squares):
        vi = list(v)
        vi[i] = 1
        vi = tuple(vi)
        vj = list(v)
        vj[j] = 1
        vj = tuple(vj)
        terms = [
            (vi, j, +1),
            (v, j, -1),
            (vj, i, -1),
            (v, i, +1),
        ]
        for base, axis, sign in terms:
            D1[edge_id[(base, axis)]][f] += sign

    # Exact integer check D0*D1=0, not merely mod 2.
    product_matrix = matmul(D0, D1)
    assert all(value == 0 for row in product_matrix for value in row)

    # CSS parity-check matrices: H_X = D0, H_Z = D1^T.
    # Commutation is H_X H_Z^T = D0 D1 = 0 over F_2.
    D0_rows_f2 = []
    for row in D0:
        bits = 0
        for col, value in enumerate(row):
            if value % 2:
                bits |= 1 << col
        D0_rows_f2.append(bits)
    D1_rows_f2 = []
    for row in D1:
        bits = 0
        for col, value in enumerate(row):
            if value % 2:
                bits |= 1 << col
        D1_rows_f2.append(bits)

    rank_d0 = gf2_rank(D0_rows_f2)
    rank_d1 = gf2_rank(D1_rows_f2)

    n_qubits = len(edges)
    k_css = n_qubits - rank_d0 - rank_d1
    assert (len(vertices), len(edges), len(squares)) == (64, 192, 240)
    assert (rank_d0, rank_d1, k_css) == (63, 129, 0)

    # The kernel dimension of D1 is 240-rank(D1)=111. Since C3 is
    # intentionally omitted, these are 2-cycles in the 2-skeleton.
    ker_d1_dimension = len(squares) - rank_d1
    assert ker_d1_dimension == 111

    return {
        "cell_counts": {"C0": len(vertices), "C1": len(edges), "C2": len(squares)},
        "integer_boundary_identity_D0_D1_equals_zero": True,
        "gf2_ranks": {"D0": rank_d0, "D1": rank_d1},
        "css": {
            "qubits_on_edges": n_qubits,
            "H_X_shape": [len(vertices), len(edges)],
            "H_Z_shape": [len(squares), len(edges)],
            "commutation": "H_X H_Z^T = 0 over F2",
            "logical_qubits_k": k_css,
        },
        "two_skeleton_H2_cycle_dimension_without_C3": ker_d1_dimension,
        "classification": (
            "abstract cubical 2-skeleton chain complex; not certified as a "
            "2D manifold, 2D embedded/local lattice, or nontrivial topological order"
        ),
    }


def main():
    certificate = {
        "gate": "PSU-AT-G1-G2",
        "arithmetic": "exact integer and rational arithmetic; ranks over F2",
        "G1": g1_sheet_algebra(),
        "G2": q6_cubical_2_skeleton(),
        "status": {
            "G1": "PASS",
            "G2_chain_complex_and_CSS_commutation": "PASS",
            "G2_two_dimensional_topological_lattice_hypothesis": "NOT_ESTABLISHED",
            "higher_condensation_application": "NOT_ESTABLISHED",
        },
    }
    print(json.dumps(certificate, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
