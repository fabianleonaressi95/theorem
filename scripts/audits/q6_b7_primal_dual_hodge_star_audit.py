#!/usr/bin/env python3
"""Test the primal/dual B7 Hodge-star transpose identities.

The primal BGTD operators are assembled by the existing sheaf constructor.
The dual operators use the same SO(2) edge transports on the common dual CW
complex. We search for positive scalar block-diagonal Hodge stars S0,S1,S2
(one positive scalar per cell, tensored with I_2) satisfying

    D0_dual S2 = S1 (D1_primal)^T
    D1_dual S1 = S0 (D0_primal)^T.

These are the cellular primal/dual transpose identities with all stalk
identifications explicit. The induced dual orientation is minus the cyclic
orientation on the two apex dual faces A and B, and agrees with the listed
cyclic orientation on each equatorial dual face. Failure is reported as an obstruction, not hidden
by an unconstrained dense change of basis.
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


def rot(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s], [s, c]], dtype=float)


def dual_edges():
    out = []
    for i in range(N):
        out.append((N + i, i, i))                 # e_i: L_i -> U_i
    for i in range(N):
        out.append(((i - 1) % N, i, N + i))       # a_i: U_(i-1) -> U_i
    for i in range(N):
        out.append((N + i, N + (i - 1) % N, 2*N + i))  # b_i
    return out


def dual_faces():
    # Return (name, base dual vertex, oriented edge list (tail,head,eid,sign)).
    result = []
    result.append(("A", 0, [((i-1) % N, i, N+i, +1)
                            for i in list(range(1, N)) + [0]]))
    result.append(("B", N, [(N+i, N+(i-1) % N, 2*N+i, +1)
                            for i in [0] + list(range(N-1, 0, -1))]))
    # Match the primal constructor's canonical first incident face:
    # v_0 -> U_0, and v_i -> U_(i-1) for i=1,...,6.
    for i in range(N):
        prev = (i-1) % N
        base = 0 if i == 0 else prev
        cyc = [
            (prev, i, N+i, +1),
            (i, N+i, i, -1),
            (N+i, N+prev, 2*N+i, +1),
            (N+prev, prev, prev, +1),
        ]
        result.append((f"v{i}", base, cyc))
    return result


def build_dual(alpha):
    edges = dual_edges()
    D0 = np.zeros((42, 28))
    for eid, (tail, head, angle_idx) in enumerate(edges):
        rr = slice(2*eid, 2*eid+2)
        D0[rr, 2*tail:2*tail+2] -= rot(alpha[angle_idx])
        D0[rr, 2*head:2*head+2] += np.eye(2)

    D1 = np.zeros((18, 42))
    faces = dual_faces()
    for fid, (name, base, cycle) in enumerate(faces):
        assert cycle[-1][1] == cycle[0][0], name
        for tail_b, head_b, eid, sign in cycle:
            canonical_tail, canonical_head, _ = edges[eid]
            if sign == 1:
                assert (tail_b, head_b) == (canonical_tail, canonical_head)
                start = head_b
            else:
                assert (tail_b, head_b) == (canonical_head, canonical_tail)
                start = tail_b
            # Transport the edge value from its canonical head frame to the
            # selected face base along the rest of the oriented boundary.
            current = start
            angle = 0.0
            steps = 0
            while current != base:
                candidates = [x for x in cycle if x[0] == current]
                assert len(candidates) == 1, (name, current, candidates)
                _tail, nxt, idx, direction = candidates[0]
                angle += direction * alpha[idx]
                current = nxt
                steps += 1
                assert steps <= len(cycle), name
            orientation = -1 if name in ("A", "B") else 1
            D1[2*fid:2*fid+2, 2*eid:2*eid+2] += orientation * sign * rot(angle)
    return D0, D1, edges, faces


def add_equation_rows(rows, nvars, coeffs):
    # coeffs is a list of (variable index, 2x2 coefficient block).
    for i in range(2):
        for j in range(2):
            row = np.zeros(nvars)
            for k, block in coeffs:
                row[k] += block[i, j]
            rows.append(row)


def solve_stars(D0p, D1p, D0d, D1d, edges, faces, geom):
    # Unknowns: s0 on 9 primal vertices, s1 on 21 edges, s2 on 14 primal faces.
    n0, n1, n2 = 9, 21, 14
    nvars = n0+n1+n2
    rows = []

    # D0_dual S2 = S1 D1_primal^T, incidence-by-incidence.
    # dual vertex order is U0..U6,L0..L6, same as primal face order.
    for eid, (tail, head, angle_idx) in enumerate(edges):
        incident_faces = [head, tail]
        for f in incident_faces:
            B = D0d[2*eid:2*eid+2, 2*f:2*f+2]
            C = D1p.T[2*eid:2*eid+2, 2*f:2*f+2]
            add_equation_rows(rows, nvars, [(n0+n1+f, B), (n0+eid, -C)])

    # D1_dual S1 = S0 D0_primal^T. Face duals are primal vertices.
    v_names = geom["v_names"]
    v_idx = geom["v_idx"]
    for fid, (name, base, cycle) in enumerate(faces):
        vname = "A" if name == "A" else "B" if name == "B" else name
        vertex = v_idx[vname]
        for _tail, _head, eid, _sign in cycle:
            B = D1d[2*fid:2*fid+2, 2*eid:2*eid+2]
            C = D0p.T[2*vertex:2*vertex+2, 2*eid:2*eid+2]
            add_equation_rows(rows, nvars, [(n0+eid, B), (vertex, -C)])

    M = np.vstack(rows)
    # Homogeneous system: the smallest right singular vector is the candidate
    # Hodge-star scale, unique up to one common positive scalar if viable.
    _u, singular, vh = np.linalg.svd(M, full_matrices=False)
    star = vh[-1]
    if np.sum(star) < 0:
        star = -star
    residual = float(np.linalg.norm(M @ star))
    rel_residual = residual / max(float(np.linalg.norm(M))*float(np.linalg.norm(star)), 1.0)
    # Normalize by the median edge scale.
    if np.median(star[n0:n0+n1]) < 0:
        star = -star
    edge_med = float(np.median(star[n0:n0+n1]))
    if abs(edge_med) > 1e-14:
        star = star / edge_med
    s0 = star[:n0]
    s1 = star[n0:n0+n1]
    s2 = star[n0+n1:]
    return {
        "matrix_shape": list(M.shape),
        "singular_values_smallest_8": [float(x) for x in singular[-8:]],
        "numerical_nullity_tol_1e-9": int(np.sum(singular < 1e-9)),
        "relative_residual": rel_residual,
        "residual": residual,
        "positive_s0_all": bool(np.all(s0 > 0)),
        "positive_s1_all": bool(np.all(s1 > 0)),
        "positive_s2_all": bool(np.all(s2 > 0)),
        "s0_vertex_weights": {name: float(s0[idx]) for name, idx in v_idx.items()},
        "s1_edge_weights": {name: float(s1[i]) for i, (name, _, _) in enumerate(geom["edges"])},
        "s2_face_weights": {name: float(s2[i]) for i, (name, _, _) in enumerate(geom["faces"])},
        "star_vector": [float(x) for x in star],
        "status": "POSITIVE_SCALAR_HODGE_STAR_FOUND" if (
            rel_residual < TOL and np.all(s0 > 0) and np.all(s1 > 0) and np.all(s2 > 0)
        ) else "NO_POSITIVE_SCALAR_HODGE_STAR_CERTIFIED",
    }


def main():
    raw = subprocess.check_output([sys.executable, str(BGTD)], text=True)
    data = json.loads(raw)
    alpha = data["angles_radians"]
    geom = build_b7_geometry()
    D0p, D1p = build_twisted_operators(geom, np.asarray(alpha, dtype=float))
    D0d, D1d, edges, faces = build_dual(alpha)
    assert D0p.shape == (42, 18) and D1p.shape == (28, 42)
    assert D0d.shape == (42, 28) and D1d.shape == (18, 42)
    result = solve_stars(D0p, D1p, D0d, D1d, edges, faces, geom)
    result.update({
        "audit": "B7_PRIMAL_DUAL_HODGE_STAR_TRANSPOSE_AUDIT",
        "operator_dimensions": {
            "primal_D0": [42, 18], "primal_D1": [28, 42],
            "dual_D0": [42, 28], "dual_D1": [18, 42],
        },
        "tested_identities": [
            "D0_dual @ S2 = S1 @ transpose(D1_primal)",
            "D1_dual @ S1 = S0 @ transpose(D0_primal)",
        ],
        "star_model": "one positive scalar times I_2 on each matched cell stalk",
        "frame_convention": "dual face bases chosen to match primal vertex reference faces",
        "scope": (
            "This is a constrained diagonal Hodge-star search. A positive "
            "solution certifies the two primal-dual transpose identities in "
            "the stated stalk frames. Failure rules out only this scalar-block "
            "ansatz; it does not rule out block-orthogonal, non-diagonal, or "
            "metric-dependent identifications."
        ),
    })
    print(json.dumps(result, indent=2, sort_keys=True))
    assert result["status"] == "POSITIVE_SCALAR_HODGE_STAR_FOUND", (
        "No positive scalar Hodge star found; inspect residual and singular values."
    )


if __name__ == "__main__":
    main()
