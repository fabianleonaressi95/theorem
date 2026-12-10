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


def q6_oriented_edges():
    """Canonical oriented edges (u,v), u->v in the flipped coordinate."""
    edges = []
    for u in range(64):
        for i in range(6):
            if ((u >> i) & 1) == 0:
                edges.append((u, u | (1 << i)))
    return edges


def gauge_covariant_incidence(link_phases):
    """Return B_U with (B_U psi)_e = psi_v - U_e psi_u.

    Link variables U_e=exp(i a_e) live on the oriented Q6 edges.
    """
    edges = q6_oriented_edges()
    if len(link_phases) != len(edges):
        raise ValueError("link_phases must contain one phase per Q6 edge")
    b = np.zeros((len(edges), 64), dtype=np.complex128)
    for k, (u, v) in enumerate(edges):
        b[k, u] = -np.exp(1j * link_phases[k])
        b[k, v] = 1.0
    return b


def gauge_transform_link_phases(link_phases, vertex_phases):
    """Apply U'_uv = exp(i chi_v) U_uv exp(-i chi_u)."""
    edges = q6_oriented_edges()
    if len(link_phases) != len(edges) or len(vertex_phases) != 64:
        raise ValueError("expected 192 link phases and 64 vertex phases")
    transformed = np.empty(192, dtype=np.float64)
    for k, (u, v) in enumerate(edges):
        transformed[k] = (
            link_phases[k] + vertex_phases[v] - vertex_phases[u]
        )
    return transformed


def gauge_covariant_laplacian(link_phases):
    """Hermitian positive-semidefinite L_U = B_U^* B_U."""
    b = gauge_covariant_incidence(link_phases)
    return b.conj().T @ b


def gauge_invariant_edge_current(psi, link_phases, kappa=1.0):
    """Oriented U(1) current J_(u->v)=kappa Im(conj(psi_v) U_uv psi_u)."""
    edges = q6_oriented_edges()
    if len(psi) != 64 or len(link_phases) != len(edges):
        raise ValueError("expected a 64-vertex field and 192 link phases")
    return np.asarray([
        kappa * np.imag(
            np.conj(psi[v]) * np.exp(1j * link_phases[k]) * psi[u]
        )
        for k, (u, v) in enumerate(edges)
    ], dtype=np.float64)


def q6_current_divergence(edge_current):
    """Return the vertex divergence for the canonical edge orientation."""
    edges = q6_oriented_edges()
    if len(edge_current) != len(edges):
        raise ValueError("edge_current must contain 192 entries")
    divergence = np.zeros(64, dtype=np.float64)
    for k, (u, v) in enumerate(edges):
        divergence[u] -= edge_current[k]
        divergence[v] += edge_current[k]
    return divergence


def two_sector_force(psi_plus, psi_minus, laplacian, kappa=0.2,
                     mass2=1.0, alpha=0.2, beta=0.02, coupling=0.15):
    """Exchange-symmetric force for two identical sectors."""
    common_plus = (
        kappa * (laplacian @ psi_plus) + mass2 * psi_plus
        - alpha * np.abs(psi_plus) ** 2 * psi_plus
        + beta * np.abs(psi_plus) ** 4 * psi_plus
    )
    common_minus = (
        kappa * (laplacian @ psi_minus) + mass2 * psi_minus
        - alpha * np.abs(psi_minus) ** 2 * psi_minus
        + beta * np.abs(psi_minus) ** 4 * psi_minus
    )
    return (
        -common_plus - coupling * (psi_plus - psi_minus),
        -common_minus - coupling * (psi_minus - psi_plus),
    )


def two_sector_verlet_step(state, laplacian, dt=0.01, coupling=0.15):
    """One deterministic velocity-Verlet step on (psi+,psi-,v+,v-)."""
    psi_plus, psi_minus, vel_plus, vel_minus = state
    acc_plus, acc_minus = two_sector_force(
        psi_plus, psi_minus, laplacian, coupling=coupling
    )
    next_plus = psi_plus + dt * vel_plus + 0.5 * dt**2 * acc_plus
    next_minus = psi_minus + dt * vel_minus + 0.5 * dt**2 * acc_minus
    next_acc_plus, next_acc_minus = two_sector_force(
        next_plus, next_minus, laplacian, coupling=coupling
    )
    next_vel_plus = vel_plus + 0.5 * dt * (acc_plus + next_acc_plus)
    next_vel_minus = vel_minus + 0.5 * dt * (acc_minus + next_acc_minus)
    return next_plus, next_minus, next_vel_plus, next_vel_minus


def total_two_sector_u1_charge(state):
    psi_plus, psi_minus, vel_plus, vel_minus = state
    return float(
        np.imag(np.vdot(psi_plus, vel_plus)
                + np.vdot(psi_minus, vel_minus))
    )


def run_two_sector_exchange_experiment(steps=1000, dt=0.01,
                                       seed=20261210, coupling=0.15):
    """Numerical diagnostic for total charge and exchange symmetry."""
    laplacian = q6_graph_laplacian()
    rng = np.random.default_rng(seed)
    state = (
        0.08 * (rng.normal(size=64) + 1j * rng.normal(size=64)),
        0.08 * (rng.normal(size=64) + 1j * rng.normal(size=64)),
        0.03 * (rng.normal(size=64) + 1j * rng.normal(size=64)),
        0.03 * (rng.normal(size=64) + 1j * rng.normal(size=64)),
    )
    q0 = total_two_sector_u1_charge(state)
    for _ in range(steps):
        state = two_sector_verlet_step(
            state, laplacian, dt=dt, coupling=coupling
        )
    q1 = total_two_sector_u1_charge(state)
    return {
        "total_charge_initial": q0,
        "total_charge_final": q1,
        "absolute_total_charge_drift": abs(q1 - q0),
        "steps": steps,
        "dt": dt,
        "coupling": coupling,
        "seed": seed,
    }
