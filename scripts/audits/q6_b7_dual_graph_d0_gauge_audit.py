#!/usr/bin/env python3
"""Matrix-level D0 intertwining induced by the C7/BGTD vertex gauge.

This audit builds the rank-two graph coboundary on the common dual 1-skeleton
for both edge connections and checks the full matrix identity
D0_BGTD G0 = G1 D0_C7.  Edge stalks are framed at the head vertex.
It deliberately makes no claim about the 2-cell differential D1 or about
the primal weighted BGTD sheaf.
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


def build_edges():
    edges = []
    for i in range(N):
        edges.append((N+i, i, f"e{i}", i))
    for i in range(N):
        edges.append(((i-1) % N, i, f"a{i}", N+i))
    for i in range(N):
        edges.append((N+i, N+(i-1) % N, f"b{i}", 2*N+i))
    return edges


def main():
    data = json.loads(subprocess.check_output([sys.executable, str(AUDIT)], text=True))
    bgtd = data["bgtd_edge_angles_radians"]
    fit = data["fit_edge_angles_radians"]
    phi_data = data["vertex_gauge_phases_radians"]
    phi = [phi_data[f"U{i}"] for i in range(N)] + [phi_data[f"L{i}"] for i in range(N)]
    edges = build_edges()
    assert len(bgtd) == len(fit) == len(edges) == 21

    # C^0 stalks: one R^2 per dual vertex. C^1 stalks: one R^2 per edge,
    # expressed in the head-vertex frame.
    D0_fit = np.zeros((2*len(edges), 2*2*N))
    D0_bgtd = np.zeros_like(D0_fit)
    G0 = np.zeros((2*2*N, 2*2*N))
    G1 = np.zeros((2*len(edges), 2*len(edges)))
    for v in range(2*N):
        G0[2*v:2*v+2, 2*v:2*v+2] = rot(phi[v])
    for eid, (tail, head, name, idx) in enumerate(edges):
        rr = slice(2*eid, 2*eid+2)
        D0_fit[rr, 2*head:2*head+2] += np.eye(2)
        D0_fit[rr, 2*tail:2*tail+2] -= rot(fit[idx])
        D0_bgtd[rr, 2*head:2*head+2] += np.eye(2)
        D0_bgtd[rr, 2*tail:2*tail+2] -= rot(bgtd[idx])
        G1[rr, rr] = rot(phi[head])

    residual = D0_bgtd @ G0 - G1 @ D0_fit
    max_abs = float(np.max(np.abs(residual)))
    fro = float(np.linalg.norm(residual))
    assert max_abs < TOL and fro < TOL

    # Orthogonality certifies preservation of the standard Euclidean metric
    # on every vertex and edge stalk. This says nothing about additional
    # nonuniform cell weights unless those are separately specified.
    orth0 = float(np.linalg.norm(G0.T @ G0 - np.eye(G0.shape[0])))
    orth1 = float(np.linalg.norm(G1.T @ G1 - np.eye(G1.shape[0])))
    assert orth0 < TOL and orth1 < TOL

    out = {
        "audit": "B7_DUAL_GRAPH_RANK2_D0_GAUGE_INTERTWINING",
        "status": "NUMERIC_MATRIX_IDENTITY_VERIFIED",
        "dimensions": {"D0": [42, 28], "G0": [28, 28], "G1": [42, 42]},
        "identity": "D0_BGTD @ G0 = G1 @ D0_C7",
        "max_absolute_residual": max_abs,
        "frobenius_residual": fro,
        "vertex_gauge_orthogonality_residual": orth0,
        "edge_gauge_orthogonality_residual": orth1,
        "edge_stalk_convention": "each dual edge stalk is expressed in its head-vertex frame",
        "scope": (
            "The 0-to-1 graph coboundaries of the two rank-two dual-graph "
            "connections are gauge-intertwined, and standard Euclidean stalk "
            "metrics are preserved. The 1-to-2 dual face differential, its "
            "curvature compatibility, primal BGTD weighted D0/D1, and global "
            "cell metric comparison are not established by this identity."
        )
    }
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
