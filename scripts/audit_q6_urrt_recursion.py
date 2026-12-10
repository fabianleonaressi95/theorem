#!/usr/bin/env python3
"""Exact Q6 incidence check and deterministic cubic-quintic complex-field run.

Requires Python 3.10+ and NumPy.  The graph dynamics is a candidate
discretization; it is not asserted to be a continuum-limit theorem.
"""
from __future__ import annotations

import json
from itertools import combinations

import numpy as np


def q6_incidence_matrices():
    """Return integer D0 (192x64), D1 (240x192), edge/face lists.

    Vertices are integers 0..63.  An edge is oriented 0->1 in one bit.
    A square is oriented by its coordinate pair i<j.
    """
    edge_index = {}
    edges = []
    for v in range(64):
        for i in range(6):
            if ((v >> i) & 1) == 0:
                edge_index[(v, i)] = len(edges)
                edges.append((v, v | (1 << i)))

    d0 = np.zeros((len(edges), 64), dtype=np.int64)
    for k, (u, v) in enumerate(edges):
        d0[k, u] = -1
        d0[k, v] = 1

    faces = []
    d1 = np.zeros((240, len(edges)), dtype=np.int64)
    row = 0
    for i, j in combinations(range(6), 2):
        for base in range(64):
            if ((base >> i) & 1) == 0 and ((base >> j) & 1) == 0:
                # Boundary of the oriented (i,j)-square:
                # +e_j|_{x_i=1} - e_j|_{x_i=0}
                # -e_i|_{x_j=1} + e_i|_{x_j=0}.
                d1[row, edge_index[(base | (1 << i), j)]] = 1
                d1[row, edge_index[(base, j)]] = -1
                d1[row, edge_index[(base | (1 << j), i)]] = -1
                d1[row, edge_index[(base, i)]] = 1
                faces.append((base, i, j))
                row += 1
    assert row == 240
    return d0, d1, edges, faces


def q6_graph_laplacian():
    adjacency = np.zeros((64, 64), dtype=np.float64)
    for v in range(64):
        for i in range(6):
            adjacency[v, v ^ (1 << i)] = 1.0
    return 6.0 * np.eye(64) - adjacency


def force(psi, laplacian, kappa, mass2, alpha, beta):
    return -(
        kappa * (laplacian @ psi)
        + mass2 * psi
        - alpha * np.abs(psi) ** 2 * psi
        + beta * np.abs(psi) ** 4 * psi
    )


def hamiltonian(psi, velocity, laplacian, kappa, mass2, alpha, beta):
    return float(
        0.5 * np.vdot(velocity, velocity).real
        + 0.5 * kappa * np.vdot(psi, laplacian @ psi).real
        + 0.5 * mass2 * np.vdot(psi, psi).real
        - alpha / 4.0 * np.sum(np.abs(psi) ** 4)
        + beta / 6.0 * np.sum(np.abs(psi) ** 6)
    )


def u1_charge(psi, velocity):
    return float(np.imag(np.vdot(psi, velocity)))


def phase_coherence(psi):
    phases = psi / np.maximum(np.abs(psi), 1.0e-15)
    return float(abs(np.mean(phases)))


def run_experiment(steps=1000, dt=0.01, seed=20261210):
    kappa, mass2, alpha, beta = 0.2, 1.0, 0.2, 0.02
    laplacian = q6_graph_laplacian()
    rng = np.random.default_rng(seed)
    psi = 0.08 * (rng.normal(size=64) + 1j * rng.normal(size=64))
    velocity = 0.03 * (rng.normal(size=64) + 1j * rng.normal(size=64))

    e0 = hamiltonian(psi, velocity, laplacian, kappa, mass2, alpha, beta)
    q0 = u1_charge(psi, velocity)
    c0 = phase_coherence(psi)
    acceleration = force(psi, laplacian, kappa, mass2, alpha, beta)

    # Velocity-Verlet recursion on the 128-real-dimensional phase space.
    for _ in range(steps):
        psi_next = psi + dt * velocity + 0.5 * dt * dt * acceleration
        acceleration_next = force(
            psi_next, laplacian, kappa, mass2, alpha, beta
        )
        velocity_next = velocity + 0.5 * dt * (
            acceleration + acceleration_next
        )
        psi, velocity, acceleration = (
            psi_next, velocity_next, acceleration_next
        )

    e1 = hamiltonian(psi, velocity, laplacian, kappa, mass2, alpha, beta)
    q1 = u1_charge(psi, velocity)
    c1 = phase_coherence(psi)
    return {
        "parameters": {
            "kappa": kappa, "mass2": mass2, "alpha": alpha,
            "beta": beta, "dt": dt, "steps": steps, "seed": seed,
        },
        "energy_initial": e0,
        "energy_final": e1,
        "relative_energy_drift": abs(e1 - e0) / max(abs(e0), 1.0e-30),
        "u1_charge_initial": q0,
        "u1_charge_final": q1,
        "absolute_charge_drift": abs(q1 - q0),
        "phase_coherence_initial": c0,
        "phase_coherence_final": c1,
    }


def audit():
    d0, d1, edges, faces = q6_incidence_matrices()
    chain_product = d1 @ d0
    assert np.array_equal(chain_product, np.zeros((240, 64), dtype=np.int64))
    result = run_experiment()
    result["q6"] = {
        "vertices": 64,
        "edges": len(edges),
        "square_faces": len(faces),
        "d1_d0_exact_zero": True,
        "rank_d0_numeric": int(np.linalg.matrix_rank(d0)),
        "rank_d1_numeric": int(np.linalg.matrix_rank(d1)),
    }
    result["status"] = {
        "incidence_identity": "EXACT_CERTIFICATE",
        "matrix_ranks": "NUMERIC_DIAGNOSTIC",
        "verlet_energy_and_charge": "NUMERIC",
        "phase_coherence_conservation": "NOT_CLAIMED",
    }
    return result


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
