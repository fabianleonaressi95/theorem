"""Exact finite audit for the weighted Q6 filtration/Anti-Twin decomposition."""
from __future__ import annotations

from itertools import product
import numpy as np


def q6_states():
    return np.asarray(list(product((0, 1), repeat=6)), dtype=np.int8)


def conditional_projections(mu):
    states = q6_states()
    mu = np.asarray(mu, dtype=float)
    if mu.shape != (64,) or np.any(mu <= 0) or not np.isclose(mu.sum(), 1.0):
        raise ValueError("mu must be a strictly positive probability vector of length 64")
    projections = []
    for n in range(7):
        E = np.zeros((64, 64), dtype=float)
        keys = [tuple(row[:n]) for row in states]
        for key in set(keys):
            idx = [i for i, k in enumerate(keys) if k == key]
            weights = mu[idx] / mu[idx].sum()
            E[np.ix_(idx, idx)] = np.broadcast_to(weights, (len(idx), len(idx)))
        projections.append(E)
    return states, mu, projections


def anti_twin_matrix(states=None):
    states = q6_states() if states is None else np.asarray(states)
    lookup = {tuple(row): i for i, row in enumerate(states)}
    T = np.zeros((64, 64), dtype=float)
    for i, row in enumerate(states):
        tau = tuple(row[:3]) + tuple(1 - row[3:])
        T[i, lookup[tau]] = 1.0
    return T


def run_audit():
    states = q6_states()
    mu = np.full(64, 1 / 64)
    _, mu, E = conditional_projections(mu)
    T = anti_twin_matrix(states)
    D = [E[0]] + [E[n] - E[n - 1] for n in range(1, 7)]
    U = [2 * p - np.eye(64) for p in E]
    Pplus, Pminus = (np.eye(64) + T) / 2, (np.eye(64) - T) / 2
    sectors = {(n, s): D[n] @ (Pplus if s == "+" else Pminus)
               for n in range(7) for s in ("+", "-")}

    checks = {
        "conditional_idempotence": all(np.allclose(p @ p, p) for p in E),
        "conditional_weighted_self_adjointness": all(
            np.allclose(np.diag(mu) @ p, p.T @ np.diag(mu)) for p in E),
        "tower_law": all(np.allclose(E[m] @ E[n], E[min(m, n)])
                         for m in range(7) for n in range(7)),
        "D_orthogonal_resolution": np.allclose(sum(D), np.eye(64)) and all(
            np.allclose(D[i] @ D[j], np.zeros((64, 64)))
            for i in range(7) for j in range(7) if i != j),
        "filtration_reflections_unitary": all(
            np.allclose(u.T @ np.diag(mu) @ u, np.diag(mu)) and
            np.allclose(u @ u, np.eye(64)) for u in U),
        "anti_twin_involution": np.allclose(T @ T, np.eye(64)),
        "anti_twin_unitary": np.allclose(T.T @ np.diag(mu) @ T, np.diag(mu)),
        "anti_twin_commutes_filtration": all(np.allclose(T @ p, p @ T) for p in E),
        "parity_projectors": all(np.allclose(p @ p, p) for p in (Pplus, Pminus))
                             and np.allclose(Pplus @ Pminus, 0)
                             and np.allclose(Pplus + Pminus, np.eye(64)),
        "joint_sector_resolution": np.allclose(sum(sectors.values()), np.eye(64)),
        "joint_sector_orthogonality": all(
            np.allclose(a @ b, 0) for i, a in sectors.items()
            for j, b in sectors.items() if i != j),
    }

    # Canonical martingale X_n = E_n f, with exact finite orthogonal increments.
    f = np.sin(np.arange(64) * 0.37) + np.arange(64) / 97.0
    X = [p @ f for p in E]
    increments = [X[n] - X[n - 1] for n in range(1, 7)]
    checks["canonical_martingale_tower"] = all(
        np.allclose(E[n] @ X[n + 1], X[n]) for n in range(6))
    checks["martingale_increment_orthogonality"] = all(
        abs(np.dot(mu * increments[i], increments[j])) < 1e-11
        for i in range(6) for j in range(i + 1, 6))
    checks["variance_energy_identity"] = np.isclose(
        np.dot(mu * (f - X[0]), f - X[0]),
        sum(np.dot(mu * z, z) for z in increments))

    # Exact finite unitary dynamics V=T_AT; sector cross-correlations vanish.
    V = T
    A = f - np.dot(mu, f)
    cross_max = 0.0
    for (n, s), a in sectors.items():
        for (m, r), b in sectors.items():
            if (n, s) != (m, r):
                cross_max = max(cross_max, abs(np.dot(mu * (a @ A), V @ (b @ A))))
    checks["anti_twin_dynamics_off_diagonal_correlations_zero"] = cross_max < 1e-11

    # A non-invariant positive measure is a deliberate counterexample to AT unitarity.
    mu_bad = np.arange(1, 65, dtype=float)
    mu_bad /= mu_bad.sum()
    checks["noninvariant_measure_detected"] = not np.allclose(
        T.T @ np.diag(mu_bad) @ T, np.diag(mu_bad))

    failed = [name for name, ok in checks.items() if not bool(ok)]
    if failed:
        raise AssertionError(f"Q6 unitary filtration/orbit audit failed: {failed}")
    return {
        "audit": "Q6_UNITARY_FILTRATION_ORBIT_V1",
        "carrier": {"vertices": 64, "cubical_edges": 192, "square_faces": 240},
        "measure": "uniform_probability",
        "checks": {k: bool(v) for k, v in checks.items()},
        "joint_sectors": 14,
        "dynamics": "Anti-Twin involution (finite unitary test only)",
        "off_diagonal_correlation_max": float(cross_max),
        "epistemic_status": "EXACT_FINITE_IDENTITIES_AND_NUMERICAL_MATRIX_CERTIFICATES",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
