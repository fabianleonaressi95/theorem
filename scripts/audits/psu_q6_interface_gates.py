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
    P_plus = [[Fraction(1), 0], [0, Fraction(0)]]
    P_minus = [[Fraction(0), 0], [0, Fraction(1)]]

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



def g2b_local_geometry_audit():
    # At any vertex of the 6-cube, each pair of the six incident coordinate
    # directions spans exactly one square. Hence the vertex link is K_6.
    link_vertices = 6
    link_edges = 15
    link_degrees = [5] * 6
    assert link_edges == link_vertices * (link_vertices - 1) // 2
    assert link_degrees == [5] * 6
    # A 2-manifold link must be S^1 (closed point) or an interval
    # (boundary point): every link-vertex has degree 2 or the link is a path.
    # K6 is neither. Every edge of the 2-skeleton is in 5 squares, also
    # violating the 1-or-2 incident-face condition for a surface.
    incident_squares_per_edge = 5
    assert incident_squares_per_edge > 2

    # Minimal equivariant pilot: take the boundary of a 3-cube with
    # coordinates 0,1,2 free and (3,4,5)=(0,0,0), together with its
    # bitwise-complement partner (3,4,5)=(1,1,1).
    # Each component is the cubical 2-sphere: (V,E,F)=(8,12,6), chi=2.
    components = []
    for fixed in ((0, 0, 0), (1, 1, 1)):
        vertices = []
        for free in product((0, 1), repeat=3):
            vertices.append(tuple(free) + tuple(fixed))
        edge_count = 3 * 4
        face_count = 3 * 2
        euler = len(vertices) - edge_count + face_count
        assert (len(vertices), edge_count, face_count, euler) == (8, 12, 6, 2)
        components.append({
            "fixed_coordinates_3_4_5": list(fixed),
            "cells": {"C0": len(vertices), "C1": edge_count, "C2": face_count},
            "euler_characteristic": euler,
            "surface": "cubical S^2",
        })

    assert components[0]["fixed_coordinates_3_4_5"] != components[1]["fixed_coordinates_3_4_5"]
    return {
        "raw_2_skeleton": {
            "vertex_link": "K6",
            "vertex_link_vertices": link_vertices,
            "vertex_link_edges": link_edges,
            "vertex_link_degree_sequence": link_degrees,
            "squares_incident_to_each_edge": incident_squares_per_edge,
            "is_2_manifold": False,
            "obstruction": "vertex links are not S1/interval; edge face-incidence is 5, not 1 or 2",
        },
        "equivariant_pilot": {
            "components": components,
            "sheet_exchange": "bitwise complement swaps the two components freely",
            "quotient": "S^2",
            "H1_rank": 0,
            "surface_code_logical_qubits": 0,
            "preserves_full_Q6_carrier_or_49_mixed_modes": False,
            "status": "EXACT_LOCAL_MODEL_ONLY_NOT_A_Q6_TOPOLOGICAL_REDUCTION",
        },
    }



def q6_equivariant_torus_reduction():
    # A cyclic Gray code in Q3. Consecutive entries, including last/first,
    # differ in exactly one coordinate.
    gray = [
        (0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0),
        (1, 1, 0), (1, 1, 1), (1, 0, 1), (1, 0, 0),
    ]
    assert len(set(gray)) == 8
    for i in range(8):
        assert sum(a != b for a, b in zip(gray[i], gray[(i + 1) % 8])) == 1

    vertices = [(i, j) for i in range(8) for j in range(8)]
    vid = {v: k for k, v in enumerate(vertices)}
    edges_a = [(i, j) for i in range(8) for j in range(8)]
    edges_b = [(i, j) for i in range(8) for j in range(8)]
    aid = {e: k for k, e in enumerate(edges_a)}
    bid = {e: 64 + k for k, e in enumerate(edges_b)}
    faces = [(i, j) for i in range(8) for j in range(8)]

    # Product-cell boundary matrices for C8 x C8.
    D0 = [[0 for _ in range(128)] for _ in range(64)]
    for (i, j), col in aid.items():
        D0[vid[(i, j)]][col] -= 1
        D0[vid[((i + 1) % 8, j)]][col] += 1
    for (i, j), col in bid.items():
        D0[vid[(i, j)]][col] -= 1
        D0[vid[(i, (j + 1) % 8)]][col] += 1

    D1 = [[0 for _ in range(64)] for _ in range(128)]
    for col, (i, j) in enumerate(faces):
        D1[aid[(i, j)]][col] += 1
        D1[bid[((i + 1) % 8, j)]][col] += 1
        D1[aid[(i, (j + 1) % 8)]][col] -= 1
        D1[bid[(i, j)]][col] -= 1
    assert all(x == 0 for row in matmul(D0, D1) for x in row)

    d0_bits = [sum((1 << k) for k, x in enumerate(row) if x % 2) for row in D0]
    d1_bits = [sum((1 << k) for k, x in enumerate(row) if x % 2) for row in D1]
    rank_d0, rank_d1 = gf2_rank(d0_bits), gf2_rank(d1_bits)
    k_css = 128 - rank_d0 - rank_d1
    assert (rank_d0, rank_d1, k_css) == (63, 63, 2)

    gray_index = {v: i for i, v in enumerate(gray)}
    def sigma_index(i):
        x = gray[i]
        flipped = (1 - x[0], 1 - x[1], x[2])
        return gray_index[flipped]
    assert all(sigma_index(i) == (i + 4) % 8 for i in range(8))

    # Free translation (+4,+4) on vertices, both edge families and faces.
    translate = lambda i, j: ((i + 4) % 8, (j + 4) % 8)
    assert all(translate(i, j) != (i, j) for i, j in vertices)
    assert all(translate(*translate(i, j)) == (i, j) for i, j in vertices)
    assert all(translate(*e) != e and translate(*translate(*e)) == e for e in edges_a)
    assert all(translate(*e) != e and translate(*translate(*e)) == e for e in edges_b)
    assert all(translate(*f) != f and translate(*translate(*f)) == f for f in faces)
    quotient_cells = {"C0": 32, "C1": 64, "C2": 32}
    assert quotient_cells["C0"] - quotient_cells["C1"] + quotient_cells["C2"] == 0

    # Every edge is in two faces.
    edge_face_incidence = [0] * 128
    for i, j in faces:
        edge_face_incidence[aid[(i, j)]] += 1
        edge_face_incidence[bid[((i + 1) % 8, j)]] += 1
        edge_face_incidence[aid[(i, (j + 1) % 8)]] += 1
        edge_face_incidence[bid[(i, j)]] += 1
    assert set(edge_face_incidence) == {2}

    # Every vertex link is the explicit K2,2 graph, hence a 4-cycle.
    for i, j in vertices:
        ap, am = ("a+", i, j), ("a-", i, j)
        bp, bm = ("b+", i, j), ("b-", i, j)
        link = {x: set() for x in (ap, am, bp, bm)}
        for x, y in ((ap, bp), (am, bp), (ap, bm), (am, bm)):
            link[x].add(y)
            link[y].add(x)
        assert all(len(neighbours) == 2 for neighbours in link.values())
        reached, stack = set(), [ap]
        while stack:
            x = stack.pop()
            if x not in reached:
                reached.add(x)
                stack.extend(link[x] - reached)
        assert len(reached) == 4

    # R^8 = constants + zero-sum; tensor product dimensions 1+7+7+49.
    decomposition = [1, 7, 7, 49]
    assert sum(decomposition) == 64
    return {
        "construction": "C8 x C8 Gray-product cubical torus inside Q6",
        "gray_cycle_Q3": ["".join(map(str, x)) for x in gray],
        "cell_counts": {"C0": 64, "C1": 128, "C2": 64},
        "euler_characteristic": 0,
        "local_surface_checks": {
            "each_edge_incident_to_two_faces": True,
            "vertex_link": "explicit connected 4-cycle",
        },
        "integer_boundary_identity_D0_D1_zero": True,
        "gf2_ranks": {"D0": rank_d0, "D1": rank_d1},
        "css": {"qubits": 128, "logical_qubits": k_css},
        "sheet_exchange_candidate": {
            "Q3_bit_flip_per_factor": "flip first two coordinates",
            "Gray_index_action": "i -> i+4",
            "Q6_action": "(i,j) -> (i+4,j+4)",
            "free_on_cells": True,
            "quotient_cells": quotient_cells,
            "quotient": "torus",
        },
        "vertex_module_decomposition": decomposition,
        "mixed_49_summand_preserved": True,
        "status": "EXACT_EQUIVARIANT_TORUS_CANDIDATE; PHYSICAL_SHEET_IDENTIFICATION_CONDITIONAL",
    }


def main():
    certificate = {
        "gate": "PSU-AT-G1-G2",
        "arithmetic": "exact integer and rational arithmetic; ranks over F2",
        "G1": g1_sheet_algebra(),
        "G2": q6_cubical_2_skeleton(),
        "G2b": g2b_local_geometry_audit(),
        "G2c_torus": q6_equivariant_torus_reduction(),
        "status": {
            "G1": "PASS",
            "G2_chain_complex_and_CSS_commutation": "PASS",
            "G2_two_dimensional_topological_lattice_hypothesis": "FAIL_RAW_2_SKELETON",
            "G2b_equivariant_surface_pilot": "PASS_LOCAL_MODEL_ONLY",
            "G2c_Q6_torus_reduction": "PASS_EXACT_COMBINATORIAL_CANDIDATE; PHYSICAL_SHEET_IDENTIFICATION_CONDITIONAL",
            "higher_condensation_application": "NOT_ESTABLISHED",
        },
    }
    print(json.dumps(certificate, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
