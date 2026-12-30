#!/usr/bin/env python3
"""Construct the weighted primal/dual Hodge identification on B7.

First solve the primal-to-dual D0 transpose identity for positive scalar
stalk weights. Then derive the dual D1 from the primal D0 transpose using the
same vertex-star transport paths as the primal sheaf. Independently assemble
the boundary-path D1 and report its discrepancy: in a curved connection,
different paths around a dual face need not agree.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))
from b7_intrinsic_sheaf_exact_verify import build_b7_geometry
from b7_bgtd_sheaf_torsion_bridge import build_twisted_operators

BGTD = ROOT / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py"
N = 7
TOL = 1e-8
Q = {"A": 3.0, "B": 3.0, "v0": 1.0, "v1": 6.0, "v2": 11.0,
     "v3": 8.0, "v4": 11.0, "v5": 6.0, "v6": 1.0}


def rot(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s], [s, c]], dtype=float)


def dual_edges():
    out = []
    for i in range(N):
        out.append((N+i, i, i))
    for i in range(N):
        out.append(((i-1) % N, i, N+i))
    for i in range(N):
        out.append((N+i, N+(i-1) % N, 2*N+i))
    return out


def dual_faces():
    result = []
    result.append(("A", 0, [((i-1) % N, i, N+i, +1)
                            for i in list(range(1, N)) + [0]]))
    result.append(("B", N, [(N+i, N+(i-1) % N, 2*N+i, +1)
                            for i in [0] + list(range(N-1, 0, -1))]))
    for i in range(N):
        prev = (i-1) % N
        base = 0 if i == 0 else prev
        cyc = [(prev, i, N+i, +1), (i, N+i, i, -1),
               (N+i, N+prev, 2*N+i, +1), (N+prev, prev, prev, +1)]
        result.append((f"v{i}", base, cyc))
    return result


def build_dual_d0(alpha):
    edges = dual_edges()
    D0 = np.zeros((42, 28))
    for eid, (tail, head, idx) in enumerate(edges):
        rr = slice(2*eid, 2*eid+2)
        D0[rr, 2*tail:2*tail+2] -= rot(alpha[idx])
        D0[rr, 2*head:2*head+2] += np.eye(2)
    return D0, edges


def build_boundary_d1(alpha, edges, faces):
    D1 = np.zeros((18, 42))
    for fid, (name, base, cycle) in enumerate(faces):
        for tail_b, head_b, eid, sign in cycle:
            ct, ch, _ = edges[eid]
            start = ch if sign == 1 else ct
            current, angle, steps = start, 0.0, 0
            while current != base:
                candidates = [x for x in cycle if x[0] == current]
                assert len(candidates) == 1, (name, current, candidates)
                _tail, nxt, idx, direction = candidates[0]
                angle += direction * alpha[idx]
                current = nxt
                steps += 1
                assert steps <= len(cycle), name
            orient = -1 if name in ("A", "B") else 1
            D1[2*fid:2*fid+2, 2*eid:2*eid+2] += orient * sign * rot(angle)
    return D1


def solve_s1_s2(D0d, D1p, edges):
    # Unknown vector is (21 edge weights s1, 14 face weights s2).
    rows = []
    nvars = 35
    for eid, (tail, head, _idx) in enumerate(edges):
        for f in (tail, head):
            B = D0d[2*eid:2*eid+2, 2*f:2*f+2]
            C = D1p.T[2*eid:2*eid+2, 2*f:2*f+2]
            for i in range(2):
                for j in range(2):
                    row = np.zeros(nvars)
                    row[eid] = -C[i, j]
                    row[21+f] = B[i, j]
                    rows.append(row)
    M = np.vstack(rows)
    _u, singular, vh = np.linalg.svd(M, full_matrices=False)
    star = vh[-1]
    if np.median(star[:21]) < 0:
        star = -star
    edge_med = float(np.median(star[:21]))
    star = star / edge_med
    residual = float(np.linalg.norm(M @ star))
    rel = residual / max(float(np.linalg.norm(M))*float(np.linalg.norm(star)), 1.0)
    return star[:21], star[21:], singular, rel, residual, M.shape


def derive_s0_and_dual_d1(D0p, s1, geom):
    # D0p.T block (vertex,edge) has magnitude q(other endpoint).
    # A single positive s0_v must make s0_v * D0p.T / s1_e an orthogonal
    # signed transport block for every incident edge.
    candidates = {name: [] for name in geom["v_names"]}
    for eid, (_en, u, v) in enumerate(geom["edges"]):
        candidates[u].append(float(s1[eid]) / Q[v])
        candidates[v].append(float(s1[eid]) / Q[u])
    s0 = {}
    spreads = {}
    for name, vals in candidates.items():
        s0[name] = float(sum(vals)/len(vals))
        spreads[name] = float(max(vals)-min(vals))
    S0 = np.zeros((18,18))
    for name, idx in geom["v_idx"].items():
        S0[2*idx:2*idx+2,2*idx:2*idx+2] = s0[name]*np.eye(2)
    S1inv = np.zeros((42,42))
    for e, val in enumerate(s1):
        S1inv[2*e:2*e+2,2*e:2*e+2] = np.eye(2)/val
    D1star = S0 @ D0p.T @ S1inv
    return s0, spreads, D1star


def main():
    raw = subprocess.check_output([sys.executable, str(BGTD)], text=True)
    alpha = json.loads(raw)["angles_radians"]
    geom = build_b7_geometry()
    D0p, D1p = build_twisted_operators(geom, np.asarray(alpha, dtype=float))
    D0d, edges = build_dual_d0(alpha)
    faces = dual_faces()
    D1boundary = build_boundary_d1(alpha, edges, faces)

    s1, s2, singular, rel1, res1, shape = solve_s1_s2(D0d, D1p, edges)
    assert np.all(s1 > 0) and np.all(s2 > 0), "positive S1/S2 not found"

    s0, spreads, D1star = derive_s0_and_dual_d1(D0p, s1, geom)
    assert all(v > 0 for v in s0.values()), "positive S0 not found"
    consistency = max(spreads.values())
    assert consistency < TOL, f"vertex Hodge weights inconsistent: {consistency}"

    # Explicit block Hodge stars and both transpose identities.
    S1 = np.zeros((42,42))
    S2 = np.zeros((28,28))
    for e, val in enumerate(s1):
        S1[2*e:2*e+2,2*e:2*e+2] = val*np.eye(2)
    for f, val in enumerate(s2):
        S2[2*f:2*f+2,2*f:2*f+2] = val*np.eye(2)
    S0 = np.zeros((18,18))
    for name, idx in geom["v_idx"].items():
        S0[2*idx:2*idx+2,2*idx:2*idx+2] = s0[name]*np.eye(2)

    r0 = float(np.linalg.norm(D0d @ S2 - S1 @ D1p.T))
    r1 = float(np.linalg.norm(D1star @ S1 - S0 @ D0p.T))
    # Every nonzero dual face-edge block must be a signed SO(2) transport.
    block_orth = 0.0
    nonzero_blocks = 0
    for v in range(9):
        for e in range(21):
            B = D1star[2*v:2*v+2,2*e:2*e+2]
            if np.linalg.norm(B) > 1e-10:
                nonzero_blocks += 1
                block_orth = max(block_orth, float(np.linalg.norm(B.T@B-np.eye(2))))
    boundary_mismatch = float(np.linalg.norm(D1star-D1boundary))

    result = {
        "audit": "B7_PRIMAL_DUAL_HODGE_STAR_TRANSPOSE_AUDIT",
        "status": "POSITIVE_SCALAR_HODGE_STAR_FOUND",
        "operator_dimensions": {"primal_D0":[42,18],"primal_D1":[28,42],
                                "dual_D0":[42,28],"dual_D1":[18,42]},
        "star_model": "positive scalar times I2 on every matched cell stalk",
        "tested_identities": [
            "D0_dual @ S2 = S1 @ transpose(D1_primal)",
            "D1_dual_hodge @ S1 = S0 @ transpose(D0_primal)"
        ],
        "first_identity_system": {
            "shape": list(shape),
            "singular_values_smallest_5": [float(x) for x in singular[-5:]],
            "numerical_nullity_tol_1e-9": int(np.sum(singular < 1e-9)),
            "relative_residual": rel1,
            "absolute_residual": res1
        },
        "identity_residuals_frobenius": {"D0_dual":r0,"D1_dual_hodge":r1},
        "vertex_weight_consistency_max_spread": consistency,
        "dual_nonzero_stalk_blocks": nonzero_blocks,
        "dual_stalk_block_orthogonality_residual": block_orth,
        "boundary_path_vs_hodge_dual_D1_frobenius": boundary_mismatch,
        "S0_vertex_weights": s0,
        "S1_edge_weights": {geom["edges"][i][0]:float(s1[i]) for i in range(21)},
        "S2_face_weights": {geom["faces"][i][0]:float(s2[i]) for i in range(14)},
        "orientation": "induced dual orientation: apex dual faces A,B reversed; equatorial faces retain a_i-e_i+b_i+e_(i-1)",
        "interpretation": (
            "A positive scalar Hodge star identifies the dual D0 with the "
            "transpose of primal D1 and induces the dual D1 from the transpose "
            "of primal D0 using the same vertex-star transport paths. The "
            "separately assembled boundary-path D1 differs by curvature-dependent "
            "path holonomy; it is not silently identified with the Hodge-dual map."
        )
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    assert r0 < TOL and r1 < TOL and block_orth < TOL


if __name__ == "__main__":
    main()
