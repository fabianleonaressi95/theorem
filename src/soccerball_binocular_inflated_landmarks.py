"""Binocular reconstruction of landmarks on a bulged soccer-ball shell.

The combinatorial truncated-icosahedron skeleton is fixed. Each polygonal
panel receives a controlled outward sagitta at its centre while its seam
vertices remain fixed. Two calibrated pinhole cameras observe the visible
panel-centre landmarks; ray triangulation reconstructs their 3-D positions.
T171 is then applied to the moving material landmarks with area weights.
This is a synthetic, reproducible geometry/vision audit, not human-vision data.
"""
from __future__ import annotations

import json
import numpy as np

from src.truncated_icosahedron_curvature import (
    _planar_faces,
    truncated_icosahedron_vertices,
)


def _unit(x):
    x = np.asarray(x, dtype=float)
    n = np.linalg.norm(x)
    if n <= 1e-14:
        raise ValueError("zero vector")
    return x / n


def _face_normal(vertices, face):
    p = vertices[list(face)]
    n = None
    for k in range(1, len(p) - 1):
        candidate = np.cross(p[k] - p[0], p[k + 1] - p[0])
        if np.linalg.norm(candidate) > 1e-12:
            n = _unit(candidate)
            break
    if n is None:
        raise ValueError("degenerate face")
    if np.dot(n, p.mean(axis=0)) < 0:
        n = -n
    return n


def _camera(center, target, focal=1.0):
    center = np.asarray(center, dtype=float)
    forward = _unit(np.asarray(target, dtype=float) - center)
    up = np.array([0.0, 1.0, 0.0])
    right = _unit(np.cross(forward, up))
    vertical = _unit(np.cross(right, forward))
    return {"center": center, "right": right, "up": vertical,
            "forward": forward, "focal": float(focal)}


def _project(point, camera):
    rel = np.asarray(point) - camera["center"]
    depth = float(np.dot(rel, camera["forward"]))
    if depth <= 1e-10:
        return None, depth
    uv = camera["focal"] * np.array([
        np.dot(rel, camera["right"]) / depth,
        np.dot(rel, camera["up"]) / depth,
    ])
    return uv, depth


def _ray(uv, camera):
    direction = _unit(
        camera["forward"]
        + (uv[0] / camera["focal"]) * camera["right"]
        + (uv[1] / camera["focal"]) * camera["up"]
    )
    return camera["center"], direction


def _triangulate_two_views(uv_left, uv_right, left, right):
    rays = [_ray(uv_left, left), _ray(uv_right, right)]
    A = np.zeros((3, 3))
    b = np.zeros(3)
    for origin, direction in rays:
        P = np.eye(3) - np.outer(direction, direction)
        A += P
        b += P @ origin
    return np.linalg.solve(A, b)


def _polygon_area_3d(points):
    origin = points[0]
    area = 0.0
    for k in range(1, len(points) - 1):
        area += 0.5 * np.linalg.norm(
            np.cross(points[k] - origin, points[k + 1] - origin)
        )
    return float(area)


def _surface_at_bulge(vertices, faces, q, bulge_fraction=0.08):
    """Return fixed seam vertices, moving face-centre landmarks and areas."""
    edge_lengths = []
    for face in faces:
        p = vertices[list(face)]
        edge_lengths.extend(
            np.linalg.norm(p[(k + 1) % len(p)] - p[k])
            for k in range(len(p))
        )
    scale = float(np.mean(edge_lengths))
    centers, velocities, areas, normals = [], [], [], []
    for face in faces:
        ids = list(face)
        p = vertices[ids]
        normal = _face_normal(vertices, face)
        velocity = bulge_fraction * scale * normal
        center = p.mean(axis=0) + float(q) * velocity
        # The bulged panel is a fan of triangles from the raised centre
        # to its unchanged seam vertices.
        area = 0.0
        for k in range(len(p)):
            area += 0.5 * np.linalg.norm(
                np.cross(p[k] - center, p[(k + 1) % len(p)] - center)
            )
        centers.append(center)
        velocities.append(velocity)
        areas.append(area)
        normals.append(normal)
    return (np.asarray(centers), np.asarray(velocities),
            np.asarray(areas), np.asarray(normals))


def _triangulated_defects(vertices, faces, q, bulge_fraction=0.08):
    centers, _, _, _ = _surface_at_bulge(vertices, faces, q, bulge_fraction)
    points = [x.copy() for x in vertices] + [x.copy() for x in centers]
    angle_sums = np.zeros(len(points))
    triangles = []
    offset = len(vertices)
    for fi, face in enumerate(faces):
        ci = offset + fi
        for k, a in enumerate(face):
            b = face[(k + 1) % len(face)]
            tri = (ci, int(a), int(b))
            triangles.append(tri)
            xyz = np.asarray([points[j] for j in tri])
            for local, idx in enumerate(tri):
                u = xyz[(local + 1) % 3] - xyz[local]
                v = xyz[(local + 2) % 3] - xyz[local]
                cosine = np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))
                angle_sums[idx] += np.arccos(np.clip(cosine, -1.0, 1.0))
    defects = 2.0 * np.pi - angle_sums
    return {
        "triangulated_vertex_count": len(points),
        "triangulated_face_count": len(triangles),
        "defect_sum_radians": float(defects.sum()),
        "gauss_bonnet_target_radians": float(4.0 * np.pi),
        "gauss_bonnet_error": float(abs(defects.sum() - 4.0 * np.pi)),
        "original_seam_vertex_defects_radians": defects[:len(vertices)].tolist(),
        "panel_centre_defects_radians": defects[len(vertices):].tolist(),
        "interpretation": (
            "12-degree Regge defects belong to the unbulged planar reference; "
            "bulging redistributes discrete defects on this explicit fan triangulation."
        ),
    }


def _moments(landmarks, weights, gradient, tau):
    v = np.asarray(landmarks, dtype=float)
    a = np.asarray(weights, dtype=float)
    g = np.asarray(gradient, dtype=float)
    logits = np.log(a) + float(tau) * (v @ g)
    logits -= logits.max()
    p = np.exp(logits)
    p /= p.sum()
    c = p @ v
    centered = v - c
    sigma = (centered.T * p) @ centered
    return p, c, sigma


def _moving_landmark_audit(q, tau, gradient, bulge_fraction=0.08, step=1e-5):
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)
    X, velocity, area, _ = _surface_at_bulge(
        vertices, faces, q, bulge_fraction
    )
    Xp, _, areap, _ = _surface_at_bulge(
        vertices, faces, q + step, bulge_fraction
    )
    Xm, _, aream, _ = _surface_at_bulge(
        vertices, faces, q - step, bulge_fraction
    )
    dlog_area = (np.log(areap) - np.log(aream)) / (2.0 * step)
    dX_fd = (Xp - Xm) / (2.0 * step)
    p, c, sigma = _moments(X, area, gradient, tau)
    score_q = dlog_area + tau * (velocity @ gradient)
    # T171 moving-landmark/configuration derivative.
    derivative_exact = p @ velocity + ((X - c) * p[:, None]).T @ score_q
    cp = _moments(Xp, areap, gradient, tau)[1]
    cm = _moments(Xm, aream, gradient, tau)[1]
    derivative_fd = (cp - cm) / (2.0 * step)
    return {
        "landmark_count": int(len(X)),
        "barycenter": c.tolist(),
        "covariance": sigma.tolist(),
        "covariance_eigenvalues": np.linalg.eigvalsh(sigma).tolist(),
        "tau_response_sigma_g": (sigma @ gradient).tolist(),
        "moving_configuration_derivative_t171": derivative_exact.tolist(),
        "moving_configuration_derivative_finite_difference": derivative_fd.tolist(),
        "moving_configuration_error": float(np.linalg.norm(
            derivative_exact - derivative_fd
        )),
        "mean_landmark_speed_per_q": float(np.mean(np.linalg.norm(velocity, axis=1))),
        "area_log_derivative_norm": float(np.linalg.norm(dlog_area)),
        "weights": "instantaneous bulged-panel areas",
    }


def binocular_inflated_landmark_report(q=1.0, tau=0.35, baseline_fraction=0.55,
                                       bulge_fraction=0.08):
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)
    X, velocity, areas, normals = _surface_at_bulge(
        vertices, faces, q, bulge_fraction
    )
    radius = float(np.max(np.linalg.norm(vertices, axis=1)))
    baseline = baseline_fraction * radius
    camera_distance = 3.2 * radius
    left = _camera([-baseline / 2.0, 0.0, camera_distance], [0, 0, 0])
    right = _camera([baseline / 2.0, 0.0, camera_distance], [0, 0, 0])

    observations = []
    reconstructed = []
    visible_ids = []
    max_reconstruction_error = 0.0
    max_disparity = 0.0
    for i, point in enumerate(X):
        uv_l, depth_l = _project(point, left)
        uv_r, depth_r = _project(point, right)
        if uv_l is None or uv_r is None:
            continue
        estimate = _triangulate_two_views(uv_l, uv_r, left, right)
        error = float(np.linalg.norm(estimate - point))
        disparity = float(np.linalg.norm(uv_l - uv_r))
        max_reconstruction_error = max(max_reconstruction_error, error)
        max_disparity = max(max_disparity, disparity)
        visible_ids.append(i)
        reconstructed.append(estimate)
        observations.append({
            "face_id": i,
            "left_uv": uv_l.tolist(),
            "right_uv": uv_r.tolist(),
            "disparity_norm": disparity,
            "left_depth": depth_l,
            "right_depth": depth_r,
            "triangulation_error": error,
        })
    if len(visible_ids) < 4:
        raise AssertionError("stereo setup must expose at least four landmarks")

    ids = np.asarray(visible_ids, dtype=int)
    rec = np.asarray(reconstructed)
    g = _unit(np.array([1.0, 2.0, -1.0]))
    p, c, sigma = _moments(rec, areas[ids], g, tau)
    material = X[ids]
    stereo_barycenter_error = float(np.linalg.norm(
        c - _moments(material, areas[ids], g, tau)[1]
    ))
    moving = _moving_landmark_audit(q, tau, g, bulge_fraction)

    defects = _triangulated_defects(vertices, faces, q, bulge_fraction)
    return {
        "status": "NUMERIC_SYNTHETIC_BINOCULAR_INFLATED_LANDMARK_AUDIT",
        "model": {
            "combinatorial_vertices": int(len(vertices)),
            "combinatorial_edges": 90,
            "polygon_panels": int(len(faces)),
            "panel_centres_are_bulged_landmarks": True,
            "seam_vertices_fixed": True,
            "inflation_parameter_q": float(q),
            "bulge_fraction_of_mean_edge": float(bulge_fraction),
            "panel_area_weights": "recomputed on the bulged fan surface",
        },
        "stereo": {
            "camera_model": "calibrated pinhole, exact correspondences, noiseless synthetic observations",
            "camera_baseline": baseline,
            "camera_distance": camera_distance,
            "visible_corresponding_landmarks": len(visible_ids),
            "visible_face_ids": visible_ids,
            "max_disparity_norm": max_disparity,
            "max_triangulation_error": max_reconstruction_error,
            "barycenter_from_reconstructed_landmarks": c.tolist(),
            "covariance_from_reconstructed_landmarks": sigma.tolist(),
            "material_vs_stereo_barycenter_error": stereo_barycenter_error,
            "observations": observations,
        },
        "barycenter_gradient_T171": {
            "law_id": "BARYCENTER-GRADIENT-001 / T171",
            "gradient": g.tolist(),
            "tau": float(tau),
            "stereo_visible_support_response": (sigma @ g).tolist(),
            "moving_material_landmark_audit": moving,
        },
        "discrete_curvature": defects,
        "epistemic_limits": [
            "The inflated shell is a controlled synthetic panel-centre sagitta model; it is not a measured pressure/deformation solution.",
            "Stereo uses calibrated pinhole cameras, exact correspondences and no image noise or occlusion model beyond positive depth.",
            "T171 is exact for each finite landmark ensemble; all geometric and stereo evaluations here are NUMERIC.",
            "The 12-degree reference defect is not imposed on the inflated triangulation; defects are recomputed and their sum is checked against 4pi.",
            "The two-camera model is not a physiological model of human binocular vision and does not model Panum's fusional area.",
            "No teleparallel torsion, Burgers vector, Q6 embedding, or causal perceptual claim is inferred.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(binocular_inflated_landmark_report(), indent=2, sort_keys=True))
