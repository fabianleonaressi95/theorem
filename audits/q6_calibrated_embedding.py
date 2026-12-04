"""Calibration-driven affine Q6 -> R3 embedding and physical cycle routes.

Calibration coordinates and measured positions are in metres. The model is
an affine map from the six binary Q6 coordinates to R3; it is not an
isometric embedding and it is not inferred without calibration data.
"""
from __future__ import annotations

import numpy as np

from audits.aquarius_q6_em_bridge import V
from audits.aquarius_q6_winding_network import q6_winding_current_operator
from audits.aquarius_q6_physical_routes import solve_q6_physical_route_network
from audits.q6_projected_face_flux import project_q6_square_faces


def fit_q6_affine_embedding(
    anchor_vertices,
    measured_positions_m,
    *,
    max_condition=1.0e10,
    rank_tolerance=None,
):
    """Fit x -> origin + P x from at least seven affinely independent anchors.

    anchor_vertices is an (n,6) binary array; measured_positions_m is (n,3).
    The seven affine degrees of freedom (offset plus six axis vectors) must
    be identified by the calibration design matrix, not regularized guesses.
    """
    x = np.asarray(anchor_vertices, dtype=float)
    y = np.asarray(measured_positions_m, dtype=float)
    if x.ndim != 2 or x.shape[1] != 6 or not np.all(np.isfinite(x)):
        raise ValueError("anchor_vertices must be a finite (n, 6) array")
    if len(x) < 7:
        raise ValueError("calibration design rank cannot reach 7: at least seven anchors are required")
    if not np.all((x == 0.0) | (x == 1.0)):
        raise ValueError("anchor_vertices must contain binary Q6 coordinates")
    if y.shape != (len(x), 3) or not np.all(np.isfinite(y)):
        raise ValueError("measured_positions_m must be a finite (n,3) array")
    if len(np.unique(x, axis=0)) != len(x):
        raise ValueError("calibration anchor vertices must be unique")
    max_condition = float(max_condition)
    if not np.isfinite(max_condition) or max_condition <= 1:
        raise ValueError("max_condition must be finite and greater than one")

    design = np.column_stack((np.ones(len(x)), x))
    rank = int(np.linalg.matrix_rank(design, tol=rank_tolerance))
    if rank != 7:
        raise ValueError(
            f"calibration anchors do not identify all six axes: design rank {rank}/7"
        )
    condition = float(np.linalg.cond(design))
    if not np.isfinite(condition) or condition > max_condition:
        raise ValueError(
            f"calibration design is ill-conditioned ({condition:.6g} > {max_condition:.6g})"
        )

    coefficients, _, _, _ = np.linalg.lstsq(design, y, rcond=None)
    fitted = design @ coefficients
    residual = fitted - y
    residual_norms = np.linalg.norm(residual, axis=1)
    scale = max(float(np.max(np.linalg.norm(y - y.mean(axis=0), axis=1))), np.finfo(float).tiny)
    return {
        "projection_m": coefficients[1:].T,
        "origin_m": coefficients[0].copy(),
        "anchor_count": len(x),
        "design_rank": rank,
        "design_condition_number": condition,
        "anchor_residuals_m": residual,
        "anchor_residual_rms_m": float(np.sqrt(np.mean(np.sum(residual**2, axis=1)))),
        "anchor_residual_max_m": float(np.max(residual_norms)),
        "anchor_residual_max_relative": float(np.max(residual_norms) / scale),
        "calibration_coordinates": x.copy(),
        "measured_positions_m": y.copy(),
        "fitted_positions_m": fitted,
        "units": "metres",
        "model": "unregularized affine map R^6 -> R^3 fitted by least squares",
    }


def q6_embedding_diagnostics(projection_m, origin_m=None, *, tolerance_m=1e-10):
    """Project all 64 vertices, 192 edges and 240 faces and reject collapses."""
    p = np.asarray(projection_m, dtype=float)
    o = np.zeros(3) if origin_m is None else np.asarray(origin_m, dtype=float)
    tol = float(tolerance_m)
    if p.shape != (3, 6) or not np.all(np.isfinite(p)):
        raise ValueError("projection_m must be a finite 3x6 matrix")
    if o.shape != (3,) or not np.all(np.isfinite(o)):
        raise ValueError("origin_m must be a finite 3-vector")
    if not np.isfinite(tol) or tol < 0:
        raise ValueError("tolerance_m must be finite and non-negative")

    vertices = np.asarray(V, dtype=float) @ p.T + o
    delta = vertices[:, None, :] - vertices[None, :, :]
    distances = np.linalg.norm(delta, axis=2)
    distances[np.diag_indices_from(distances)] = np.inf
    min_vertex_separation = float(np.min(distances))
    if min_vertex_separation <= tol:
        raise ValueError(
            f"distinct Q6 vertices collide in R3: minimum separation "
            f"{min_vertex_separation:.6g} m <= tolerance {tol:.6g} m"
        )

    edge_pairs = []
    for i, vertex in enumerate(V):
        for axis in range(6):
            if vertex[axis] == 0:
                other = list(vertex)
                other[axis] = 1
                edge_pairs.append((i, V.index(tuple(other))))
    edge_lengths = np.asarray([
        np.linalg.norm(vertices[b] - vertices[a]) for a, b in edge_pairs
    ])
    if np.min(edge_lengths) <= tol:
        raise ValueError("projection collapses one or more Q6 edges")

    faces = project_q6_square_faces(p, origin=o)
    face_areas = np.linalg.norm(faces["area_vectors"], axis=1)
    if np.min(face_areas) <= tol**2:
        raise ValueError("projection collapses one or more Q6 square faces")

    return {
        "vertex_positions_m": vertices,
        "edge_pairs": np.asarray(edge_pairs, dtype=int),
        "edge_lengths_m": edge_lengths,
        "face_area_vectors_m2": faces["area_vectors"],
        "face_areas_m2": face_areas,
        "projection_rank": int(np.linalg.matrix_rank(p)),
        "minimum_vertex_separation_m": min_vertex_separation,
        "minimum_edge_length_m": float(np.min(edge_lengths)),
        "maximum_edge_length_m": float(np.max(edge_lengths)),
        "minimum_face_area_m2": float(np.min(face_areas)),
        "maximum_face_area_m2": float(np.max(face_areas)),
        "tolerance_m": tol,
        "embedding_scope": (
            "calibrated affine projection; 64 distinct vertices, 192 non-collapsed "
            "edges and 240 non-collapsed coordinate faces; no claim of isometry"
        ),
    }


def q6_cycles_to_physical_routes(winding_paths, embedding):
    """Convert validated closed Q6 edge cycles into calibrated 3-D polylines."""
    paths = [list(path) for path in winding_paths]
    q6_winding_current_operator(paths)  # checks graph adjacency, closure and independence
    vertices = np.asarray(embedding["vertex_positions_m"], dtype=float)
    if vertices.shape != (64, 3) or not np.all(np.isfinite(vertices)):
        raise ValueError("embedding must contain 64 finite projected Q6 vertices")
    return tuple(vertices[np.asarray(path, dtype=int)] for path in paths)


def solve_calibrated_q6_cycle_network(
    winding_paths,
    calibration,
    magnetic_field_phasor,
    omega,
    *,
    wire_radius,
    resistivity,
    quadrature_order=12,
    embedding_tolerance_m=1e-10,
):
    """Fit Q6 from measured anchors, map graph cycles to 3-D, and solve AC."""
    embedding = q6_embedding_diagnostics(
        calibration["projection_m"],
        calibration["origin_m"],
        tolerance_m=embedding_tolerance_m,
    )
    routes = q6_cycles_to_physical_routes(winding_paths, embedding)
    result = solve_q6_physical_route_network(
        routes,
        magnetic_field_phasor,
        omega,
        wire_radius=wire_radius,
        resistivity=resistivity,
        quadrature_order=quadrature_order,
    )
    result.update({
        "calibration": calibration,
        "embedding_diagnostics": embedding,
        "q6_winding_paths": tuple(tuple(int(v) for v in path) for path in winding_paths),
        "geometry_provenance": "Q6 graph cycles mapped through measured affine calibration anchors",
        "scope": (
            "calibration-derived affine Q6-to-R3 map and closed Q6 graph cycles; "
            "one physical series turn per cycle; supplied anchor data are required; "
            "not an isometric embedding or an automatically designed multi-turn coil"
        ),
    })
    return result
