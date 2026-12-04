"""Vesica-piscis realization of a unit equilateral panel triangle.

A single vesica does not equal an equilateral triangle.  Instead, each
triangle vertex is the positive intersection of a congruent pair of circles
whose centres are separated by 2/3 and whose radii are 2/3.  The resulting
intersection offset is sqrt(3)/3 = 1/sqrt(3), exactly the circumradius of a
unit equilateral triangle.  Three orientations, separated by 120 degrees,
produce the three labelled vertices.
"""
from __future__ import annotations

import numpy as np

VESICA_CIRCLE_RADIUS = 2.0 / 3.0
VESICA_CENTRE_HALF_SEPARATION = 1.0 / 3.0
VESICA_INTERSECTION_OFFSET = np.sqrt(3.0) / 3.0


def tangent_frame(normal: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return a right-handed orthonormal frame (u,v,n) for a nonzero normal."""
    n = np.asarray(normal, dtype=float)
    if n.shape != (3,):
        raise ValueError("normal must have shape (3,)")
    norm = float(np.linalg.norm(n))
    if not np.isfinite(norm) or norm == 0.0:
        raise ValueError("normal must be finite and nonzero")
    n = n / norm
    reference = np.eye(3)[int(np.argmin(np.abs(n)))]
    u = reference - n * float(reference @ n)
    u /= np.linalg.norm(u)
    v = np.cross(n, u)
    return u, v, n


def equilateral_vertices_direct(
    centre: np.ndarray,
    normal: np.ndarray,
    phase: float,
) -> np.ndarray:
    """Direct circumcircle formula for a side-one equilateral triangle."""
    c = np.asarray(centre, dtype=float)
    if c.shape != (3,):
        raise ValueError("centre must have shape (3,)")
    u, v, _n = tangent_frame(normal)
    angles = float(phase) + 2.0 * np.pi * np.arange(3) / 3.0
    return c + (1.0 / np.sqrt(3.0)) * (
        np.cos(angles)[:, None] * u + np.sin(angles)[:, None] * v
    )


def vesica_panel(
    centre: np.ndarray,
    normal: np.ndarray,
    phase: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Return (triangle vertices, 3x2x3 vesica-circle centres).

    For vertex k, let b_k be its radial unit vector and a_k the clockwise
    quarter-turn of b_k in the panel plane.  The two circles have centres
    c +/- a_k/3 and radius 2/3.  Their intersection points are
    c +/- b_k/sqrt(3); the positive one is vertex k.
    """
    c = np.asarray(centre, dtype=float)
    if c.shape != (3,):
        raise ValueError("centre must have shape (3,)")
    u, v, _n = tangent_frame(normal)
    angles = float(phase) + 2.0 * np.pi * np.arange(3) / 3.0
    radial = np.cos(angles)[:, None] * u + np.sin(angles)[:, None] * v
    # a is a unit vector perpendicular to b in the panel plane.
    axis = np.sin(angles)[:, None] * u - np.cos(angles)[:, None] * v
    vertices = c + VESICA_INTERSECTION_OFFSET * radial
    circle_centres = np.stack(
        (c + VESICA_CENTRE_HALF_SEPARATION * axis,
         c - VESICA_CENTRE_HALF_SEPARATION * axis),
        axis=1,
    )
    return vertices, circle_centres


def verify_vesica_panel(
    centre: np.ndarray,
    normal: np.ndarray,
    phase: float,
    atol: float = 1e-12,
) -> dict[str, float | bool]:
    """Independent numerical checks of plane, edge, and circle geometry."""
    c = np.asarray(centre, dtype=float)
    u, v, n = tangent_frame(normal)
    vertices, circle_centres = vesica_panel(c, n, phase)
    direct = equilateral_vertices_direct(c, n, phase)
    edges = np.roll(vertices, -1, axis=0) - vertices
    edge_lengths = np.linalg.norm(edges, axis=1)
    circle_distances = np.linalg.norm(
        vertices[:, None, :] - circle_centres, axis=2
    )
    centre_distances = np.linalg.norm(
        circle_centres[:, 0, :] - circle_centres[:, 1, :], axis=1
    )
    plane_residual = float(np.max(np.abs((vertices - c) @ n)))
    direct_residual = float(np.max(np.abs(vertices - direct)))
    edge_residual = float(np.max(np.abs(edge_lengths - 1.0)))
    circle_residual = float(np.max(np.abs(circle_distances - VESICA_CIRCLE_RADIUS)))
    separation_residual = float(np.max(
        np.abs(centre_distances - 2.0 * VESICA_CENTRE_HALF_SEPARATION)
    ))
    return {
        "passed": bool(
            plane_residual <= atol
            and direct_residual <= atol
            and edge_residual <= atol
            and circle_residual <= atol
            and separation_residual <= atol
        ),
        "plane_residual": plane_residual,
        "direct_parameterization_residual": direct_residual,
        "unit_edge_residual": edge_residual,
        "circle_radius_residual": circle_residual,
        "circle_centre_separation_residual": separation_residual,
    }
