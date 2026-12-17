"""BARYCENTER-GRADIENT-001 on soccer-ball face landmarks.

The law is evaluated on (i) all 32 face centroids and (ii) the three
incident face-centroids around each of the 60 primal vertices. Polygon
areas are positive reference weights. The resulting local barycenter
displacements define an exact vertex potential; their edge differences
therefore have zero circulation. This is a useful coupling/control, not
a claim that the law alone creates teleparallel torsion.
"""
from __future__ import annotations

import numpy as np

from src.truncated_icosahedron_curvature import (
    _planar_faces,
    truncated_icosahedron_vertices,
)


def exponential_barycenter(landmarks, base_weights, gradient, tau):
    """Return p,c,Sigma and exact analytic response Sigma@g."""
    v = np.asarray(landmarks, dtype=float)
    a = np.asarray(base_weights, dtype=float)
    g = np.asarray(gradient, dtype=float)
    if v.ndim != 2 or a.shape != (len(v),) or g.shape != (v.shape[1],):
        raise ValueError("incompatible landmark, weight, or gradient dimensions")
    if len(v) == 0 or np.any(a <= 0) or not np.all(np.isfinite(a)):
        raise ValueError("landmarks need nonempty support and positive finite weights")
    logits = np.log(a) + float(tau) * (v @ g)
    logits -= np.max(logits)
    p = np.exp(logits)
    p /= p.sum()
    c = p @ v
    centered = v - c
    covariance = (centered.T * p) @ centered
    return {
        "probabilities": p,
        "barycenter": c,
        "covariance": covariance,
        "response": covariance @ g,
        "log_partition_gradient": c,
        "log_partition_hessian": covariance,
    }


def _polygon_area(vertices, face):
    points = vertices[list(face)]
    origin = points[0]
    area = 0.0
    for k in range(1, len(points) - 1):
        area += 0.5 * np.linalg.norm(
            np.cross(points[k] - origin, points[k + 1] - origin)
        )
    return float(area)


def soccerball_barycenter_gradient_report(tau=0.35):
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)
    landmarks = np.asarray([vertices[list(f)].mean(axis=0) for f in faces])
    areas = np.asarray([_polygon_area(vertices, f) for f in faces])

    incident_faces = [[] for _ in vertices]
    for face_id, face in enumerate(faces):
        for vertex_id in face:
            incident_faces[vertex_id].append(face_id)
    if any(len(x) != 3 for x in incident_faces):
        raise AssertionError("truncated icosahedron must be trivalent")

    gradients = [
        np.asarray([1.0, 0.0, 0.0]),
        np.asarray([0.0, 1.0, 0.0]),
        np.asarray([0.0, 0.0, 1.0]),
        np.asarray([1.0, 2.0, -1.0]) / np.sqrt(6.0),
    ]
    global_results = []
    local_results = []
    max_fd_error = 0.0

    for g in gradients:
        global_state = exponential_barycenter(landmarks, areas, g, tau)
        global_before = exponential_barycenter(landmarks, areas, g, tau - 1e-6)
        global_after = exponential_barycenter(landmarks, areas, g, tau + 1e-6)
        fd = (global_after["barycenter"] - global_before["barycenter"]) / 2e-6
        fd_error = float(np.linalg.norm(fd - global_state["response"]))
        max_fd_error = max(max_fd_error, fd_error)
        global_results.append({
            "gradient": g.tolist(),
            "barycenter": global_state["barycenter"].tolist(),
            "covariance": global_state["covariance"].tolist(),
            "response_sigma_g": global_state["response"].tolist(),
            "finite_difference_response": fd.tolist(),
            "finite_difference_error": fd_error,
            "covariance_eigenvalues": np.linalg.eigvalsh(
                global_state["covariance"]
            ).tolist(),
        })

        for vertex_id, face_ids in enumerate(incident_faces):
            ids = np.asarray(face_ids, dtype=int)
            state = exponential_barycenter(
                landmarks[ids], areas[ids], g, tau
            )
            base = exponential_barycenter(
                landmarks[ids], areas[ids], g, 0.0
            )
            local_results.append({
                "vertex_id": int(vertex_id),
                "gradient_index": len(global_results) - 1,
                "incident_faces": ids.tolist(),
                "barycenter": state["barycenter"].tolist(),
                "covariance": state["covariance"].tolist(),
                "response_sigma_g": state["response"].tolist(),
                "displacement_from_tau_zero": (
                    state["barycenter"] - base["barycenter"]
                ).tolist(),
                "covariance_rank_upper_bound": 2,
            })

    # For each gradient, local barycenter displacement is a vertex potential.
    # Its edge differences have identically zero sum around every polygon.
    edge_circulation_errors = []
    for gradient_index in range(len(gradients)):
        by_vertex = {
            row["vertex_id"]: np.asarray(row["displacement_from_tau_zero"])
            for row in local_results
            if row["gradient_index"] == gradient_index
        }
        for face_id, face in enumerate(faces):
            circulation = np.zeros(3)
            for k, vertex_id in enumerate(face):
                next_id = face[(k + 1) % len(face)]
                circulation += by_vertex[next_id] - by_vertex[vertex_id]
            edge_circulation_errors.append({
                "gradient_index": gradient_index,
                "face_id": int(face_id),
                "circulation_norm": float(np.linalg.norm(circulation)),
            })

    return {
        "status": "NUMERIC_BARYCENTER_GRADIENT_SOCCERBALL_COUPLING",
        "law_id": "BARYCENTER-GRADIENT-001",
        "reference_weights": "positive polygon areas of the 32 faces",
        "global_landmark_count": int(len(landmarks)),
        "primal_vertices": int(len(vertices)),
        "primal_edges": 90,
        "polygon_faces": int(len(faces)),
        "local_support_per_vertex": 3,
        "tau": float(tau),
        "global_gradient_runs": global_results,
        "local_vertex_barycenters": local_results,
        "max_finite_difference_error": max_fd_error,
        "max_polygon_edge_circulation_norm": max(
            x["circulation_norm"] for x in edge_circulation_errors
        ),
        "polygon_edge_circulation_diagnostics": edge_circulation_errors,
        "mathematical_identity": "d c/d tau = Sigma(tau) g, exact for every finite landmark set",
        "teleparallel_interpretation": {
            "local_barycenter_displacement_is_vertex_potential": True,
            "induced_edge_cochain_is_exact": True,
            "induced_edge_circulation_is_zero": True,
            "nonzero_burgers_torsion_recovered": False,
            "regge_12_degree_defect_converted_to_torsion": False,
        },
        "epistemic_limits": [
            "The exponential-family identity is exact analytically for each finite local or global landmark set.",
            "The report's face geometry, areas, covariance matrices and finite-difference checks are NUMERIC.",
            "The local supports are the three face centroids incident to each trivalent soccer-ball vertex; this is a declared modelling choice, not a consequence of the abstract law.",
            "The gradient is an externally specified Euclidean vector; it is not inferred from the Regge curvature or the solar gravitational field.",
            "The induced displacement is a vertex potential, so its edge differences have zero circulation by telescoping.",
            "The barycenter-gradient law alone does not generate nonzero teleparallel torsion or identify the 12-degree Regge defect with a Burgers vector.",
            "A connection-covariant, path-dependent affine development is still required; any such extension must preserve the exact BARYCENTER-GRADIENT-001 identity locally."
        ],
    }
