#!/usr/bin/env python3
"""Exact matrix audit for T006/T007: Q6 cycles and the five rational D5 modes.

All matrix calculations are over Z or Q using SymPy.  The audit rebuilds the
oriented cubical incidence matrices and a fundamental integral cycle basis,
then verifies the exact 12-eigenspace used by the Q6-D5 mode map.

It does NOT numerically evaluate the complete rank-124 Wilson fibre sum.
"""
from __future__ import annotations

import hashlib
import json
from itertools import combinations
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audits" / "T007_Q6_REAL_MATRIX_CERTIFICATE.json"


def matrix_digest(matrix: sp.Matrix) -> str:
    payload = ";".join(
        ",".join(str(matrix[i, j]) for j in range(matrix.cols))
        for i in range(matrix.rows)
    )
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def build_q6_incidence():
    """Rebuild the repository's oriented Q6 cubical cochain matrices."""
    masks = tuple(1 << (5 - d) for d in range(6))
    edges: list[tuple[int, int, int]] = []
    edge_index: dict[tuple[int, int], int] = {}
    for vertex in range(64):
        for axis, mask in enumerate(masks):
            other = vertex ^ mask
            if vertex < other:
                edge_index[(vertex, other)] = len(edges)
                edges.append((vertex, other, axis))

    faces = []
    for i, j in combinations(range(6), 2):
        for vertex in range(64):
            if vertex & masks[i] or vertex & masks[j]:
                continue
            cycle = (
                vertex,
                vertex ^ masks[i],
                vertex ^ masks[i] ^ masks[j],
                vertex ^ masks[j],
            )
            faces.append((vertex, i, j, cycle))

    d0 = sp.zeros(192, 64)
    for row, (a, b, _axis) in enumerate(edges):
        d0[row, a] = -1
        d0[row, b] = 1

    d1 = sp.zeros(240, 192)
    for row, (_v, _i, _j, cycle) in enumerate(faces):
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            edge = edge_index[(a, b) if a < b else (b, a)]
            d1[row, edge] += 1 if a < b else -1

    return d0, d1, edges, edge_index


def build_integral_cycle_basis(edges, edge_index):
    """Build the fundamental Z-basis of ker(D0^T) from a spanning tree."""
    adjacency = [[] for _ in range(64)]
    for edge_id, (a, b, _axis) in enumerate(edges):
        adjacency[a].append((b, edge_id))
        adjacency[b].append((a, edge_id))

    parent = [-1] * 64
    seen = {0}
    queue = [0]
    tree_edges = set()
    for vertex in queue:
        for neighbour, edge_id in adjacency[vertex]:
            if neighbour not in seen:
                seen.add(neighbour)
                parent[neighbour] = vertex
                tree_edges.add(edge_id)
                queue.append(neighbour)

    if len(seen) != 64 or len(tree_edges) != 63:
        raise ArithmeticError("Q6 graph is not connected")

    def tree_path(start: int, goal: int):
        ancestors = {}
        vertex = start
        while vertex != -1:
            ancestors[vertex] = True
            vertex = parent[vertex]
        vertex = goal
        goal_chain = []
        while vertex not in ancestors:
            goal_chain.append(vertex)
            vertex = parent[vertex]
        lca = vertex
        start_chain = []
        vertex = start
        while vertex != lca:
            start_chain.append(vertex)
            vertex = parent[vertex]
        vertices = start_chain + [lca] + list(reversed(goal_chain))
        return list(zip(vertices[:-1], vertices[1:]))

    cycles = []
    chord_ids = []
    for chord, (a, b, _axis) in enumerate(edges):
        if chord in tree_edges:
            continue
        cycle = [0] * 192
        cycle[chord] = 1
        for u, v in tree_path(b, a):
            edge_id = edge_index[(u, v) if u < v else (v, u)]
            cycle[edge_id] += 1 if u < v else -1
        cycles.append(cycle)
        chord_ids.append(chord)

    cmat = sp.Matrix(cycles)
    # Each fundamental cycle has coefficient 1 on its own chord and 0 on
    # every other chord: this certifies a full integral cycle-lattice basis.
    chord_block = cmat[:, chord_ids]
    if chord_block != sp.eye(129):
        raise ArithmeticError("fundamental-cycle chord block is not identity")
    return cmat, chord_ids


def integerize_rational_vector(vector: sp.Matrix) -> sp.Matrix:
    denominator = sp.ilcm(*[int(value.q) for value in vector])
    values = [int(value * denominator) for value in vector]
    common = int(sp.igcd(*values)) if any(values) else 1
    return sp.Matrix([value // common for value in values])


def audit():
    d0, d1, edges, edge_index = build_q6_incidence()
    cycles, chord_ids = build_integral_cycle_basis(edges, edge_index)

    # Exact cubical incidence and graph-cycle ranks.
    assert d1 * d0 == sp.zeros(240, 64)
    assert d0.rank() == 63
    assert d1.rank() == 129
    assert cycles.shape == (129, 192)
    assert cycles.rank() == 129
    assert d0.T * cycles.T == sp.zeros(64, 129)

    # Exact rational eigenspace used for the five D5 modes.
    hodge_edge = d1.T * d1
    eigenspace = (hodge_edge - 12 * sp.eye(192)).nullspace()
    if len(eigenspace) != 5:
        raise ArithmeticError(
            f"expected dim ker(D1^T D1 - 12 I)=5, got {len(eigenspace)}"
        )
    v = sp.Matrix.hstack(*eigenspace)
    assert hodge_edge * v == 12 * v
    assert d0.T * v == sp.zeros(64, 5)

    # Rational mode map on the integral cycle coordinates.
    mode_map = cycles * v
    if mode_map.rank() != 5:
        raise ArithmeticError("cycle-to-mode map does not have rational rank 5")

    rational_kernel = mode_map.T.nullspace()
    if len(rational_kernel) != 124:
        raise ArithmeticError(
            f"expected rational kernel dimension 124, got {len(rational_kernel)}"
        )
    witnesses = sp.Matrix.vstack(
        *[integerize_rational_vector(vector).T for vector in rational_kernel]
    )
    assert witnesses.rank() == 124
    assert witnesses * mode_map == sp.zeros(124, 5)

    # Saturation is proved algebraically, not inferred from the witness rows.
    # Z1=ker(D0_boundary: Z^192 -> Z^64) is saturated because Z^64 is
    # torsion-free.  The fundamental-cycle matrix identifies Z^129 with Z1.
    # K_Z=ker(M: Z^129 -> Q^5) is saturated for the same reason.  Hence
    # L=K_Z*C is saturated in Z^192 (two-stage saturation argument).
    # Thus Z^129/K_Z embeds in Q^5 and has no finite torsion.
    return {
        "audit": "T006_T007_Q6_REAL_MATRIX_EXACT_AUDIT",
        "status": "EXACT_CERTIFICATE",
        "base_field": "Q (integer input matrices; exact rational nullspace/rank)",
        "q6": {
            "vertices": 64,
            "edges": 192,
            "square_faces": 240,
            "D0_cochain_shape": list(d0.shape),
            "D0_boundary_shape": list(d0.T.shape),
            "D1_shape": list(d1.shape),
            "rank_D0": d0.rank(),
            "rank_D1": d1.rank(),
            "D1_D0_zero_exact": True,
            "boundary_annihilates_cycle_basis_exact": d0.T * cycles.T == sp.zeros(64, 129),
        },
        "cycle_lattice": {
            "basis_shape": list(cycles.shape),
            "rank": cycles.rank(),
            "integer_gauss_law_exact": True,
            "fundamental_chord_block_identity": True,
            "rank_Z1": 129,
            "Z1_saturated_in_Z192": True,
            "basis_sha256": matrix_digest(cycles),
        },
        "d5_mode_map": {
            "operator": "D1^T D1",
            "eigenvalue": 12,
            "eigenspace_dimension_exact": v.cols,
            "eigen_equation_exact": True,
            "contained_in_cycle_space_exact": True,
            "cycle_to_mode_matrix_shape": list(mode_map.shape),
            "cycle_to_mode_rank_Q": mode_map.rank(),
            "integer_kernel_rank": witnesses.rank(),
            "integer_kernel_witnesses_annihilated_exact": True,
            "kernel_saturated": True,
            "L_saturated_in_Z192": True,
            "quotient_rank": 5,
            "quotient_torsion_free": True,
            "mode_map_sha256": matrix_digest(mode_map),
            "interpretation": (
                "Z^129/K_Z embeds as a rank-five subgroup of Q^5; "
                "the annihilator quotient H_L/G is therefore a connected 5-torus."
            ),
        },
        "scope": {
            "certified": [
                "exact Q6 real/integer incidence matrices and ranks",
                "exact 12-eigenspace dimension five over Q",
                "exact cycle-to-mode rank five",
                "exact rational kernel dimension 124",
                "full integral fundamental cycle basis",
                "saturation and torsion-freeness by kernel argument",
            ],
            "not_certified": [
                "numerical evaluation of the complete rank-124 Wilson fibre sum",
                "a Wilson-to-Hua/Bergman density limit",
                "a physical 3+1-dimensional reduction",
            ],
        },
    }


if __name__ == "__main__":
    result = audit()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "audit": result["audit"],
        "status": result["status"],
        "rank_D0": result["q6"]["rank_D0"],
        "rank_D1": result["q6"]["rank_D1"],
        "cycle_rank": result["cycle_lattice"]["rank"],
        "eigenspace_dimension": result["d5_mode_map"]["eigenspace_dimension_exact"],
        "mode_map_rank": result["d5_mode_map"]["cycle_to_mode_rank_Q"],
        "integer_kernel_rank": result["d5_mode_map"]["integer_kernel_rank"],
        "quotient_rank": result["d5_mode_map"]["quotient_rank"],
    }, indent=2))
