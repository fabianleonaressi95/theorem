#!/usr/bin/env python3
"""Exact certificate for the vertex-wedge double of the cubical 2-skeleton Q6.

Uses the repository's canonical cubical incidence generator. All ranks are over Q
and all boundary identities are checked over Z via SymPy exact matrices.
"""
from __future__ import annotations

from collections import deque
from hashlib import sha256
import json
from pathlib import Path
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from generate_q6_adiprasito_matrices import build_cubical  # noqa: E402

OUT = ROOT / "data" / "q6_vertex_wedge_matroid_double_certificate.json"


def digest_matrix(matrix: sp.Matrix) -> str:
    payload = {
        "shape": list(matrix.shape),
        "entries": [[int(matrix[i, j]) for j in range(matrix.cols)]
                    for i in range(matrix.rows)],
    }
    return sha256(json.dumps(payload, separators=(",", ":")).encode()).hexdigest()


def connected_components_from_circuits(n: int, supports: list[list[int]]) -> list[list[int]]:
    adj = [set() for _ in range(n)]
    for support in supports:
        for a in support:
            adj[a].update(x for x in support if x != a)
    unseen = set(range(n))
    comps = []
    while unseen:
        seed = min(unseen)
        seen = {seed}
        queue = deque([seed])
        unseen.remove(seed)
        while queue:
            u = queue.popleft()
            for v in adj[u] & unseen:
                unseen.remove(v)
                seen.add(v)
                queue.append(v)
        comps.append(sorted(seen))
    return comps


def main() -> dict:
    D0, D1, D2 = build_cubical()
    # D1 has one row per square and one column per edge; B2 = boundary map.
    B2 = D1.T
    assert D0.shape == (192, 64)
    assert D1.shape == (240, 192)
    assert D2.shape == (160, 240)
    assert D1 * D0 == sp.zeros(240, 64)
    assert D2 * D1 == sp.zeros(160, 192)

    rank_d0 = int(D0.rank())
    rank_b2 = int(B2.rank())
    assert rank_d0 == 63
    assert rank_b2 == 129
    assert D2.rank() == 111

    # Each 3-cube boundary is a six-element circuit of M(B2).
    circuit_supports = []
    local_circuit_checks = 0
    for row in range(D2.rows):
        support = [j for j in range(D2.cols) if D2[row, j] != 0]
        assert len(support) == 6
        relation = sp.Matrix([D2[row, j] for j in support])
        assert B2[:, support] * relation == sp.zeros(B2.rows, 1)
        local_rows = sorted({i for j in support for i in range(B2.rows)
                             if B2[i, j] != 0})
        local = B2[local_rows, support]
        assert local.rank() == 5
        for omitted in range(6):
            cols = [j for j in range(6) if j != omitted]
            assert local[:, cols].rank() == 5
            local_circuit_checks += 1
        circuit_supports.append(support)

    components = connected_components_from_circuits(240, circuit_supports)
    assert [len(c) for c in components] == [240]

    # Vertex-only pushout: two regular CW copies share the 64 0-cells only.
    # Barycentric subdivision is the order complex of the face poset; hence
    # each half has 496 vertices, 2304 edges and 1920 triangles.
    # The two subdivisions intersect in exactly the 64 original 0-cells.
    f0_half = 64 + 192 + 240
    f1_half = 2 * 192 + 4 * 240 + 4 * 240
    f2_half = 8 * 240
    assert (f0_half, f1_half, f2_half) == (496, 2304, 1920)
    f_double = (64 + 2 * (f0_half - 64), 2 * f1_half, 2 * f2_half)
    assert f_double == (928, 4608, 3840)
    chi_double = f_double[0] - f_double[1] + f_double[2]
    assert chi_double == 160

    # The two copies have disjoint 1-cell and 2-cell bases, so the doubled
    # boundary matrix is block diagonal. Its exact rank is twice rank(B2).
    doubled_shape = (2 * B2.rows, 2 * B2.cols)
    doubled_rank = 2 * rank_b2
    doubled_nullity = doubled_shape[1] - doubled_rank
    assert doubled_shape == (384, 480)
    assert doubled_rank == 258
    assert doubled_nullity == 222

    cert = {
        "schema": "q6-vertex-wedge-matroid-double-v1",
        "coefficient_field": "Q",
        "integral_boundary_coefficients": True,
        "interface": {"cells": "0-cells only", "cardinality": 64},
        "input": {
            "vertices": 64, "edges": 192, "squares": 240,
            "cubes_used_for_circuit_witnesses": 160,
            "D0_shape": list(D0.shape), "D1_shape": list(D1.shape),
            "D2_shape": list(D2.shape),
            "D0_sha256": digest_matrix(D0),
            "D1_sha256": digest_matrix(D1),
            "D2_sha256": digest_matrix(D2),
        },
        "chain_certificates": {
            "D1_D0_zero": True, "D2_D1_zero": True,
            "rank_D0": rank_d0, "rank_boundary2": rank_b2,
            "rank_D2": int(D2.rank()),
            "H1_of_2_skeleton_rank": 0,
            "H2_of_2_skeleton_rank": 240 - rank_b2,
        },
        "matroid": {
            "name": "M2(Q6) = column matroid of boundary2 = column matroid of D1.T",
            "ground_set_size": 240, "rank": rank_b2,
            "nullity": 240 - rank_b2,
            "3_cube_circuit_witnesses": len(circuit_supports),
            "proper_five_face_subsets_independent_checks": local_circuit_checks,
            "circuit_adjacency_components": [len(c) for c in components],
            "connected": len(components) == 1,
        },
        "double": {
            "topological_model": "Q6^(2)_+ union_{64 vertices} Q6^(2)_-",
            "simplicial_model": "barycentric subdivision of the regular-CW pushout",
            "intersection_f_vector": [64, 0, 0],
            "barycentric_f_vector": list(f_double),
            "euler_characteristic": chi_double,
            "fundamental_group": "free group of rank 63",
            "betti_numbers_b0_b1_b2": [1, 63, 222],
        },
        "doubled_matroid": {
            "construction": "direct sum M2(Q6) plus M2(Q6)",
            "matrix_shape": list(doubled_shape),
            "ground_set_size": doubled_shape[1],
            "rank": doubled_rank,
            "nullity": doubled_nullity,
            "components": 2,
        },
        "nested_set_geometry": {
            "status": "DEFINED_FACTORWISE; toric realization not certified by this audit",
            "building_set": "maximal building set in each connected-component flat lattice",
            "fan": "product of the two maximal nested-set fans",
            "factor_dimensions": [rank_b2 - 1, rank_b2 - 1],
            "product_fan_dimension": 2 * (rank_b2 - 1),
            "factorwise_chow_top_degree": [rank_b2 - 1, rank_b2 - 1],
            "tensor_product_top_degree": 2 * (rank_b2 - 1),
        },
        "nonclaims": [
            "No identification of the simplicial barycentric double with a manifold.",
            "No complete/projective toric compactification is certified here.",
            "No equality with an independently defined Adiprasito metro algebra is claimed.",
            "No numerical enumeration of all flats or nested sets is claimed.",
        ],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n")
    print("Q6 vertex-wedge matroid double: PASS")
    print(f"M2(Q6): 240 elements, rank {rank_b2}, nullity {240-rank_b2}, connected")
    print(f"double: barycentric f-vector {f_double}, chi={chi_double}")
    print(f"double matroid: 480 elements, rank {doubled_rank}, nullity {doubled_nullity}")
    print(f"local circuit minimality checks: {local_circuit_checks}")
    print(f"certificate: {OUT}")
    return cert


if __name__ == "__main__":
    main()
