#!/usr/bin/env python3
"""Exact finite Q6 antipodal chain/cochain and PSU--Anti-Twin audit.

All matrices have integer entries. Edge and square orientations are fixed
canonically by increasing bit directions. This is a finite-complex certificate,
not a physical PSU connection or wormhole solution.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np

N_VERTICES = 64
N_EDGES = 192
N_SQUARES = 240

def antipode(vertex: int) -> int:
    return 63 - vertex


def build_complex():
    """Return canonically oriented Q6 edges/squares and coboundary matrices."""
    edges = []
    edge_index = {}
    for vertex in range(N_VERTICES):
        for direction in range(6):
            if (vertex >> direction) & 1:
                continue
            edge_index[(vertex, vertex ^ (1 << direction))] = len(edges)
            edges.append((vertex, vertex ^ (1 << direction), direction))

    d0 = np.zeros((N_VERTICES, N_EDGES), dtype=np.int64)
    for edge_id, (tail, head, _direction) in enumerate(edges):
        d0[tail, edge_id] = -1
        d0[head, edge_id] = 1

    squares = []
    square_index = {}
    for vertex in range(N_VERTICES):
        for i in range(6):
            if (vertex >> i) & 1:
                continue
            for j in range(i + 1, 6):
                if (vertex >> j) & 1:
                    continue
                vertices = frozenset((
                    vertex,
                    vertex ^ (1 << i),
                    vertex ^ (1 << i) ^ (1 << j),
                    vertex ^ (1 << j),
                ))
                square_index[vertices] = len(squares)
                walk = (
                    vertex,
                    vertex ^ (1 << i),
                    vertex ^ (1 << i) ^ (1 << j),
                    vertex ^ (1 << j),
                    vertex,
                )
                terms = []
                for tail, head in zip(walk[:-1], walk[1:]):
                    if (tail, head) in edge_index:
                        terms.append((edge_index[(tail, head)], 1))
                    else:
                        terms.append((edge_index[(head, tail)], -1))
                squares.append((vertices, terms))

    d1 = np.zeros((N_SQUARES, N_EDGES), dtype=np.int64)
    for square_id, (_vertices, terms) in enumerate(squares):
        for edge_id, sign in terms:
            d1[square_id, edge_id] += sign

    assert len(edges) == N_EDGES
    assert len(squares) == N_SQUARES
    return edges, edge_index, squares, square_index, d0, d1


def build_antipodal_actions(edges, edge_index, squares, square_index):
    """Signed permutation matrices on vertices, oriented edges and squares."""
    p0 = np.zeros((N_VERTICES, N_VERTICES), dtype=np.int64)
    for vertex in range(N_VERTICES):
        p0[antipode(vertex), vertex] = 1

    p1 = np.zeros((N_EDGES, N_EDGES), dtype=np.int64)
    for edge_id, (tail, head, _direction) in enumerate(edges):
        image_id = edge_index[(antipode(head), antipode(tail))]
        p1[image_id, edge_id] = -1

    p2 = np.zeros((N_SQUARES, N_SQUARES), dtype=np.int64)
    for square_id, (vertices, _terms) in enumerate(squares):
        image_vertices = frozenset(antipode(v) for v in vertices)
        image_id = square_index[image_vertices]
        p2[image_id, square_id] = 1

    return p0, p1, p2


def build_candidate_connection(edges):
    """a(v, direction 0)=(-1)^(v_1+v_2), zero on other directions."""
    a = np.zeros(192, dtype=np.int64)
    for k, (tail, _head, direction) in enumerate(edges):
        if direction == 0:
            parity = ((tail >> 1) & 1) + ((tail >> 2) & 1)
            a[k] = -1 if parity % 2 else 1
    return a


def audit():
    edges, edge_index, squares, square_index, d0, d1 = build_complex()
    p0, p1, p2 = build_antipodal_actions(
        edges, edge_index, squares, square_index
    )
    a_minus = build_candidate_connection(edges)
    a_plus = a_minus.copy()

    # Cochain pullbacks are represented by transpose actions.
    a_minus_pullback = p1.T @ a_minus
    f_minus = d1 @ a_minus
    f_minus_pullback = p2.T @ f_minus
    f_plus = d1 @ a_plus

    # Chain-map identities and involutions.
    chain0 = p0 @ d0 - d0 @ p1
    chain1 = p1 @ d1.T - d1.T @ p2
    inv0 = p0 @ p0 - np.eye(64, dtype=np.int64)
    inv1 = p1 @ p1 - np.eye(192, dtype=np.int64)
    inv2 = p2 @ p2 - np.eye(240, dtype=np.int64)

    # Anti-Twin connection law: a_+ = -A^*a_- + d chi.
    # This candidate is checked in the zero-gauge representative chi=0.
    connection_residual = a_plus + a_minus_pullback

    # Since F=d a and d commutes with pullback, the minus sign in the
    # connection law MUST also appear in curvature: F_+ = -A^*F_-.
    curvature_residual = f_plus + f_minus_pullback

    # A direct identity check: A^*F_- = -F_- for this candidate.
    curvature_parity_residual = f_minus_pullback + f_minus

    result = {
        "schema": "q6-psu-antitwin-connection-audit-v1",
        "epistemic_status": "EXACT_FINITE_INTEGER_CERTIFICATE",
        "scope": "finite cubical Q6 complex; not a physical wormhole solution",
        "counts": {"vertices": 64, "edges": 192, "square_faces": 240},

    a_minus = build_candidate_connection(edges)
    # The candidate is tested in the zero-gauge representative chi=0.
    a_plus = a_minus.copy()
    a_minus_pullback = p1.T @ a_minus
    f_minus = d1 @ a_minus
    f_plus = d1 @ a_plus
    f_minus_pullback = p2.T @ f_minus

    chain0 = p0 @ d0 - d0 @ p1
    chain1 = p1 @ d1.T - d1.T @ p2
    inv0 = p0 @ p0 - np.eye(N_VERTICES, dtype=np.int64)
    inv1 = p1 @ p1 - np.eye(N_EDGES, dtype=np.int64)
    inv2 = p2 @ p2 - np.eye(N_SQUARES, dtype=np.int64)

    # Anti-Twin law: a_+ = -A^*a_- + d chi.
    connection_residual = a_plus + a_minus_pullback
    # Exterior differentiation preserves the sign: F_+ = -A^*F_-.
    curvature_residual = f_plus + f_minus_pullback
    curvature_parity_residual = f_minus_pullback + f_minus

    exact_checks = (
        np.array_equal(inv0, np.zeros_like(inv0))
        and np.array_equal(inv1, np.zeros_like(inv1))
        and np.array_equal(inv2, np.zeros_like(inv2))
        and np.array_equal(chain0, np.zeros_like(chain0))
        and np.array_equal(chain1, np.zeros_like(chain1))
        and np.array_equal(connection_residual, np.zeros_like(connection_residual))
        and np.array_equal(curvature_residual, np.zeros_like(curvature_residual))
        and np.array_equal(
            curvature_parity_residual, np.zeros_like(curvature_parity_residual)
        )
    )

    return {
        "schema": "q6-psu-antitwin-connection-audit-v1",
        "epistemic_status": "EXACT_FINITE_INTEGER_CERTIFICATE",
        "scope": "finite cubical Q6 complex; not a physical wormhole solution",
        "counts": {
            "vertices": N_VERTICES,
            "edges": N_EDGES,
            "square_faces": N_SQUARES,
        },
        "candidate_connection": {
            "definition": "a(v,0)=(-1)^(v_1+v_2); a(v,i)=0 for i!=0",
            "nonzero_edge_count": int(np.count_nonzero(a_minus)),
            "values": sorted(int(x) for x in np.unique(a_minus)),
            "gauge": "chi=0 representative",
        },
        "antipodal_actions": {
            "vertex_involution_max_abs": int(np.max(np.abs(inv0))),
            "signed_edge_involution_max_abs": int(np.max(np.abs(inv1))),
            "square_involution_max_abs": int(np.max(np.abs(inv2))),
            "boundary0_intertwining_max_abs": int(np.max(np.abs(chain0))),
            "boundary1_intertwining_max_abs": int(np.max(np.abs(chain1))),
        },
        "connection": {
            "pullback_definition": "A^*a = P1.T @ a",
            "anti_twin_law": "a_plus = -A^*a_minus + d chi",
            "zero_gauge_residual_max_abs": int(
                np.max(np.abs(connection_residual))
            ),
        },
        "curvature": {
            "definition": "F = D1 @ a",
            "anti_twin_law": "F_plus = -A^*F_minus",
            "nonzero_face_count": int(np.count_nonzero(f_minus)),
            "values": sorted(int(x) for x in np.unique(f_minus)),
            "pullback_oddness_residual_max_abs": int(
                np.max(np.abs(curvature_parity_residual))
            ),
            "anti_twin_residual_max_abs": int(
                np.max(np.abs(curvature_residual))
            ),
        },
        "all_exact_checks_pass": bool(exact_checks),
        "important_correction": (
            "Given a_plus=-A^*a_minus+d chi, exterior differentiation gives "
            "F_plus=-A^*F_minus, not +A^*F_minus."
        ),
    }
    return result


if __name__ == "__main__":
    report = audit()
    output = Path("docs/research/Q6_PSU_ANTITWIN_CONNECTION_AUDIT.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    output.write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(report, indent=2))
