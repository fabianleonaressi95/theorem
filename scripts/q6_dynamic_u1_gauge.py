#!/usr/bin/env python3
"""Dynamical compact U(1) gauge field on the Q6 cubical 2-skeleton.

The model is a finite-dimensional Hamiltonian lattice system in temporal
(A_0=0) gauge. Gauge transformations are therefore time-independent residual
vertex transformations. No continuum or gravitational limit is asserted.
"""
from __future__ import annotations

from itertools import combinations
import numpy as np

from scripts.audit_q6_urrt_recursion import q6_incidence_matrices


def q6_cube_incidence():
    """Return D2 (160x240), with rows oriented 3-cubes and cols squares."""
    _, d1, _, faces = q6_incidence_matrices()
    face_index = {face: i for i, face in enumerate(faces)}
    cubes = []
    d2 = np.zeros((160, 240), dtype=np.int64)
    row = 0
    for i, j, k in combinations(range(6), 3):
        for base in range(64):
            if any((base >> q) & 1 for q in (i, j, k)):
                continue
            cubes.append((base, i, j, k))
            # Oriented boundary of [i,j,k]:
            # +[j,k] at i=1 - at i=0
            # -[i,k] at j=1 + at j=0
            # +[i,j] at k=1 - at k=0.
            d2[row, face_index[(base | (1 << i), j, k)]] = 1
            d2[row, face_index[(base, j, k)]] = -1
            d2[row, face_index[(base | (1 << j), i, k)]] = -1
            d2[row, face_index[(base, i, k)]] = 1
            d2[row, face_index[(base | (1 << k), i, j)]] = 1
            d2[row, face_index[(base, i, j)]] = -1
            row += 1
    assert row == 160
    return d2, cubes


def plaquette_angles(link_phases):
    """F=D1 a, with unwrapped real plaquette angles."""
    d0, d1, edges, faces = q6_incidence_matrices()
    a = np.asarray(link_phases, dtype=np.float64)
    if a.shape != (len(edges),):
        raise ValueError("link_phases must have shape (192,)")
    return d1 @ a


def wilson_plaquettes(link_phases):
    """Compact U(1) plaquette holonomies exp(i D1 a)."""
    return np.exp(1j * plaquette_angles(link_phases))


def wilson_action(link_phases, beta_g=1.0):
    """S_magnetic = beta_g sum_f (1-cos(F_f))."""
    if beta_g < 0:
        raise ValueError("beta_g must be nonnegative")
    return float(beta_g * np.sum(1.0 - np.cos(plaquette_angles(link_phases))))


def wilson_link_gradient(link_phases, beta_g=1.0):
    """Exact derivative dS_magnetic/da = beta_g D1^T sin(D1 a)."""
    _, d1, _, _ = q6_incidence_matrices()
    return beta_g * (d1.T @ np.sin(plaquette_angles(link_phases)))


def q6_matter_link_current(psi, link_phases, kappa=1.0):
    """d[ kappa/2 ||B_U psi||^2 ]/da_e in canonical edge orientation."""
    _, _, edges, _ = q6_incidence_matrices()
    psi = np.asarray(psi, dtype=np.complex128)
    a = np.asarray(link_phases, dtype=np.float64)
    if psi.shape != (64,) or a.shape != (192,):
        raise ValueError("expected psi shape (64,) and link_phases shape (192,)")
    return np.asarray([
        kappa * np.imag(np.conj(psi[v]) * np.exp(1j * a[e]) * psi[u])
        for e, (u, v) in enumerate(edges)
    ], dtype=np.float64)


def q6_covariant_laplacian(psi, link_phases):
    """Apply B_U^* B_U to a vertex field without forming a dense matrix."""
    _, _, edges, _ = q6_incidence_matrices()
    psi = np.asarray(psi, dtype=np.complex128)
    a = np.asarray(link_phases, dtype=np.float64)
    if psi.shape != (64,) or a.shape != (192,):
        raise ValueError("expected psi shape (64,) and link_phases shape (192,)")
    out = np.zeros(64, dtype=np.complex128)
    for e, (u, v) in enumerate(edges):
        U = np.exp(1j * a[e])
        delta = psi[v] - U * psi[u]
        out[u] += -np.conj(U) * delta
        out[v] += delta
    return out


def two_sector_gauge_energy(state, link_phases, link_velocity,
                            kappa=0.2, mass2=1.0, alpha=0.2,
                            beta=0.02, beta_g=1.0, gauge_mass=1.0, coupling=0.15):
    """Hamiltonian for two identical matter sectors and one shared U(1) field."""
    p_plus, p_minus, v_plus, v_minus = state
    a = np.asarray(link_phases, dtype=np.float64)
    adot = np.asarray(link_velocity, dtype=np.float64)
    if a.shape != (192,) or adot.shape != (192,):
        raise ValueError("link arrays must have shape (192,)")
    energy = 0.5 * np.vdot(v_plus, v_plus).real
    energy += 0.5 * np.vdot(v_minus, v_minus).real
    energy += 0.5 * gauge_mass * np.dot(adot, adot)
    for psi in (p_plus, p_minus):
        lap_psi = q6_covariant_laplacian(psi, a)
        energy += 0.5 * kappa * np.vdot(psi, lap_psi).real
        energy += 0.5 * mass2 * np.vdot(psi, psi).real
        energy -= alpha / 4.0 * np.sum(np.abs(psi) ** 4)
        energy += beta / 6.0 * np.sum(np.abs(psi) ** 6)
    energy += 0.5 * coupling * np.vdot(p_plus - p_minus, p_plus - p_minus).real
    energy += wilson_action(a, beta_g)
    return float(energy)


def two_sector_gauge_accelerations(state, link_phases, coupling=0.15,
                                   kappa=0.2, mass2=1.0, alpha=0.2,
                                   beta=0.02, beta_g=1.0,
                                   gauge_mass=1.0):
    """Hamiltonian accelerations; common links couple both PSU/Anti-Twin sheets."""
    p_plus, p_minus, v_plus, v_minus = state
    a = np.asarray(link_phases, dtype=np.float64)
    if a.shape != (192,) or gauge_mass <= 0:
        raise ValueError("link_phases must be (192,) and gauge_mass positive")
    lap_plus = q6_covariant_laplacian(p_plus, a)
    lap_minus = q6_covariant_laplacian(p_minus, a)

    def matter_force(psi, lap, other):
        return (-kappa * lap - mass2 * psi
                + alpha * np.abs(psi) ** 2 * psi
                - beta * np.abs(psi) ** 4 * psi
                - coupling * (psi - other))

    force_plus = matter_force(p_plus, lap_plus, p_minus)
    force_minus = matter_force(p_minus, lap_minus, p_plus)
    link_gradient = wilson_link_gradient(a, beta_g)
    link_gradient += q6_matter_link_current(p_plus, a, kappa)
    link_gradient += q6_matter_link_current(p_minus, a, kappa)
    return force_plus, force_minus, -link_gradient / gauge_mass
