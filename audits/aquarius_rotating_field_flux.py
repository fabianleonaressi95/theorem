"""Geometric flux map from a balanced three-phase rotating field to polygonal loops.

The input polygons are explicit physical surface boundaries in metres. They are
not inferred from Q6 faces: an embedding and a winding assignment are required
before this module can be used as a Q6-to-hardware map.
"""
from __future__ import annotations

import numpy as np


def polygon_area_vector(vertices, *, planarity_rtol=1e-10):
    """Return the oriented area vector (m^2) of a planar 3D polygon.

    Vertices are ordered around the boundary; the polygon is closed implicitly.
    The vector is translation invariant and reverses sign if the vertex order
    is reversed. Self-intersection is not automatically detected.
    """
    p = np.asarray(vertices, dtype=float)
    if p.ndim != 2 or p.shape[1] != 3 or p.shape[0] < 3:
        raise ValueError("vertices must have shape (n>=3, 3)")
    if not np.all(np.isfinite(p)):
        raise ValueError("vertices must be finite")
    centered = p - p.mean(axis=0)
    _, singular, vh = np.linalg.svd(centered, full_matrices=False)
    scale = max(float(singular[0]), np.finfo(float).tiny)
    if singular.size < 2 or singular[1] <= 1e-14 * scale:
        raise ValueError("polygon is degenerate")
    if singular.size >= 3 and singular[2] > planarity_rtol * scale:
        raise ValueError("polygon must be planar within planarity_rtol")
    # Newell's vector formula; one half of the cyclic cross-product sum.
    area_vec = 0.5 * np.sum(np.cross(p, np.roll(p, -1, axis=0)), axis=0)
    if np.linalg.norm(area_vec) <= 1e-14 * scale**2:
        raise ValueError("polygon has zero oriented area")
    return area_vec


def rotating_three_phase_field_phasor(phase_peak_tesla, phase=0.0):
    """Peak phasor Bhat for B(t)=Re[Bhat exp(i omega t)].

    For balanced phase axes 0, 2pi/3, 4pi/3 and phase currents
    Bp*cos(omega*t - alpha_k), the resultant field is
    (3/2)Bp*(cos(omega*t), sin(omega*t), 0).
    """
    bp = float(phase_peak_tesla)
    phase = float(phase)
    if not np.isfinite(bp) or bp < 0 or not np.isfinite(phase):
        raise ValueError("phase_peak_tesla must be non-negative and phase finite")
    return 1.5 * bp * np.exp(1j * phase) * np.array([1.0, -1.0j, 0.0])


def polygon_flux_phasor(vertices, phase_peak_tesla, *, turns=1, phase=0.0):
    """Return (flux-linkage phasor, area vector) for a planar polygon.

    Flux linkage is N * A_vector dot Bhat, in Wb-turn. B is assumed uniform
    over the polygon; finite-coil field gradients are outside this model.
    """
    if isinstance(turns, bool) or int(turns) != turns or int(turns) < 1:
        raise ValueError("turns must be a positive integer")
    area_vec = polygon_area_vector(vertices)
    b_hat = rotating_three_phase_field_phasor(phase_peak_tesla, phase)
    return complex(int(turns) * np.dot(area_vec, b_hat)), area_vec


def induced_emf_phasor(flux_linkage_phasor, omega):
    """Faraday emf phasor e_hat = -i omega lambda_hat."""
    omega = float(omega)
    if not np.isfinite(omega) or omega < 0:
        raise ValueError("omega must be finite and non-negative")
    value = complex(flux_linkage_phasor)
    if not np.isfinite(value.real) or not np.isfinite(value.imag):
        raise ValueError("flux-linkage phasor must be finite")
    return complex(-1j * omega * value)


def evaluate_loop_fluxes(polygons, phase_peak_tesla, *, turns=None, phase=0.0):
    """Evaluate flux-linkage phasors for a sequence of explicit loop polygons."""
    polygons = list(polygons)
    if not polygons:
        raise ValueError("at least one polygon is required")
    if turns is None:
        turns = [1] * len(polygons)
    if len(turns) != len(polygons):
        raise ValueError("turns must have one entry per polygon")
    values, area_vectors = [], []
    for polygon, nturns in zip(polygons, turns):
        value, area_vec = polygon_flux_phasor(
            polygon, phase_peak_tesla, turns=nturns, phase=phase)
        values.append(value)
        area_vectors.append(area_vec)
    return np.asarray(values, dtype=complex), np.asarray(area_vectors, dtype=float)
