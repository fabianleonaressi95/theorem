#!/usr/bin/env python3
"""Pascal incidence + calibrated binocular epipolar audit.

Synthetic pinhole stereo only. This is a geometric audit, not a visual-neuroscience model.
Requires NumPy.
"""
from __future__ import annotations

import json
import math
import numpy as np

from scripts.audits.binocular_orientation_transport import (
    projective_angle_difference, pullback_orientation,
)


def normalize_h(v, tol=1e-14):
    v = np.asarray(v, dtype=float)
    n = float(np.linalg.norm(v))
    if n < tol:
        raise ValueError("degenerate homogeneous vector")
    return v / n


def cross2(a, b):
    return np.cross(np.asarray(a, dtype=float), np.asarray(b, dtype=float))


def project_point(X, C):
    """Normalized pinhole projection for parallel +z cameras."""
    q = np.asarray(X, dtype=float) - np.asarray(C, dtype=float)
    if q[2] <= 0:
        raise ValueError("point lies on/behind the camera image plane")
    return np.array([q[0] / q[2], q[1] / q[2], 1.0])


def pascal_hexagon_residual(points):
    """Pascal collinearity residual for six cyclic points on a conic.

    Opposite-side intersections:
      (p0p1) cap (p3p4), (p1p2) cap (p4p5), (p2p3) cap (p5p0).
    Returns a normalized determinant residual and the three intersections.
    """
    p = np.asarray(points, dtype=float)
    if p.shape != (6, 3):
        raise ValueError("points must have shape (6,3)")
    pairs = (((0, 1), (3, 4)), ((1, 2), (4, 5)), ((2, 3), (5, 0)))
    intersections = []
    for (i, j), (k, ell) in pairs:
        side_a = cross2(p[i], p[j])
        side_b = cross2(p[k], p[ell])
        intersections.append(normalize_h(cross2(side_a, side_b)))
    q = np.asarray(intersections)
    det = abs(float(np.linalg.det(q)))
    scale = float(np.linalg.norm(q[0]) * np.linalg.norm(q[1]) * np.linalg.norm(q[2]))
    return det / max(scale, 1e-30), q


def skew(v):
    x, y, z = map(float, v)
    return np.array([[0., -z, y], [z, 0., -x], [-y, x, 0.]])


def planar_homography_parallel(C_left, C_right, plane_z):
    """Left-to-right homography for parallel +z cameras and the plane z=plane_z."""
    if plane_z == 0:
        raise ValueError("plane must not pass through the camera centers")
    baseline_x = float(np.asarray(C_right)[0] - np.asarray(C_left)[0])
    return np.array([[1.0, 0.0, -baseline_x / plane_z],
                     [0.0, 1.0, 0.0],
                     [0.0, 0.0, 1.0]])


def fundamental_parallel_cameras(C_left, C_right):
    """F for normalized parallel cameras: x_R^T F x_L = 0."""
    baseline = np.asarray(C_right, dtype=float) - np.asarray(C_left, dtype=float)
    return skew(baseline)


def sampson_residual(x_left, x_right, F):
    x_left = np.asarray(x_left, dtype=float)
    x_right = np.asarray(x_right, dtype=float)
    Fx = F @ x_left
    Ftx = F.T @ x_right
    numerator = float(x_right @ F @ x_left)
    denominator = float(Fx[0]**2 + Fx[1]**2 + Ftx[0]**2 + Ftx[1]**2)
    if denominator < 1e-30:
        raise ValueError("degenerate epipolar configuration")
    return numerator**2 / denominator


def angular_coordinates(ray):
    """Azimuth/elevation chart for cameras whose optical axis is +z."""
    d = np.asarray(ray, dtype=float)
    d = d / np.linalg.norm(d)
    h = math.hypot(float(d[0]), float(d[2]))
    if h < 1e-12:
        raise ValueError("camera angular chart singular at its lateral pole")
    return np.array([math.atan2(float(d[0]), float(d[2])),
                     math.asin(float(np.clip(d[1], -1., 1.)))])


def camera_chart_differential(d):
    """Differential of (atan2(dx,dz), asin(dy)) on the unit sphere."""
    d = np.asarray(d, dtype=float)
    d = d / np.linalg.norm(d)
    x, y, z = map(float, d)
    h2 = x*x + z*z
    h = math.sqrt(h2)
    if h < 1e-12:
        raise ValueError("camera angular chart singular at its lateral pole")
    return np.array([
        [z / h2, 0.0, -x / h2],
        [-y*x / h, h, -y*z / h],
    ])


def retinal_jacobian_forward_z(X, C, B):
    """Scene-plane to camera angular-chart Jacobian for +z optical axis."""
    ray = np.asarray(X, dtype=float) - np.asarray(C, dtype=float)
    r = float(np.linalg.norm(ray))
    if r == 0:
        raise ValueError("scene point coincides with camera center")
    d = ray / r
    Dd = (np.eye(3) - np.outer(d, d)) / r
    return camera_chart_differential(d) @ Dd @ np.asarray(B, dtype=float)


def panum_position_gate(X, C_left, C_right, covariance):
    """Illustrative Gaussian gate on angular disparity; covariance is not calibrated."""
    covariance = np.asarray(covariance, dtype=float)
    if covariance.shape != (2, 2) or not np.allclose(covariance, covariance.T):
        raise ValueError("covariance must be symmetric 2x2")
    try:
        np.linalg.cholesky(covariance)
    except np.linalg.LinAlgError as exc:
        raise ValueError("covariance must be positive definite") from exc
    a = angular_coordinates(np.asarray(X) - np.asarray(C_left))
    b = angular_coordinates(np.asarray(X) - np.asarray(C_right))
    delta = a - b
    # Azimuth is periodic; use the principal representative.
    delta[0] = (delta[0] + math.pi) % (2 * math.pi) - math.pi
    mahalanobis2 = float(delta @ np.linalg.solve(covariance, delta))
    return math.exp(-0.5 * mahalanobis2), delta, mahalanobis2


def apply_homography_affine(H, points):
    """Apply a homography and return affine image coordinates with last entry 1."""
    H = np.asarray(H, dtype=float)
    out = []
    for p in points:
        q = H @ np.asarray(p, dtype=float)
        if abs(float(q[2])) < 1e-14:
            raise ValueError("homography maps a point to infinity")
        out.append(q / q[2])
    return np.asarray(out)


def projective_transform_points(H, points):
    H = np.asarray(H, dtype=float)
    if H.shape != (3, 3) or abs(float(np.linalg.det(H))) < 1e-12:
        raise ValueError("H must be an invertible 3x3 matrix")
    return np.asarray([normalize_h(H @ p) for p in points])


def audit():
    baseline = 0.12
    C_left = np.array([-baseline / 2, 0., 0.])
    C_right = np.array([baseline / 2, 0., 0.])
    a, b, z0 = 0.70, 0.45, 4.0
    parameters = np.array([0.0, 0.7, 1.8, 2.7, 4.1, 5.5])
    scene = np.array([[a * math.cos(t), b * math.sin(t), z0]
                      for t in parameters])
    image_left = np.array([project_point(X, C_left) for X in scene])
    image_right = np.array([project_point(X, C_right) for X in scene])
    F = fundamental_parallel_cameras(C_left, C_right)
    H_plane = planar_homography_parallel(C_left, C_right, z0)
    predicted_right = apply_homography_affine(H_plane, image_left)
    planar_homography_max_error = float(np.max(np.abs(predicted_right-image_right)))
    pascal_left, _ = pascal_hexagon_residual(image_left)
    pascal_right, _ = pascal_hexagon_residual(image_right)
    epipolar = [sampson_residual(l, r, F)
                for l, r in zip(image_left, image_right)]

    # Independent image-plane projectivities preserve Pascal incidence.
    H_left = np.array([[1.1, 0.08, 0.03], [-0.04, 0.95, 0.02],
                       [0.05, -0.03, 1.0]])
    H_right = np.array([[0.92, -0.06, 0.01], [0.07, 1.04, -0.02],
                        [-0.02, 0.04, 1.0]])
    transformed_left = projective_transform_points(H_left, image_left)
    transformed_right = projective_transform_points(H_right, image_right)
    F_transformed = np.linalg.inv(H_right).T @ F @ np.linalg.inv(H_left)
    transformed_pascal_left, _ = pascal_hexagon_residual(transformed_left)
    transformed_pascal_right, _ = pascal_hexagon_residual(transformed_right)
    transformed_epipolar = [sampson_residual(l, r, F_transformed)
                            for l, r in zip(transformed_left, transformed_right)]

    # Local tangent transport at one point of the same scene conic.
    k = 2
    t = parameters[k]
    eta = np.array([-a * math.sin(t), b * math.cos(t)])
    B = np.array([[1., 0.], [0., 1.], [0., 0.]])
    JL = retinal_jacobian_forward_z(scene[k], C_left, B)
    JR = retinal_jacobian_forward_z(scene[k], C_right, B)
    retinal_L, retinal_R = JL @ eta, JR @ eta
    pulled_L = pullback_orientation(JL, retinal_L)
    pulled_R = pullback_orientation(JR, retinal_R)
    theta_scene_L = math.atan2(float(pulled_L[1]), float(pulled_L[0]))
    theta_scene_R = math.atan2(float(pulled_R[1]), float(pulled_R[0]))
    orientation_gap = projective_angle_difference(theta_scene_L, theta_scene_R)

    gate, disparity, mahalanobis2 = panum_position_gate(
        scene[k], C_left, C_right, np.diag([0.01**2, 0.01**2])
    )
    return {
        "classification": "NUMERIC_SYNTHETIC_PROJECTIVE_STEREO_AUDIT",
        "six_scene_points_on_one_planar_conic": True,
        "pascal_residual_left": pascal_left,
        "pascal_residual_right": pascal_right,
        "planar_homography_left_to_right": H_plane.tolist(),
        "planar_homography_max_abs_error": planar_homography_max_error,
        "epipolar_sampson_max": max(epipolar),
        "pascal_residual_left_after_independent_projectivity": transformed_pascal_left,
        "pascal_residual_right_after_independent_projectivity": transformed_pascal_right,
        "epipolar_sampson_max_after_projectivity": max(transformed_epipolar),
        "common_scene_orientation_gap_rad": orientation_gap,
        "angular_disparity_rad": disparity.tolist(),
        "illustrative_panum_gate": gate,
        "disparity_mahalanobis2": mahalanobis2,
        "panum_covariance_status": "ILLUSTRATIVE_UNCALIBRATED",
        "interpretation": (
            "Pascal is checked independently in each eye; epipolar geometry checks "
            "labelled point pairs; the Panum gate is applied only after correspondence."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
