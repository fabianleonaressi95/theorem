#!/usr/bin/env python3
"""Variational and discrete-Madelung audit for the Q6 pilot.

The geometry law is a gradient flow of an explicit energy.  This is a
mathematical model closure, not a claim that nature obeys this law.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np

N = 64
DIM = 6
SCALE = 6.0


def q6_edges() -> list[tuple[int, int]]:
    return [(u, u ^ (1 << k)) for u in range(N) for k in range(DIM)
            if u < (u ^ (1 << k))]


def q6_squares() -> list[tuple[int, int, int, int]]:
    faces = []
    for i in range(DIM):
        for j in range(i + 1, DIM):
            for a in range(N):
                if (a & (1 << i)) == 0 and (a & (1 << j)) == 0:
                    b, c, d = a ^ (1 << i), a ^ (1 << i) ^ (1 << j), a ^ (1 << j)
                    faces.append((a, b, c, d))
    return faces


def incidence(edges: list[tuple[int, int]]) -> np.ndarray:
    d = np.zeros((len(edges), N))
    for k, (u, v) in enumerate(edges):
        d[k, u], d[k, v] = -1.0, 1.0
    return d


def covariant_incidence(
    edges: list[tuple[int, int]], links: np.ndarray
) -> np.ndarray:
    """D_A f on edge u->v is U_uv f_v - f_u, stored at the tail u."""
    d = np.zeros((len(edges), N), dtype=complex)
    for k, (u, v) in enumerate(edges):
        d[k, u], d[k, v] = -1.0, links[k]
    return d


def hamiltonian(
    edges: list[tuple[int, int]], x: np.ndarray, links: np.ndarray
) -> np.ndarray:
    d = covariant_incidence(edges, links)
    return d.conj().T @ (np.exp(x)[:, None] * d) / SCALE


def energy(
    rho: np.ndarray,
    edges: list[tuple[int, int]],
    x: np.ndarray,
    links: np.ndarray,
    kappa: float,
) -> float:
    h = hamiltonian(edges, x, links)
    return float(np.trace(rho @ h).real + 0.5 * kappa * np.dot(x, x))


def energy_gradient(
    rho: np.ndarray,
    edges: list[tuple[int, int]],
    x: np.ndarray,
    links: np.ndarray,
    kappa: float,
) -> np.ndarray:
    """Exact derivative of Tr(rho H(x,U)) + kappa ||x||^2/2."""
    w = np.exp(x)
    q = np.empty(len(edges))
    for k, (u, v) in enumerate(edges):
        U = links[k]
        q[k] = (
            rho[u, u].real + rho[v, v].real
            - 2.0 * np.real(rho[u, v] * np.conj(U))
        )
    return w * q / SCALE + kappa * x


def geometry_gradient_step(
    rho: np.ndarray,
    edges: list[tuple[int, int]],
    x: np.ndarray,
    links: np.ndarray,
    kappa: float,
    mobility: float,
    dt: float,
) -> np.ndarray:
    return x - dt * mobility * energy_gradient(rho, edges, x, links, kappa)


def schrodinger_rhs(psi: np.ndarray, h: np.ndarray) -> np.ndarray:
    return -1j * (h @ psi)


def madelung_rates(
    psi: np.ndarray,
    edges: list[tuple[int, int]],
    x: np.ndarray,
    links: np.ndarray,
    hbar: float = 1.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Exact graph continuity currents and phase rates for nonzero amplitudes."""
    if np.any(np.abs(psi) < 1e-12):
        raise ValueError("Madelung phase is undefined at zero-amplitude vertices")
    w = np.exp(x)
    currents = np.asarray([
        (2.0 * w[k] / (SCALE * hbar))
        * np.imag(np.conj(psi[u]) * links[k] * psi[v])
        for k, (u, v) in enumerate(edges)
    ])
    h = hamiltonian(edges, x, links)
    phase_rates = -np.real(np.conj(psi) * (h @ psi)) / np.abs(psi) ** 2
    return currents, phase_rates


def oriented_link(
    edge_index: dict[tuple[int, int], int], links: np.ndarray, a: int, b: int
) -> complex:
    if a < b:
        return complex(links[edge_index[(a, b)]])
    return complex(np.conj(links[edge_index[(b, a)]]))


def plaquette_holonomies(
    edges: list[tuple[int, int]], links: np.ndarray
) -> np.ndarray:
    index = {e: k for k, e in enumerate(edges)}
    values = []
    for a, b, c, d in q6_squares():
        values.append(
            oriented_link(index, links, a, b)
            * oriented_link(index, links, b, c)
            * oriented_link(index, links, c, d)
            * oriented_link(index, links, d, a)
        )
    return np.asarray(values, dtype=complex)


def covariant_curl_of_gradient(
    edges: list[tuple[int, int]], links: np.ndarray, vertex_field: np.ndarray
) -> np.ndarray:
    """Face covariant curl of D_A f; equals (holonomy-1) f at face base."""
    index = {e: k for k, e in enumerate(edges)}
    d = covariant_incidence(edges, links) @ vertex_field
    result = []
    for a, b, c, d_vertex in q6_squares():
        path = (a, b, c, d_vertex, a)
        accumulated = 0.0 + 0.0j
        transport = 1.0 + 0.0j
        for s, t in zip(path[:-1], path[1:]):
            k = index[(min(s, t), max(s, t))]
            edge_value = d[k] if s < t else -np.conj(links[k]) * d[k]
            accumulated += transport * edge_value
            transport *= oriented_link(index, links, s, t)
        result.append(accumulated)
    return np.asarray(result)


def gauge_transform(
    edges: list[tuple[int, int]], links: np.ndarray, g: np.ndarray
) -> np.ndarray:
    return np.asarray([g[u] * links[k] * np.conj(g[v])
                       for k, (u, v) in enumerate(edges)])


def build_report() -> dict[str, Any]:
    rng = np.random.default_rng(20261217)
    edges = q6_edges()
    d0 = incidence(edges)
    links = np.ones(len(edges), dtype=complex)
    x = rng.normal(0.0, 0.03, len(edges))
    z = rng.normal(size=N) + 1j * rng.normal(size=N)
    psi = z / np.linalg.norm(z)
    rho = np.outer(psi, np.conj(psi))
    kappa, mobility = 0.2, 0.4

    grad = energy_gradient(rho, edges, x, links, kappa)
    eps = 1e-6
    numeric = np.empty_like(grad)
    for k in range(len(x)):
        xp, xm = x.copy(), x.copy()
        xp[k] += eps
        xm[k] -= eps
        numeric[k] = (
            energy(rho, edges, xp, links, kappa)
            - energy(rho, edges, xm, links, kappa)
        ) / (2 * eps)
    gradient_residual = float(np.max(np.abs(grad - numeric)))

    f0 = energy(rho, edges, x, links, kappa)
    x1 = geometry_gradient_step(rho, edges, x, links, kappa, mobility, 1e-4)
    f1 = energy(rho, edges, x1, links, kappa)

    h = hamiltonian(edges, x, links)
    dpsi = schrodinger_rhs(psi, h)
    p_dot_sch = 2.0 * np.real(np.conj(psi) * dpsi)
    currents, phase_rates = madelung_rates(psi, edges, x, links)
    p_dot_mad = d0.T @ currents
    phase_rates_sch = np.imag(np.conj(psi) * dpsi) / np.abs(psi) ** 2
    continuity_residual = float(np.max(np.abs(p_dot_sch - p_dot_mad)))
    phase_residual = float(np.max(np.abs(phase_rates_sch - phase_rates)))

    gauge = np.exp(1j * rng.uniform(-np.pi, np.pi, N))
    links_g = gauge_transform(edges, links, gauge)
    psi_g = gauge * psi
    h_g = hamiltonian(edges, x, links_g)
    gauge_residual = float(np.linalg.norm(h_g @ psi_g - gauge * (h @ psi)))

    # A pure-gauge link field has trivial holonomy and D1_A D0_A = 0.
    flat_links = gauge_transform(edges, np.ones(len(edges), dtype=complex), gauge)
    flat_hol = plaquette_holonomies(edges, flat_links)
    vertex_field = rng.normal(size=N) + 1j * rng.normal(size=N)
    flat_curl = covariant_curl_of_gradient(edges, flat_links, vertex_field)

    # Insert flux on one link; incident square holonomies and D1_A D0_A respond.
    curved_links = flat_links.copy()
    curved_links[0] *= np.exp(0.37j)
    curved_hol = plaquette_holonomies(edges, curved_links)
    curved_curl = covariant_curl_of_gradient(edges, curved_links, vertex_field)

    checks = {
        "q6_counts": len(edges) == 192 and len(q6_squares()) == 240,
        "variational_gradient_matches_finite_difference": gradient_residual < 2e-7,
        "gradient_step_decreases_energy": f1 < f0,
        "madelung_continuity_identity": continuity_residual < 2e-12,
        "madelung_phase_identity": phase_residual < 2e-12,
        "gauge_covariance": gauge_residual < 2e-12,
        "flat_connection_has_zero_face_curvature": np.max(np.abs(flat_hol - 1)) < 2e-12,
        "flat_connection_covariant_d_squared_zero": np.max(np.abs(flat_curl)) < 2e-12,
        "curved_connection_detects_flux": np.max(np.abs(curved_hol - 1)) > 1e-4,
        "curved_connection_has_covariant_d_squared_defect": np.linalg.norm(curved_curl) > 1e-4,
    }
    return {
        "schema_version": 1,
        "audit": "quantum_morphodynamics_q6_variational_stage2",
        "epistemic_status": "NUMERIC",
        "variational_model": {
            "energy": "Tr(rho H(x,U)) + kappa/2 * ||x||^2",
            "hamiltonian": "H(x,U) = D_A(U)^* diag(exp(x)) D_A(U) / 6",
            "geometry_law": "xdot = -mobility * grad_x(E)",
            "continuous_energy_balance_for_unitary_rho": "dE/dt = -mobility * ||grad_x(E)||^2 <= 0",
            "law_status": "derived gradient flow of the explicitly chosen energy; physical validity OPEN",
        },
        "q6": {"vertices": N, "edges": len(edges), "square_faces": len(q6_squares())},
        "diagnostics": {
            "finite_difference_gradient_max_residual": gradient_residual,
            "gradient_step_energy_change": f1 - f0,
            "madelung_continuity_max_residual": continuity_residual,
            "madelung_phase_rate_max_residual": phase_residual,
            "gauge_covariance_residual": gauge_residual,
            "flat_connection_max_holonomy_residual": float(np.max(np.abs(flat_hol - 1))),
            "flat_connection_covariant_curl_residual": float(np.max(np.abs(flat_curl))),
            "curved_connection_max_holonomy_deviation": float(np.max(np.abs(curved_hol - 1))),
            "curved_connection_covariant_curl_norm": float(np.linalg.norm(curved_curl)),
        },
        "checks": {name: bool(value) for name, value in checks.items()},
        "open_items": [
            "derive or empirically justify the chosen energy and mobility from the target physics",
            "construct a discrete Weitzenboeck identity for the chosen 1-form/sheaf connection Laplacians",
            "study zeros, phase singularities, and continuum convergence",
            "compare with binocular data only after specifying an observation map",
        ],
    }


if __name__ == "__main__":
    report = build_report()
    failed = [k for k, v in report["checks"].items() if not v]
    output = Path("audits/quantum_morphodynamics_q6_variational_stage2.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(output), "checks": report["checks"], "failed": failed}, indent=2))
    if failed:
        raise SystemExit(1)
