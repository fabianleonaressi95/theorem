#!/usr/bin/env python3
"""Gauge covariance of the dual B7 cellular coboundary D1.

The dual 2-cells correspond to the 9 primal vertices. Each dual face boundary
is oriented by the listed cyclic sequence. Edge stalks are expressed in the
canonical head-vertex frame. Face stalks are expressed in the chosen base
dual-vertex frame. This checks D1_BGTD G1 = G2 D1_C7.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
AUDIT = ROOT / "scripts" / "audits" / "q6_b7_c7_gauge_intertwining_audit.py"
N = 7
TAU = 2.0 * math.pi
TOL = 1e-8


def rot(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s], [s, c]])


def edge_data():
    edges = []
    for i in range(N):
        edges.append((N + i, i, f"e{i}", i))
    for i in range(N):
        edges.append(((i - 1) % N, i, f"a{i}", N + i))
    for i in range(N):
        edges.append((N + i, N + (i - 1) % N, f"b{i}", 2 * N + i))
    return edges


def dual_face_cycles():
    # A and B are the two apex dual faces; v_i are the seven equatorial ones.
    # A: a_1,...,a_6,a_0, based at U_0.
    apex_a = [((i - 1) % N, i, N + i, +1)
              for i in list(range(1, N)) + [0]]
    # B: b_0,b_6,...,b_1, based at L_0.
    apex_b = [(N + i, N + (i - 1) % N, 2 * N + i, +1)
              for i in [0] + list(range(N - 1, 0, -1))]
    result = [("A", 0, apex_a), ("B", N, apex_b)]
    # v_i: a_i - e_i + b_i + e_(i-1), based at U_(i-1).
    for i in range(N):
        prev = (i - 1) % N
        cycle = [
            (prev, i, N + i, +1),
            (i, N + i, i, -1),
            (N + i, N + prev, 2 * N + i, +1),
            (N + prev, prev, prev, +1),
        ]
        result.append((f"v{i}", prev, cycle))
    return result


def main():
    data = json.loads(subprocess.check_output(
        [sys.executable, str(AUDIT)], text=True
    ))
    bgtd = data["bgtd_edge_angles_radians"]
    fit = data["fit_edge_angles_radians"]
    phase_data = data["vertex_gauge_phases_radians"]
    phi = ([phase_data[f"U{i}"] for i in range(N)]
           + [phase_data[f"L{i}"] for i in range(N)])
    edges = edge_data()
    assert len(bgtd) == len(fit) == len(edges) == 21

    faces = dual_face_cycles()
    assert len(faces) == 9
    D1_fit = np.zeros((18, 42))
    D1_bgtd = np.zeros_like(D1_fit)
    G1 = np.zeros((42, 42))
    G2 = np.zeros((18, 18))

    for eid, (tail, head, _name, _idx) in enumerate(edges):
        G1[2 * eid:2 * eid + 2, 2 * eid:2 * eid + 2] = rot(phi[head])

    face_records = {}
    for fid, (name, base, cycle) in enumerate(faces):
        assert len(cycle) in (4, 7)
        assert cycle[-1][1] == cycle[0][0], f"non-closed boundary: {name}"
        G2[2 * fid:2 * fid + 2, 2 * fid:2 * fid + 2] = rot(phi[base])

        for tail_b, head_b, edge_idx, sign in cycle:
            canonical_tail, canonical_head, _edge_name, _ = edges[edge_idx]
            expected = ((canonical_tail, canonical_head) if sign == 1
                        else (canonical_head, canonical_tail))
            assert (tail_b, head_b) == expected, (name, edge_idx, sign)

            # The edge cochain is in the canonical head frame. Transport that
            # vector along the remaining oriented face boundary to its base.
            start = head_b if sign == 1 else tail_b
            angle_fit = 0.0
            angle_bgtd = 0.0
            current = start
            steps = 0
            while current != base:
                candidates = [edge for edge in cycle if edge[0] == current]
                assert len(candidates) == 1, (name, current, candidates)
                _tail, head, idx, direction = candidates[0]
                angle_fit += direction * fit[idx]
                angle_bgtd += direction * bgtd[idx]
                current = head
                steps += 1
                assert steps <= len(cycle), f"boundary path failed: {name}"

            rr = slice(2 * fid, 2 * fid + 2)
            cc = slice(2 * edge_idx, 2 * edge_idx + 2)
            orientation = -1 if name in ("A", "B") else 1
            D1_fit[rr, cc] += orientation * sign * rot(angle_fit)
            D1_bgtd[rr, cc] += orientation * sign * rot(angle_bgtd)

        face_records[name] = {
            "base_dual_vertex": base,
            "boundary_length": len(cycle),
        }

    residual = D1_bgtd @ G1 - G2 @ D1_fit
    max_abs = float(np.max(np.abs(residual)))
    fro = float(np.linalg.norm(residual))
    orth1 = float(np.linalg.norm(G1.T @ G1 - np.eye(42)))
    orth2 = float(np.linalg.norm(G2.T @ G2 - np.eye(18)))
    assert max_abs < TOL and fro < TOL
    assert orth1 < TOL and orth2 < TOL

    output = {
        "audit": "B7_DUAL_CELLULAR_RANK2_D1_GAUGE_INTERTWINING",
        "status": "NUMERIC_MATRIX_IDENTITY_VERIFIED",
        "dimensions": {"D1_dual": [18, 42], "G1": [42, 42], "G2": [18, 18]},
        "identity": "D1_BGTD @ G1 = G2 @ D1_C7",
        "max_absolute_residual": max_abs,
        "frobenius_residual": fro,
        "edge_gauge_orthogonality_residual": orth1,
        "face_gauge_orthogonality_residual": orth2,
        "dual_faces": face_records,
        "convention": (
            "edge stalk in canonical head frame; face stalk in selected base "
            "dual-vertex frame; boundary transport from edge value frame to base"
        ),
        "scope": (
            "Verifies the 1-to-2 dual cellular coboundary intertwining for the "
            "two SO(2) connections on the specified dual B7 cellulation. It "
            "does not assert D1 D0=0: the connections are curved. It does not "
            "by itself prove equivalence of the distinct weighted primal BGTD "
            "sheaf or a global Hodge metric identification."
        ),
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
