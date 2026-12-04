"""Explicit 3-D closed conductor routes for Q6/Aquarius electromagnetic models.

Unlike the graph-only winding model, every supplied polyline includes its
physical outgoing and return segments. Geometry is in metres; each route is
one closed series turn. No implicit Q6 projection or return path is invented.
"""
from __future__ import annotations

import numpy as np

from audits.aquarius_q6_geometric_inductance import (
    q6_geometric_inductance_matrix,
    q6_wire_resistance_from_geometry,
)


def _normalize_routes(routes):
    routes = list(routes)
    if not routes:
        raise ValueError("at least one physical route is required")
    normalized = []
    for index, route in enumerate(routes):
        points = np.asarray(route, dtype=float)
        if points.ndim != 2 or points.shape[1] != 3 or points.shape[0] < 3:
            raise ValueError(f"route {index} must be an (n>=3, 3) array of 3-D points")
        if not np.all(np.isfinite(points)):
            raise ValueError(f"route {index} contains non-finite coordinates")
        if np.any(np.linalg.norm(np.diff(points, axis=0), axis=1) <= 0):
            raise ValueError(f"route {index} contains consecutive duplicate points")
        if len(np.unique(points, axis=0)) != len(points):
            raise ValueError(f"route {index} repeats a vertex; provide each bend once")
        if np.linalg.norm(points[-1] - points[0]) <= 0:
            raise ValueError(f"route {index} must omit a repeated closing point")
        normalized.append(points)
    return normalized


def _segment_distance(p0, p1, q0, q1):
    """Minimum distance between two finite 3-D segments."""
    u, v, w = p1 - p0, q1 - q0, p0 - q0
    a, b, c = float(u @ u), float(u @ v), float(v @ v)
    d, e = float(u @ w), float(v @ w)
    denom = a * c - b * b
    small = 1e-30
    if a <= small or c <= small:
        raise ValueError("zero-length segment in route geometry")
    s_num, s_den = (0.0, denom)
    t_num, t_den = (0.0, denom)
    if denom < small:
        s_num, s_den = 0.0, 1.0
        t_num, t_den = e, c
    else:
        s_num, t_num = b * e - c * d, a * e - b * d
        if s_num < 0.0:
            s_num, t_num, t_den = 0.0, e, c
        elif s_num > s_den:
            s_num, t_num, t_den = s_den, e + b, c
    if t_num < 0.0:
        t_num = 0.0
        if -d < 0.0:
            s_num, s_den = 0.0, 1.0
        elif -d > a:
            s_num, s_den = 1.0, 1.0
        else:
            s_num, s_den = -d, a
    elif t_num > t_den:
        t_num = t_den
        if (-d + b) < 0.0:
            s_num, s_den = 0.0, 1.0
        elif (-d + b) > a:
            s_num, s_den = 1.0, 1.0
        else:
            s_num, s_den = (-d + b), a
    sc = 0.0 if abs(s_num) < small else s_num / s_den
    tc = 0.0 if abs(t_num) < small else t_num / t_den
    return float(np.linalg.norm(w + sc * u - tc * v))


def _route_segments(routes):
    segments, owners, local_indices, counts = [], [], [], []
    for coil, points in enumerate(routes):
        closed = np.vstack((points, points[0]))
        local = np.stack((closed[:-1], closed[1:]), axis=1)
        segments.extend(local)
        owners.extend([coil] * len(local))
        local_indices.extend(range(len(local)))
        counts.append(len(local))
    return np.asarray(segments), np.asarray(owners), np.asarray(local_indices), np.asarray(counts)


def _check_clearance(segments, owners, local_indices, counts, radius, *, tolerance=1e-10):
    required = 2.0 * radius
    total = len(segments)
    for i in range(total):
        for j in range(i + 1, total):
            if owners[i] == owners[j]:
                n = int(counts[owners[i]])
                delta = abs(int(local_indices[i]) - int(local_indices[j]))
                if delta == 1 or delta == n - 1:
                    continue  # intended connected bends
            distance = _segment_distance(*segments[i], *segments[j])
            if distance < required * (1.0 - tolerance):
                raise ValueError(
                    f"conductor clearance violation between segments {i} and {j}: "
                    f"{distance:.6g} m < {required:.6g} m"
                )


def physical_route_flux_linkages(routes, magnetic_field_phasor):
    """Uniform-field flux through each closed polygon, in webers per turn."""
    routes = _normalize_routes(routes)
    field = np.asarray(magnetic_field_phasor, dtype=complex)
    if field.shape != (3,) or not np.all(np.isfinite(field)):
        raise ValueError("magnetic_field_phasor must be a finite complex 3-vector")
    area_vectors = np.asarray([
        0.5 * np.sum(np.cross(points, np.roll(points, -1, axis=0)), axis=0)
        for points in routes
    ])
    return area_vectors @ field


def solve_q6_physical_route_network(
    routes,
    magnetic_field_phasor,
    omega,
    *,
    wire_radius,
    resistivity,
    quadrature_order=12,
    clearance_tolerance=1e-10,
):
    """Solve coil currents from explicit closed 3-D routes including returns.

    Each route is one physical series turn, specified by its ordered bend
    points; the final segment from the last point to the first is implicit.
    """
    normalized = _normalize_routes(routes)
    radius, rho, omega = float(wire_radius), float(resistivity), float(omega)
    if not np.isfinite(radius) or radius <= 0:
        raise ValueError("wire_radius must be finite and positive")
    if not np.isfinite(rho) or rho <= 0:
        raise ValueError("resistivity must be finite and positive")
    if not np.isfinite(omega) or omega < 0:
        raise ValueError("omega must be finite and non-negative")
    segments, owners, local_indices, counts = _route_segments(normalized)
    _check_clearance(
        segments, owners, local_indices, counts, radius, tolerance=clearance_tolerance
    )

    segment_r = q6_wire_resistance_from_geometry(
        segments, resistivity=rho, wire_radius=radius
    )
    segment_l = q6_geometric_inductance_matrix(
        segments, wire_radius=radius, quadrature_order=quadrature_order
    )
    ncoil = len(normalized)
    incidence = np.zeros((ncoil, len(segments)))
    incidence[owners, np.arange(len(segments))] = 1.0
    coil_r = np.diag(incidence @ segment_r)
    coil_l = incidence @ segment_l @ incidence.T
    flux = physical_route_flux_linkages(normalized, magnetic_field_phasor)
    emf = -1j * omega * flux
    impedance = np.diag(coil_r) + 1j * omega * coil_l
    currents = np.linalg.solve(impedance, emf)
    source_power = 0.5 * float(np.real(np.vdot(currents, emf)))
    joule_power = 0.5 * float(np.sum(coil_r * np.abs(currents) ** 2))
    return {
        "routes_m": tuple(normalized),
        "segment_geometry_m": segments,
        "segment_owner": owners,
        "coil_flux_linkages_wb_per_turn": flux,
        "coil_emf_phasors_v": emf,
        "coil_resistance_ohm": coil_r,
        "coil_inductance_h": coil_l,
        "coil_impedance_ohm": impedance,
        "coil_currents_a": currents,
        "inductance_min_eigenvalue_h": float(np.linalg.eigvalsh(coil_l).min()),
        "source_average_power_w": source_power,
        "joule_average_power_w": joule_power,
        "power_balance_abs_error_w": abs(source_power - joule_power),
        "wire_radius_m": radius,
        "resistivity_ohm_m": rho,
        "route_count": ncoil,
        "segments_per_route": counts,
        "clearance_minimum_m": 2.0 * radius,
        "inductance_model": "softened-filament Neumann double integral on supplied 3-D segments",
        "resistance_model": "uniform-wire DC rho*length/(pi*a^2), including explicit return segments",
        "flux_model": "oriented vector area of closed polygon in a uniform magnetic field",
        "scope": (
            "user-supplied closed 3-D conductor routes including returns; one series turn "
            "per route; no automatic winding synthesis, terminals, joints, skin/proximity "
            "effects, or nonuniform-field flux integration"
        ),
    }
