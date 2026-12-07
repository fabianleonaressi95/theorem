"""Two-sheet dynamical triangulated-surface effective model (PSU research ansatz).

This is a finite-dimensional membrane-like effective action on the Q6
triangular refinement. It is a modelling ansatz, not a derived PSU theory.
"""
from __future__ import annotations

import numpy as np


def _validate_geometry(triangles, positions, velocities, fluxes):
    tri = np.asarray(triangles, dtype=np.int64)
    x = np.asarray(positions, dtype=float)
    v = np.asarray(velocities, dtype=float)
    w = np.asarray(fluxes, dtype=np.int8)
    if tri.ndim != 2 or tri.shape[1] != 3:
        raise ValueError("triangles must have shape (n_triangles, 3)")
    if x.ndim != 3 or x.shape[0] != 2 or x.shape[2] != 3:
        raise ValueError("positions must have shape (2, n_vertices, 3)")
    if v.shape != x.shape:
        raise ValueError("velocities must have the same shape as positions")
    if w.shape != (2, len(tri)) or not np.all(np.isin(w, (-1, 1))):
        raise ValueError("fluxes must have shape (2, n_triangles), entries +/-1")
    if np.any(tri < 0) or np.any(tri >= x.shape[1]):
        raise ValueError("triangle vertex index out of range")
    if not (np.all(np.isfinite(x)) and np.all(np.isfinite(v))):
        raise ValueError("positions and velocities must be finite")
    return tri, x, v, w


def evaluate_two_sheet_surface(
    triangles, positions, velocities, triangle_fluxes,
    surface_density=1.0, area_tension=1.0, flux_tension=0.0, intersheet_stiffness=0.0,
):
    """Evaluate areas, action density, and angular momentum for two sheets.

    L = K - V,
    K = (rho/2) sum_{s,v} A^dual_{s,v} |v_{s,v}|^2,
    V = sigma sum_{s,t} A_{s,t}
        + lambda sum_{s,t} A_{s,t}(1-W_{s,t})/2
        + (kappa/2) sum_v A^dual_avg_v |X_{+,v}-X_{-,v}|^2.

    Triangle fluxes are supplied as Z2 holonomies. This function does not
    impose their Bianchi constraints; obtain them from the Q6 link variables.
    """
    tri, x, vel, w = _validate_geometry(
        triangles, positions, velocities, triangle_fluxes
    )
    rho = float(surface_density)
    sigma = float(area_tension)
    lam = float(flux_tension)
    kappa = float(intersheet_stiffness)
    if not np.all(np.isfinite([rho, sigma, lam, kappa])) or min(rho, sigma, lam, kappa) < 0:
        raise ValueError("model coefficients must be finite and nonnegative")

    p0 = x[:, tri[:, 0], :]
    p1 = x[:, tri[:, 1], :]
    p2 = x[:, tri[:, 2], :]
    cross = np.cross(p1 - p0, p2 - p0)
    cross_norm = np.linalg.norm(cross, axis=2)
    areas = 0.5 * cross_norm
    if np.any(areas <= 0):
        raise ValueError("degenerate triangles are not admissible")
    v0 = vel[:, tri[:, 0], :]
    v1 = vel[:, tri[:, 1], :]
    v2 = vel[:, tri[:, 2], :]
    cross_rate = (
        np.cross(v1 - v0, p2 - p0)
        + np.cross(p1 - p0, v2 - v0)
    )
    area_rate = 0.5 * np.sum(
        np.sum((cross / cross_norm[:, :, None]) * cross_rate, axis=2),
        axis=1,
    )

    n_vertices = x.shape[1]
    dual = np.zeros((2, n_vertices), dtype=float)
    for local in range(3):
        np.add.at(dual, (slice(None), tri[:, local]), areas / 3.0)

    kinetic = 0.5 * rho * float(np.sum(dual[:, :, None] * vel**2))
    area_total = float(np.sum(areas))
    defect = (1.0 - w.astype(float)) / 2.0
    flux_energy = sigma * area_total + lam * float(np.sum(areas * defect))

    avg_dual = 0.5 * (dual[0] + dual[1])
    separation2 = np.sum((x[0] - x[1])**2, axis=1)
    intersheet_energy = 0.5 * kappa * float(np.sum(avg_dual * separation2))
    potential = flux_energy + intersheet_energy

    angular_momenta = []
    for sheet in range(2):
        weights = dual[sheet]
        total_weight = float(np.sum(weights))
        center = np.sum(weights[:, None] * x[sheet], axis=0) / total_weight
        momentum = rho * weights[:, None] * vel[sheet]
        angular_momenta.append(
            np.sum(np.cross(x[sheet] - center, momentum), axis=0)
        )

    return {
        "triangle_areas": areas,
        "dual_vertex_areas": dual,
        "total_area_by_sheet": np.sum(areas, axis=1),
        "area_rate_by_sheet": area_rate,
        "kinetic_energy": kinetic,
        "surface_and_flux_energy": flux_energy,
        "area_tension_energy": sigma * area_total,
        "flux_defect_energy": lam * float(np.sum(areas * defect)),
        "intersheet_energy": intersheet_energy,
        "potential_energy": potential,
        "lagrangian": kinetic - potential,
        "angular_momentum_by_sheet": np.asarray(angular_momenta),
        "relative_angular_momentum": angular_momenta[0] - angular_momenta[1],
        "epistemic_scope": {
            "exact": [
                "triangle areas from supplied embeddings",
                "lumped vertex-area kinetic term",
                "the stated finite-dimensional Lagrangian evaluation",
                "angular momentum computed from the supplied embedding and velocity",
            ],
            "model_dependent": [
                "surface density, area tension, flux tension and inter-sheet stiffness",
                "the membrane-like effective action ansatz",
            ],
            "not_established": [
                "spontaneous generation of nonzero rotation",
                "Einstein or Einstein-Cartan field equations",
                "Sakharov induced curvature term",
                "Bekenstein-Hawking entropy law",
                "physical identification/calibration of Q6 embeddings and coefficients",
            ],
        },
    }


def q6_two_sheet_surface_state(refinement, positions, velocities, links_by_sheet,
                               **coefficients):
    """Evaluate the surface ansatz using Bianchi-admissible Q6 link fields."""
    from src.q6_triangular_q6_refinement import triangle_fluxes_from_links

    links = np.asarray(links_by_sheet, dtype=np.int8)
    if links.shape != (2, 192):
        raise ValueError("links_by_sheet must have shape (2, 192)")
    fluxes = np.stack([
        triangle_fluxes_from_links(links[s], refinement) for s in range(2)
    ])
    return evaluate_two_sheet_surface(
        refinement["triangles"], positions, velocities, fluxes, **coefficients
    )
