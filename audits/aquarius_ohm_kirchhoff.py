"""Finite Q6 resistor-network audit: Ohm, KCL, KVL and Joule power.

Uses one oriented square face from the canonical six-cube. Incidence identities
are exact integers; the positive-resistance nodal solve is floating-point.
"""
from __future__ import annotations

import numpy as np
from audits.aquarius_q6_em_bridge import V, E, F, D0, D1

def audit_resistor_square():
    # Select the first square and its four oriented boundary edges.
    face = F[0]
    cycle = list(face)
    edge_lookup = {(u, v): k for k, (u, v, _d) in enumerate(E)}
    edge_ids = []
    signs = []
    for u, v in zip(cycle, cycle[1:] + cycle[:1]):
        key = (u, v) if u < v else (v, u)
        edge_ids.append(edge_lookup[key])
        signs.append(1 if u < v else -1)

    vertices = sorted(set(face))
    local_v = {v: i for i, v in enumerate(vertices)}
    A = np.zeros((len(edge_ids), len(vertices)), dtype=np.int64)
    for row, (u, v, sign) in enumerate(zip(cycle, cycle[1:] + cycle[:1], signs)):
        # Recover the globally oriented edge boundary, then restrict to this face.
        gu, gv, _ = E[edge_ids[row]]
        A[row, local_v[gu]] = -1
        A[row, local_v[gv]] = 1

    # A has edge x vertex convention and A_face^T i is nodal signed balance.
    r = np.array([1.0, 2.0, 3.0, 4.0])
    G = np.diag(1.0 / r)
    L = A.T @ G @ A

    # Balanced nodal injections; pin the last potential to zero.
    b = np.array([1.0, 0.0, 0.0, -1.0])
    L_reduced = L[:-1, :-1]
    phi = np.zeros(4)
    phi[:-1] = np.linalg.solve(L_reduced, b[:-1])

    v = A @ phi
    i = G @ v
    kcl_residual = A.T @ i - b
    kvl_residual = np.array([np.dot(np.array(signs, dtype=float), v)])
    # Since edge orientation signs are represented in A, the loop sum is
    # the face boundary applied to global edge voltage; compute directly.
    D1_face = D1[0, edge_ids].astype(float) * np.array(signs)
    kvl_residual = np.array([D1_face @ v])
    ohm_residual = v - r * i
    p_joule = float(i @ (r * i))
    p_sources = float(phi @ b)

    # The full complex chain identity is exact over integers.
    chain_zero = bool(np.array_equal(D1 @ D0, np.zeros((240, 64), dtype=np.int64)))
    return {
        "chain_identity_exact": chain_zero,
        "kcl_max_residual": float(np.max(np.abs(kcl_residual))),
        "kvl_face_residual": float(np.max(np.abs(kvl_residual))),
        "ohm_max_residual": float(np.max(np.abs(ohm_residual))),
        "joule_power": p_joule,
        "source_power": p_sources,
        "power_balance_abs_error": abs(p_joule - p_sources),
        "positive_resistance": bool(np.all(r > 0)),
    }

if __name__ == "__main__":
    for key, value in audit_resistor_square().items():
        print(f"{key}: {value}")
