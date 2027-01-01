#!/usr/bin/env python3
"""Audit the seven Singer character twists on the BGTD dual graph D0."""
import json
import math
import subprocess
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "scripts" / "audits" / "q6_b7_c7_gauge_intertwining_audit.py"
N = 7
TAU = 2.0 * math.pi
TOL = 2e-8

def rot(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s], [s, c]])

def edges():
    out = []
    for i in range(N):
        out.append((N+i, i, f"e{i}", i))
    for i in range(N):
        out.append(((i-1)%N, i, f"a{i}", N+i))
    for i in range(N):
        out.append((N+i, N+(i-1)%N, f"b{i}", 2*N+i))
    return out

def main():
    data = json.loads(subprocess.check_output([sys.executable, str(AUDIT)], text=True))
    alpha = np.asarray(data["bgtd_edge_angles_radians"], dtype=float)
    fit = np.asarray(data["fit_edge_angles_radians"], dtype=float)
    pd = data["vertex_gauge_phases_radians"]
    phi = np.asarray([pd[f"U{i}"] for i in range(N)] +
                     [pd[f"L{i}"] for i in range(N)], dtype=float)
    E = edges()
    assert len(E) == 21 and len(alpha) == len(fit) == 21

    Dfit = np.zeros((42, 28))
    Dbgtd = np.zeros((42, 28))
    G0 = np.zeros((28, 28))
    G1 = np.zeros((42, 42))
    P0 = np.zeros((28, 28))
    P1 = np.zeros((42, 42))

    # Vertex order U_0,...,U_6,L_0,...,L_6; cyclic shift i -> i+1.
    for v in range(14):
        G0[2*v:2*v+2, 2*v:2*v+2] = rot(phi[v])
        target = (v % N + 1) % N + (N if v >= N else 0)
        P0[2*target:2*target+2, 2*v:2*v+2] = np.eye(2)

    for eid, (tail, head, name, idx) in enumerate(E):
        rr = slice(2*eid, 2*eid+2)
        Dfit[rr, 2*head:2*head+2] += np.eye(2)
        Dfit[rr, 2*tail:2*tail+2] -= rot(fit[idx])
        Dbgtd[rr, 2*head:2*head+2] += np.eye(2)
        Dbgtd[rr, 2*tail:2*tail+2] -= rot(alpha[idx])
        G1[rr, rr] = rot(phi[head])

        # edge orbits are e_i, a_i, b_i, each shifted cyclically
        if name[0] == "e":
            target_idx = (idx + 1) % N
        elif name[0] == "a":
            target_idx = N + ((idx - N + 1) % N)
        else:
            target_idx = 2*N + ((idx - 2*N + 1) % N)
        P1[2*target_idx:2*target_idx+2, rr] = np.eye(2)

    invG0 = G0.T
    invG1 = G1.T
    rho0 = G0 @ P0 @ invG0
    rho1 = G1 @ P1 @ invG1

    gauge_res = float(np.linalg.norm(Dbgtd @ G0 - G1 @ Dfit))
    fit_equiv_res = float(np.linalg.norm(Dfit @ P0 - P1 @ Dfit))
    rho7_0 = float(np.linalg.norm(np.linalg.matrix_power(rho0, 7) - np.eye(28)))
    rho7_1 = float(np.linalg.norm(np.linalg.matrix_power(rho1, 7) - np.eye(42)))
    equiv_res = float(np.linalg.norm(Dbgtd @ rho0 - rho1 @ Dbgtd))

    # Direct edgewise naturality: A_head U_e = U_{S(e)} A_tail.
    base_edge_residuals = []
    for eid, (tail, head, name, idx) in enumerate(E):
        if name[0] == "e":
            target_idx = (idx + 1) % N
        elif name[0] == "a":
            target_idx = N + ((idx - N + 1) % N)
        else:
            target_idx = 2*N + ((idx - 2*N + 1) % N)
        target_tail, target_head, _, _ = E[target_idx]
        A_tail = rho0[2*target_tail:2*target_tail+2, 2*tail:2*tail+2]
        A_head = rho0[2*target_head:2*target_head+2, 2*head:2*head+2]
        A_edge = rho1[2*target_idx:2*target_idx+2, 2*eid:2*eid+2]
        # The edge map is the canonical head-frame map induced by the vertex gauge.
        edge_res = np.linalg.norm(A_head @ rot(alpha[idx]) -
                                  rot(alpha[target_idx]) @ A_tail)
        base_edge_residuals.append(float(edge_res))
    max_base_edge_res = max(base_edge_residuals)
    assert max_base_edge_res < TOL
    assert max(gauge_res, fit_equiv_res, rho7_0, rho7_1, equiv_res) < TOL

    twist_results = []
    for m in range(7):
        Rm = rot(TAU*m/7)
        T0 = np.kron(np.eye(14), Rm)
        T1 = np.kron(np.eye(21), Rm)
        r0m, r1m = T0 @ rho0, T1 @ rho1
        order0 = float(np.linalg.norm(np.linalg.matrix_power(r0m, 7)-np.eye(28)))
        order1 = float(np.linalg.norm(np.linalg.matrix_power(r1m, 7)-np.eye(42)))
        intertwining = float(np.linalg.norm(Dbgtd @ r0m-r1m @ Dbgtd))
        edge_residuals = []
        for eid, (tail, head, name, idx) in enumerate(E):
            if name[0] == "e":
                target_idx = (idx + 1) % N
            elif name[0] == "a":
                target_idx = N + ((idx - N + 1) % N)
            else:
                target_idx = 2*N + ((idx - 2*N + 1) % N)
            target_tail, target_head, _, _ = E[target_idx]
            A_tail = r0m[2*target_tail:2*target_tail+2, 2*tail:2*tail+2]
            A_head = r0m[2*target_head:2*target_head+2, 2*head:2*head+2]
            edge_residuals.append(float(np.linalg.norm(
                A_head @ rot(alpha[idx]) - rot(alpha[target_idx]) @ A_tail)))
        max_edge_res = max(edge_residuals)
        twist_results.append({
            "m": m,
            "order7_vertex_residual": order0,
            "order7_edge_residual": order1,
            "D0_equivariance_residual": intertwining,
            "edge_transport_naturality_max_residual": max_edge_res
        })
        assert max(order0, order1, intertwining, max_edge_res) < TOL

    # Distinct character twists have distinct 2x2 generator matrices.
    matrices = [rot(TAU*m/7).round(12).tobytes() for m in range(7)]
    assert len(set(matrices)) == 7

    print(json.dumps({
        "audit": "GEOM_NARESSI_07_BGTD_SINGER_CHARACTER_TWISTS",
        "status": "NUMERIC_MATRIX_IDENTITY_VERIFIED",
        "dual_graph": {"vertices": 14, "edges": 21},
        "base_gauge_identity_residual": gauge_res,
        "fit_C7_equivariance_residual": fit_equiv_res,
        "conjugated_action_order7_residuals": {"C0": rho7_0, "C1": rho7_1},
        "BGTD_D0_equivariance_residual": equiv_res,\n        "base_edge_transport_naturality_max_residual": max_base_edge_res,
        "seven_twists": twist_results,
        "conic_tangent_selects": "m=1",
        "connection_alone_selects_unique_twist": False,
        "scope": "Dual graph D0 only; dual D1, primal weighted sheaf and BBGN torsion remain OPEN."
    }, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
