"""Tests for the variational and discrete-Madelung Q6 stage."""
import numpy as np

from scripts.audits.audit_quantum_morphodynamics_q6_variational import (
    N,
    covariant_curl_of_gradient,
    energy,
    energy_gradient,
    gauge_transform,
    hamiltonian,
    madelung_rates,
    plaquette_holonomies,
    q6_edges,
    q6_squares,
    schrodinger_rhs,
)


def test_q6_faces_and_edges():
    assert len(q6_edges()) == 192
    assert len(q6_squares()) == 240


def test_variational_gradient_matches_central_difference():
    rng = np.random.default_rng(12)
    edges = q6_edges()
    links = np.ones(len(edges), dtype=complex)
    z = rng.normal(size=N) + 1j * rng.normal(size=N)
    psi = z / np.linalg.norm(z)
    rho = np.outer(psi, psi.conj())
    x = rng.normal(0, 0.03, len(edges))
    kappa, eps = 0.17, 1e-6
    grad = energy_gradient(rho, edges, x, links, kappa)
    for k in range(len(x)):
        xp, xm = x.copy(), x.copy()
        xp[k] += eps
        xm[k] -= eps
        fd = (energy(rho, edges, xp, links, kappa)
              - energy(rho, edges, xm, links, kappa)) / (2 * eps)
        assert abs(grad[k] - fd) < 2e-7


def test_discrete_madelung_continuity_and_phase_equations():
    rng = np.random.default_rng(13)
    edges = q6_edges()
    links = np.ones(len(edges), dtype=complex)
    z = rng.normal(size=N) + 1j * rng.normal(size=N)
    psi = z / np.linalg.norm(z)
    x = rng.normal(0, 0.02, len(edges))
    h = hamiltonian(edges, x, links)
    dpsi = schrodinger_rhs(psi, h)
    p_dot = 2 * np.real(np.conj(psi) * dpsi)
    currents, phase = madelung_rates(psi, edges, x, links)
    incidence = np.zeros((len(edges), N))
    for k, (u, v) in enumerate(edges):
        incidence[k, u], incidence[k, v] = -1, 1
    assert np.max(np.abs(p_dot - incidence.T @ currents)) < 2e-12
    phase_from_sch = np.imag(np.conj(psi) * dpsi) / np.abs(psi) ** 2
    assert np.max(np.abs(phase - phase_from_sch)) < 2e-12


def test_gauge_covariance_and_curvature_obstruction():
    rng = np.random.default_rng(14)
    edges = q6_edges()
    links = np.ones(len(edges), dtype=complex)
    x = np.zeros(len(edges))
    z = rng.normal(size=N) + 1j * rng.normal(size=N)
    psi = z / np.linalg.norm(z)
    g = np.exp(1j * rng.uniform(-np.pi, np.pi, N))
    links_g = gauge_transform(edges, links, g)
    assert np.linalg.norm(
        hamiltonian(edges, x, links_g) @ (g * psi)
        - g * (hamiltonian(edges, x, links) @ psi)
    ) < 2e-12

    flat_h = plaquette_holonomies(edges, links_g)
    assert np.max(np.abs(flat_h - 1)) < 2e-12
    field = rng.normal(size=N) + 1j * rng.normal(size=N)
    assert np.max(np.abs(covariant_curl_of_gradient(edges, links_g, field))) < 2e-12

    curved = links_g.copy()
    curved[0] *= np.exp(0.37j)
    curved_h = plaquette_holonomies(edges, curved)
    assert np.max(np.abs(curved_h - 1)) > 1e-4
    assert np.linalg.norm(covariant_curl_of_gradient(edges, curved, field)) > 1e-4
