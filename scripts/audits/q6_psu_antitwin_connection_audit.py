#!/usr/bin/env python3
"""Exact finite Q6 antipodal chain/cochain and PSU--Anti-Twin audit."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np


def antipode(v: int) -> int:
    return 63 - v


def build_complex():
    edges, edge_index = [], {}
    for v in range(64):
        for i in range(6):
            if not ((v >> i) & 1):
                edge_index[(v, v ^ (1 << i))] = len(edges)
                edges.append((v, v ^ (1 << i), i))
    d0 = np.zeros((64, 192), dtype=np.int64)
    for k, (tail, head, _) in enumerate(edges):
        d0[tail, k], d0[head, k] = -1, 1

    squares, square_index = [], {}
    for v in range(64):
        for i in range(6):
            if (v >> i) & 1: continue
            for j in range(i + 1, 6):
                if (v >> j) & 1: continue
                vertices = frozenset((v, v ^ (1 << i), v ^ (1 << i) ^ (1 << j), v ^ (1 << j)))
                square_index[vertices] = len(squares)
                walk = (v, v ^ (1 << i), v ^ (1 << i) ^ (1 << j), v ^ (1 << j), v)
                terms = []
                for x, y in zip(walk[:-1], walk[1:]):
                    terms.append((edge_index[(x, y)], 1) if (x, y) in edge_index else (edge_index[(y, x)], -1))
                squares.append((vertices, terms))
    d1 = np.zeros((240, 192), dtype=np.int64)
    for row, (_, terms) in enumerate(squares):
        for edge_id, sign in terms: d1[row, edge_id] += sign
    assert len(edges) == 192 and len(squares) == 240
    return edges, edge_index, squares, square_index, d0, d1


def build_antipodal_actions(edges, edge_index, squares, square_index):
    p0 = np.zeros((64, 64), dtype=np.int64)
    for v in range(64): p0[antipode(v), v] = 1
    p1 = np.zeros((192, 192), dtype=np.int64)
    for k, (tail, head, _) in enumerate(edges):
        p1[edge_index[(antipode(head), antipode(tail))], k] = -1
    p2 = np.zeros((240, 240), dtype=np.int64)
    for row, (vertices, _) in enumerate(squares):
        p2[square_index[frozenset(antipode(v) for v in vertices)], row] = 1
    return p0, p1, p2


def build_candidate_connection(edges):
    a = np.zeros(192, dtype=np.int64)
    for k, (tail, _, direction) in enumerate(edges):
        if direction == 0:
            parity = ((tail >> 1) & 1) + ((tail >> 2) & 1)
            a[k] = -1 if parity % 2 else 1
    return a


def audit():
    edges, edge_index, squares, square_index, d0, d1 = build_complex()
    p0, p1, p2 = build_antipodal_actions(edges, edge_index, squares, square_index)
    a_minus = build_candidate_connection(edges)
    a_plus = a_minus.copy()
    a_pull = p1.T @ a_minus
    f_minus, f_plus = d1 @ a_minus, d1 @ a_plus
    f_pull = p2.T @ f_minus
    zero0 = np.zeros((64, 64), dtype=np.int64)
    zero1 = np.zeros((192, 192), dtype=np.int64)
    zero2 = np.zeros((240, 240), dtype=np.int64)
    chain0 = p0 @ d0 - d0 @ p1
    chain1 = p1 @ d1.T - d1.T @ p2
    conn_res = a_plus + a_pull
    curv_res = f_plus + f_pull
    curv_odd = f_pull + f_minus
    result = {
        "schema": "q6-psu-antitwin-connection-audit-v1",
        "epistemic_status": "EXACT_FINITE_INTEGER_CERTIFICATE",
        "scope": "finite cubical Q6 complex; not a physical wormhole solution",
        "counts": {"vertices": 64, "edges": 192, "square_faces": 240},
        "candidate_connection": {"definition": "a(v,0)=(-1)^(v_1+v_2); zero otherwise", "nonzero_edge_count": int(np.count_nonzero(a_minus))},
        "antipodal_actions": {
            "vertex_involution_max_abs": int(np.max(np.abs(p0 @ p0 - np.eye(64, dtype=np.int64)))),
            "signed_edge_involution_max_abs": int(np.max(np.abs(p1 @ p1 - np.eye(192, dtype=np.int64)))),
            "square_involution_max_abs": int(np.max(np.abs(p2 @ p2 - np.eye(240, dtype=np.int64)))),
            "boundary0_intertwining_max_abs": int(np.max(np.abs(chain0))),
            "boundary1_intertwining_max_abs": int(np.max(np.abs(chain1))),
        },
        "connection": {"pullback_definition": "A^*a=P1.T@a", "anti_twin_law": "a_plus=-A^*a_minus+d chi", "zero_gauge_residual_max_abs": int(np.max(np.abs(conn_res)))},
        "curvature": {"definition": "F=D1@a", "anti_twin_law": "F_plus=-A^*F_minus", "nonzero_face_count": int(np.count_nonzero(f_minus)), "pullback_oddness_residual_max_abs": int(np.max(np.abs(curv_odd))), "anti_twin_residual_max_abs": int(np.max(np.abs(curv_res)))},
        "all_exact_checks_pass": bool(
            np.array_equal(p0 @ p0, np.eye(64, dtype=np.int64))
            and np.array_equal(p1 @ p1, np.eye(192, dtype=np.int64))
            and np.array_equal(p2 @ p2, np.eye(240, dtype=np.int64))
            and np.array_equal(chain0, zero0) and np.array_equal(chain1, zero1)
            and np.array_equal(conn_res, np.zeros(192, dtype=np.int64))
            and np.array_equal(curv_res, np.zeros(240, dtype=np.int64))
            and np.array_equal(curv_odd, np.zeros(240, dtype=np.int64))
        ),
        "important_correction": "a_plus=-A^*a_minus+d chi implies F_plus=-A^*F_minus, not +A^*F_minus."
    }
    return result


if __name__ == "__main__":
    report = audit()
    Path("docs/research/Q6_PSU_ANTITWIN_CONNECTION_AUDIT.json").write_text(json.dumps(report, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
