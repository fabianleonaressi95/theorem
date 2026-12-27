#!/usr/bin/env python3
"""Gauge-intertwining audit for the C7 inverse fit on the dual B7 graph.

The previous audit matches all nine SO(2) face holonomies.  Here we solve
explicitly for vertex phases on the 14-vertex/21-edge dual graph and verify
edge by edge that the fitted connection is carried to the BGTD connection.
This establishes gauge equivalence of these two SO(2) graph connections,
not yet equivalence of the separate weighted primal sheaf differentials.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BGTD = ROOT / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py"
N = 7
TAU = 2.0 * math.pi
TOL = 1e-8


def principal(x):
    return (x + math.pi) % TAU - math.pi


def main():
    data = json.loads(subprocess.check_output([sys.executable, str(BGTD)], text=True))
    alpha = data["angles_radians"]
    assert len(alpha) == 3 * N
    e, a, b = alpha[:N], alpha[N:2*N], alpha[2*N:3*N]

    # Reconstruct the same C7-invariant inverse fit from face holonomies.
    hA = principal(sum(a))
    hB = principal(sum(b))
    hv = principal(a[0] - e[0] + b[0] + e[-1])
    xe = 0.0
    xa = (hA - TAU) / N
    xb = (hB - TAU) / N
    fitted = [xe] * N + [xa] * N + [xb] * N

    # Dual graph orientations: e_i:L_i->U_i, a_i:U_(i-1)->U_i,
    # b_i:L_i->L_(i-1). Edge angle maps tail-frame to head-frame.
    edges = []
    for i in range(N):
        edges.append((N + i, i, f"e{i}", i))
    for i in range(N):
        edges.append(((i - 1) % N, i, f"a{i}", N + i))
    for i in range(N):
        edges.append((N + i, N + (i - 1) % N, f"b{i}", 2*N + i))
    assert len(edges) == 21

    # Solve phi_head - phi_tail = alpha_BGTD - alpha_fit on a spanning tree.
    adjacency = [[] for _ in range(2*N)]
    for tail, head, name, idx in edges:
        delta = principal(alpha[idx] - fitted[idx])
        adjacency[tail].append((head, delta, name))
        adjacency[head].append((tail, -delta, name))

    phi = [None] * (2*N)
    phi[0] = 0.0
    parent_edges = []
    queue = [0]
    for u in queue:
        for v, delta, name in adjacency[u]:
            if phi[v] is None:
                phi[v] = principal(phi[u] + delta)
                parent_edges.append(name)
                queue.append(v)
    assert all(x is not None for x in phi), "dual graph is not connected"
    assert len(queue) == 2*N

    edge_residuals = {}
    for tail, head, name, idx in edges:
        residual = principal((fitted[idx] + phi[head] - phi[tail]) - alpha[idx])
        edge_residuals[name] = residual
    max_edge_residual = max(abs(x) for x in edge_residuals.values())
    assert max_edge_residual < TOL, (
        "face-holonomy match did not yield an edgewise gauge intertwiner"
    )

    # Independent check of all nine face holonomies after the gauge map.
    hA_fit = principal(sum(fitted[N:2*N]))
    hB_fit = principal(sum(fitted[2*N:3*N]))
    hv_fit = principal(xa - xe + xb + xe)
    face_errors = {
        "A": abs(principal(hA_fit - hA)),
        "B": abs(principal(hB_fit - hB)),
        **{f"v{i}": abs(principal(hv_fit - principal(
            a[i] - e[i] + b[i] + e[(i-1) % N]))) for i in range(N)}
    }
    assert max(face_errors.values()) < TOL

    result = {
        "audit": "B7_C7_EDGEWISE_GAUGE_INTERTWINING",
        "status": "NUMERIC_GAUGE_CERTIFICATE_FOR_SO2_DUAL_GRAPH_CONNECTIONS",
        "dual_graph": {"vertices": 14, "edges": 21, "connected": True},
        "fit_parameters_radians": {"x_e": xe, "x_a": xa, "x_b": xb},\n        "bgtd_edge_angles_radians": [float(x) for x in alpha],\n        "fit_edge_angles_radians": [float(x) for x in fitted],
        "vertex_gauge_phases_radians": {
            **{f"U{i}": phi[i] for i in range(N)},
            **{f"L{i}": phi[N+i] for i in range(N)}
        },
        "gauge_convention": "alpha_BGTD(edge)=alpha_fit(edge)+phi(head)-phi(tail) mod 2*pi",
        "edgewise_gauge_residuals_radians": edge_residuals,
        "max_edgewise_gauge_residual_radians": max_edge_residual,
        "all_nine_face_holonomy_errors_radians": face_errors,
        "max_face_holonomy_error_radians": max(face_errors.values()),
        "interpretation": (
            "The explicit C7-invariant fit and BGTD define gauge-equivalent "
            "SO(2) connections on the common dual graph: a vertex phase at each "
            "of the 14 dual vertices intertwines all 21 edge transports. "
            "This does not by itself identify the distinct weighted primal "
            "sheaf D0/D1 matrices, their stalk metrics, or the full BBGN model."
        )
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
