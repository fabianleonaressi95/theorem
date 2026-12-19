#!/usr/bin/env python3
"""Finite Q6 quantum-state / edge-geometry feedback pilot.

This is an exploratory NUMERIC model, not a physical derivation.  It uses
NumPy only.  Run from the repository root:
    python3 scripts/audits/audit_quantum_morphodynamics_q6.py
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np

N_VERTICES = 64
N_BITS = 6
N_EDGES = 192
N_SQUARES = 240


def q6_complex() -> tuple[list[tuple[int, int]], np.ndarray, np.ndarray]:
    """Return oriented Q6 edges, incidence D0 (E x V), and D0.T @ D0."""
    edges: list[tuple[int, int]] = []
    for u in range(N_VERTICES):
        for bit in range(N_BITS):
            v = u ^ (1 << bit)
            if u < v:
                edges.append((u, v))
    if len(edges) != N_EDGES:
        raise AssertionError(f"Q6 edge count {len(edges)} != {N_EDGES}")

    d0 = np.zeros((len(edges), N_VERTICES), dtype=float)
    for e, (u, v) in enumerate(edges):
        d0[e, u] = -1.0
        d0[e, v] = 1.0
    laplacian = d0.T @ d0
    return edges, d0, laplacian


def count_q6_squares() -> int:
    """Count 2-faces: choose two free directions and fix the other four bits."""
    count = 0
    for i in range(N_BITS):
        for j in range(i + 1, N_BITS):
            for base in range(N_VERTICES):
                if (base & (1 << i)) == 0 and (base & (1 << j)) == 0:
                    count += 1
    return count


def dephase(rho: np.ndarray, gamma: float, dt: float) -> np.ndarray:
    """Exact vertex-basis pure-dephasing channel for one time interval."""
    p = 1.0 - np.exp(-gamma * dt)
    return (1.0 - p) * rho + p * np.diag(np.diag(rho))


def unitary_from_hermitian(h: np.ndarray, dt: float) -> np.ndarray:
    """Compute exp(-i H dt) by a Hermitian eigendecomposition."""
    values, vectors = np.linalg.eigh(h)
    return (vectors * np.exp(-1j * dt * values)) @ vectors.conj().T


def simulate(
    *,
    eta: float,
    gamma: float = 0.15,
    dt: float = 0.05,
    steps: int = 60,
) -> dict[str, Any]:
    """Evolve a density matrix while log edge weights respond to edge coherence.

    The closure xdot_e = eta (|rho_uv|^2 - mean_f |rho_uf vf|^2) is a
    deliberately explicit toy constitutive law.  It is not derived from
    an action, a field equation, or measured data.
    """
    if eta < 0 or gamma < 0 or dt <= 0 or steps <= 0:
        raise ValueError("eta,gamma must be nonnegative; dt,steps positive")

    edges, d0, _ = q6_complex()
    x = np.zeros(len(edges), dtype=float)  # log edge weights; w_e = exp(x_e)
    psi = np.zeros(N_VERTICES, dtype=complex)
    psi[0] = 1.0
    rho = np.outer(psi, psi.conj())

    for _ in range(steps):
        weights = np.exp(x)  # strictly positive by construction
        weighted_laplacian = d0.T @ (weights[:, None] * d0)
        hamiltonian = weighted_laplacian / 6.0
        unitary = unitary_from_hermitian(hamiltonian, dt)
        rho = unitary @ rho @ unitary.conj().T
        rho = dephase(rho, gamma, dt)

        edge_coherence = np.asarray(
            [abs(rho[u, v]) ** 2 for u, v in edges], dtype=float
        )
        x += eta * dt * (edge_coherence - edge_coherence.mean())
        # Remove only the numerically accumulated common log-scale mode.
        x -= x.mean()

    rho_h = 0.5 * (rho + rho.conj().T)
    eigenvalues = np.linalg.eigvalsh(rho_h)
    populations = np.clip(np.real(np.diag(rho_h)), 0.0, 1.0)
    positive_populations = populations[populations > 0.0]
    entropy = float(-np.sum(positive_populations * np.log(positive_populations)))
    weights = np.exp(x)
    return {
        "eta": float(eta),
        "gamma": float(gamma),
        "dt": float(dt),
        "steps": int(steps),
        "trace": float(np.trace(rho).real),
        "trace_error": float(abs(np.trace(rho) - 1.0)),
        "hermiticity_residual": float(np.linalg.norm(rho - rho.conj().T)),
        "minimum_density_eigenvalue": float(eigenvalues.min()),
        "purity": float(np.trace(rho @ rho).real),
        "population_entropy_nats": entropy,
        "minimum_edge_weight": float(weights.min()),
        "maximum_edge_weight": float(weights.max()),
        "edge_weight_relative_spread": float(weights.max() - weights.min()),
        "log_weight_mean_residual": float(abs(x.mean())),
    }


def build_report() -> dict[str, Any]:
    edges, d0, laplacian = q6_complex()
    eigenvalues = np.linalg.eigvalsh(laplacian)
    expected_spectrum = np.repeat(2.0 * np.arange(7), [1, 6, 15, 20, 15, 6, 1])
    static = simulate(eta=0.0)
    coupled = simulate(eta=0.5)
    spectrum_residual = float(
        np.max(np.abs(np.sort(eigenvalues) - np.sort(expected_spectrum)))
    )
    return {
        "schema_version": 1,
        "audit": "quantum_morphodynamics_q6",
        "epistemic_status": "NUMERIC",
        "model_class": "finite-dimensional exploratory state/edge-feedback toy model",
        "scientific_limit": (
            "The edge-feedback closure is stipulated, not derived or empirically "
            "validated. This is not yet a physical theory of quantum morphodynamics."
        ),
        "q6": {
            "vertices": N_VERTICES,
            "edges": len(edges),
            "squares": count_q6_squares(),
            "incidence_shape": list(d0.shape),
            "laplacian_spectrum_max_abs_residual": spectrum_residual,
            "laplacian_numerical_rank": int(np.linalg.matrix_rank(laplacian)),
        },
        "static_control": static,
        "state_geometry_feedback": coupled,
        "checks": {
            "q6_vertex_count": N_VERTICES == 64,
            "q6_edge_count": len(edges) == 192,
            "q6_square_count": count_q6_squares() == 240,
            "q6_laplacian_rank_63": int(np.linalg.matrix_rank(laplacian)) == 63,
            "q6_laplacian_spectrum": spectrum_residual < 1e-10,
            "static_density_trace": static["trace_error"] < 1e-10,
            "static_density_positive": static["minimum_density_eigenvalue"] > -1e-10,
            "coupled_density_trace": coupled["trace_error"] < 1e-10,
            "coupled_density_positive": coupled["minimum_density_eigenvalue"] > -1e-10,
            "coupled_weights_positive": coupled["minimum_edge_weight"] > 0.0,
            "feedback_changes_geometry": coupled["edge_weight_relative_spread"] > 1e-14,
        },
        "not_claimed": [
            "a derived constitutive law for edge geometry",
            "a continuum limit",
            "a discrete Weitzenboeck identity",
            "a physical identification with PSU or binocular observations",
            "a complete literature census for the phrase quantum morphodynamics",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        default="audits/quantum_morphodynamics_q6.json",
        help="JSON report destination (default: audits/quantum_morphodynamics_q6.json)",
    )
    args = parser.parse_args()
    report = build_report()
    failed = [name for name, passed in report["checks"].items() if not passed]
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(output), "checks": report["checks"], "failed": failed}, indent=2))
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
