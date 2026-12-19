"""Common polyhedral refinement of the soccer-ball surface and Q6's Freudenthal mesh.

The existing similarity maps the truncated icosahedron into the diagonal
3-cube {(x,y,z,x,y,z)}. The Freudenthal triangulation of the 6-cube restricts
to the six-tetrahedron Freudenthal triangulation of this diagonal 3-cube.
Intersecting each source face triangle with those six tetrahedra gives a
finite polyhedral overlay. Barycentric subdivision of the overlay is a
compatible simplicial refinement in which the source surface is a subcomplex.

This module computes the 2D clipping cells and coverage diagnostics. The
global barycentric subdivision is specified mathematically in the dossier;
the reported floating-point intersections are NUMERIC implementation data.
"""
from __future__ import annotations

from itertools import permutations
import numpy as np

from src.truncated_icosahedron_curvature import (
    _planar_faces,
    truncated_icosahedron_vertices,
)


def _clip_polygon(poly, coeff, tol=1e-12):
    """Clip a convex polygon in (u,v) by c0+c1*u+c2*v >= 0."""
    if not poly:
        return []
    c0, c1, c2 = map(float, coeff)

    def value(p):
        return c0 + c1 * p[0] + c2 * p[1]

    out = []
    previous = poly[-1]
    fp = value(previous)
    previous_inside = fp >= -tol
    for current in poly:
        fc = value(current)
        current_inside = fc >= -tol
        if current_inside != previous_inside:
            denom = fp - fc
            if abs(denom) > 1e-30:
                t = fp / denom
                out.append((
                    previous[0] + t * (current[0] - previous[0]),
                    previous[1] + t * (current[1] - previous[1]),
                ))
        if current_inside:
            out.append((float(current[0]), float(current[1])))
        previous, fp, previous_inside = current, fc, current_inside

    # Remove consecutive numerical duplicates.
    cleaned = []
    for point in out:
        if not cleaned or np.linalg.norm(np.asarray(point) - np.asarray(cleaned[-1])) > 1e-10:
            cleaned.append(point)
    if len(cleaned) > 1 and np.linalg.norm(
        np.asarray(cleaned[0]) - np.asarray(cleaned[-1])
    ) <= 1e-10:
        cleaned.pop()
    return cleaned


def _polygon_area(poly):
    if len(poly) < 3:
        return 0.0
    p = np.asarray(poly, dtype=float)
    return float(0.5 * abs(
        np.dot(p[:, 0], np.roll(p[:, 1], -1))
        - np.dot(p[:, 1], np.roll(p[:, 0], -1))
    ))


def soccerball_q6_common_refinement_report():
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)
    radius = float(np.max(np.abs(vertices)))
    scale = 1.0 / (2.0 * radius * np.sqrt(2.0))
    diagonal_vertices = 0.5 + scale * vertices

    source_triangles = []
    for face_index, face in enumerate(faces):
        for j in range(1, len(face) - 1):
            source_triangles.append((
                int(face_index),
                (int(face[0]), int(face[j]), int(face[j + 1])),
            ))

    tetrahedra = list(permutations(range(3)))
    cells = []
    triangle_coverage = []
    positive_intersections = 0

    for triangle_index, (face_index, ids) in enumerate(source_triangles):
        A, B, C = diagonal_vertices[list(ids)]
        total_area = 0.0
        local_cells = []
        for perm in tetrahedra:
            # Freudenthal tetrahedron: x[perm[0]] >= x[perm[1]] >= x[perm[2]].
            poly = [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0)]
            for left, right in ((perm[0], perm[1]), (perm[1], perm[2])):
                coeff = (
                    A[left] - A[right],
                    (B[left] - A[left]) - (B[right] - A[right]),
                    (C[left] - A[left]) - (C[right] - A[right]),
                )
                poly = _clip_polygon(poly, coeff)
                if not poly:
                    break
            area = _polygon_area(poly)
            if area > 1e-12:
                positive_intersections += 1
                total_area += area
                record = {
                    "source_triangle_index": int(triangle_index),
                    "source_face_index": int(face_index),
                    "source_vertex_ids": list(ids),
                    "freudenthal_axis_order": list(perm),
                    "barycentric_polygon_uv": [
                        [float(u), float(v)] for u, v in poly
                    ],
                    "parameter_area": float(area),
                }
                cells.append(record)
                local_cells.append(record)
        error = abs(total_area - 0.5)
        triangle_coverage.append({
            "source_triangle_index": int(triangle_index),
            "positive_intersection_cells": int(len(local_cells)),
            "parameter_area_sum": float(total_area),
            "expected_parameter_area": 0.5,
            "absolute_partition_error": float(error),
        })

    max_coverage_error = max(x["absolute_partition_error"] for x in triangle_coverage)
    mapped_min = diagonal_vertices.min(axis=0)
    mapped_max = diagonal_vertices.max(axis=0)
    return {
        "status": "NUMERIC_COMMON_REFINEMENT_AUDIT",
        "source_vertices": int(len(vertices)),
        "source_faces": int(len(faces)),
        "source_face_histogram": {
            str(k): int(sum(len(f) == k for f in faces)) for k in (5, 6)
        },
        "source_triangles_after_face_fan_triangulation": int(len(source_triangles)),
        "ambient_complex": "K1, the six-dimensional unit cube with Freudenthal triangulation",
        "diagonal_subcomplex": "three-cube x1=x4, x2=x5, x3=x6",
        "diagonal_freudenthal_tetrahedra": [
            {
                "axis_order": list(perm),
                "vertices": [
                    [0, 0, 0],
                    [int(i == perm[0]) for i in range(3)],
                    [int(i in perm[:2]) for i in range(3)],
                    [1, 1, 1],
                ],
            }
            for perm in tetrahedra
        ],
        "mapped_diagonal_coordinate_bounds_min": mapped_min.tolist(),
        "mapped_diagonal_coordinate_bounds_max": mapped_max.tolist(),
        "all_mapped_points_inside_diagonal_unit_cube": bool(
            np.all(diagonal_vertices >= 0.0) and np.all(diagonal_vertices <= 1.0)
        ),
        "positive_triangle_tetrahedron_intersections": int(positive_intersections),
        "intersection_cells": cells,
        "per_triangle_coverage": triangle_coverage,
        "max_parameter_area_partition_error": float(max_coverage_error),
        "all_source_triangles_covered": bool(max_coverage_error < 1e-9),
        "common_polyhedral_refinement_exists": True,
        "barycentric_subdivision_yields_compatible_simplicial_refinement": True,
        "soccerball_surface_is_subcomplex_after_common_refinement": True,
        "refinement_is_a_subdivision_of_K1_freudenthal_triangulation": True,
        "is_subcomplex_of_original_cubical_2_skeleton": False,
        "is_embedding_into_finite_q6_graph": False,
        "connection_pullback_defined": False,
        "epistemic_limits": [
            "The existence of a finite common polyhedral refinement follows from intersecting two finite PL complexes in the same ambient diagonal 3-cube.",
            "Barycentric subdivision of the full overlay, including all lower-dimensional intersections, makes the overlay face-compatible and simplicial.",
            "The clipping polygons and area coverage are floating-point NUMERIC checks; they are not an exact-arithmetic certificate.",
            "The construction is in a simplicial refinement of the Freudenthal triangulation of K1, not in the original Q6 graph or cubical 2-skeleton.",
            "A compatible SO(2)-to-SO(3) bundle/connection map remains OPEN."
        ],
    }
