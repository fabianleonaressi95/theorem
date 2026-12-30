#!/usr/bin/env python3
"""Local differential transport of scene-plane orientations to two retinal charts.

This is a geometric audit, not a physiological model. Requires NumPy.
"""
from __future__ import annotations

import json
import math
import numpy as np


def unit(v):
    v = np.asarray(v, dtype=float)
    n = np.linalg.norm(v)
    if n == 0:
        raise ValueError("zero vector")
    return v / n


def angular_chart(d):
    """Return azimuth/elevation chart (alpha,beta) for a unit direction."""
    d = unit(d)
    h = math.hypot(float(d[0]), float(d[1]))
    if h < 1e-10:
        raise ValueError("angular chart singular at either vertical pole")
    alpha = math.atan2(float(d[1]), float(d[0]))
    beta = math.asin(float(np.clip(d[2], -1.0, 1.0)))
    return np.array([alpha, beta])


def chart_differential(d):
    """2x3 derivative of (azimuth,elevation) with respect to unit d."""
    d = unit(d)
    x, y, z = map(float, d)
    h2 = x*x + y*y
    h = math.sqrt(h2)
    if h < 1e-10:
        raise ValueError("angular chart singular at either vertical pole")
    return np.array([
        [-y / h2, x / h2, 0.0],
        [-z*x / h, -z*y / h, h],
    ])


def retinal_jacobian(X, C, B):
    """J = D(chart o normalized-ray)(X) restricted to common scene basis B.

    X,C are 3-vectors; B is 3x2 with columns spanning the chosen scene plane.
    """
    X = np.asarray(X, dtype=float)
    C = np.asarray(C, dtype=float)
    B = np.asarray(B, dtype=float)
    if X.shape != (3,) or C.shape != (3,) or B.shape != (3, 2):
        raise ValueError("expected X,C in R^3 and B of shape (3,2)")
    ray = X - C
    r = float(np.linalg.norm(ray))
    if r == 0:
        raise ValueError("scene point coincides with eye center")
    d = ray / r
    Dd = (np.eye(3) - np.outer(d, d)) / r
    return chart_differential(d) @ Dd @ B


def retinal_orientation(J, eta, unoriented=True, tol=1e-10):
    """Push a scene tangent vector into the retinal chart and return its angle."""
    eta = np.asarray(eta, dtype=float)
    if eta.shape != (2,) or np.linalg.norm(eta) == 0:
        raise ValueError("eta must be a nonzero 2-vector")
    out = np.asarray(J, dtype=float) @ eta
    if np.linalg.norm(out) < tol:
        raise ValueError("orientation collapses at this projection singularity")
    angle = math.atan2(float(out[1]), float(out[0]))
    return angle % (math.pi if unoriented else 2.0 * math.pi)


def pullback_orientation(J, retinal_vector, tol=1e-10):
    """Pull a measured retinal direction back to the common scene-plane basis."""
    J = np.asarray(J, dtype=float)
    v = np.asarray(retinal_vector, dtype=float)
    if J.shape != (2, 2) or v.shape != (2,):
        raise ValueError("expected a 2x2 Jacobian and a 2-vector")
    if abs(float(np.linalg.det(J))) < tol:
        raise ValueError("singular/ill-conditioned local orientation transport")
    return np.linalg.solve(J, v)


def projective_angle_difference(a, b, unoriented=True):
    """Smallest angular difference, modulo pi for edge lines or 2pi for vectors."""
    period = math.pi if unoriented else 2.0 * math.pi
    raw = (float(a) - float(b) + period/2) % period - period/2
    return abs(raw)


def binocular_orientation_disagreement(JL, retinal_L, JR, retinal_R, unoriented=True):
    """Compare two retinal measurements after pullback to the common scene frame."""
    scene_L = pullback_orientation(JL, retinal_L)
    scene_R = pullback_orientation(JR, retinal_R)
    angle_L = math.atan2(float(scene_L[1]), float(scene_L[0]))
    angle_R = math.atan2(float(scene_R[1]), float(scene_R[0]))
    return projective_angle_difference(angle_L, angle_R, unoriented=unoriented)


def binocular_compatibility_gate(disparity, covariance, JL, retinal_L, JR, retinal_R,
                                 sigma_theta, unoriented=True):
    """Gaussian position-and-orientation gate; parameters require empirical calibration."""
    disparity = np.asarray(disparity, dtype=float)
    covariance = np.asarray(covariance, dtype=float)
    if disparity.shape != (2,) or covariance.shape != (2, 2):
        raise ValueError("disparity must be 2D and covariance must be 2x2")
    if not np.allclose(covariance, covariance.T, atol=1e-12):
        raise ValueError("covariance must be symmetric")
    try:
        np.linalg.cholesky(covariance)
    except np.linalg.LinAlgError as exc:
        raise ValueError("covariance must be positive definite") from exc
    if not math.isfinite(float(sigma_theta)) or sigma_theta <= 0:
        raise ValueError("sigma_theta must be finite and positive")
    delta_theta = binocular_orientation_disagreement(
        JL, retinal_L, JR, retinal_R, unoriented=unoriented
    )
    mahalanobis2 = float(disparity @ np.linalg.solve(covariance, disparity))
    gate = math.exp(-0.5 * (mahalanobis2 + (delta_theta / sigma_theta)**2))
    return {"gate": gate, "disparity_mahalanobis2": mahalanobis2,
            "scene_orientation_disagreement_rad": delta_theta}


def finite_difference_jacobian(X, C, B, h=1e-6):
    """Central finite-difference check of the angular chart map."""
    X = np.asarray(X, dtype=float)
    B = np.asarray(B, dtype=float)
    J = np.empty((2, 2), dtype=float)
    for k in range(2):
        xp = X + h * B[:, k]
        xm = X - h * B[:, k]
        dp = unit(xp - C)
        dm = unit(xm - C)
        cp, cm = angular_chart(dp), angular_chart(dm)
        da = (cp[0] - cm[0] + math.pi) % (2*math.pi) - math.pi
        J[:, k] = np.array([da, cp[1] - cm[1]]) / (2*h)
    return J


def audit():
    # A horizontal scene plane at z=4, with a nonzero binocular baseline.
    X = np.array([0.35, 0.20, 4.0])
    B = np.array([[1., 0.], [0., 1.], [0., 0.]])
    C_L = np.array([-0.06, 0., 0.])
    C_R = np.array([ 0.06, 0., 0.])
    JL = retinal_jacobian(X, C_L, B)
    JR = retinal_jacobian(X, C_R, B)
    eta = unit([1.0, 0.7])
    fdL = finite_difference_jacobian(X, C_L, B)
    fdR = finite_difference_jacobian(X, C_R, B)
    thetaL = retinal_orientation(JL, eta)
    thetaR = retinal_orientation(JR, eta)
    # Pull both projected vectors back to the same scene frame.
    backL = pullback_orientation(JL, JL @ eta)
    backR = pullback_orientation(JR, JR @ eta)
    scene_angle_L = math.atan2(backL[1], backL[0]) % math.pi
    scene_angle_R = math.atan2(backR[1], backR[0]) % math.pi
    return {
        "classification": "NUMERIC_SYNTHETIC_GEOMETRIC_AUDIT",
        "left_jacobian": JL.tolist(),
        "right_jacobian": JR.tolist(),
        "left_fd_max_abs_error": float(np.max(np.abs(JL-fdL))),
        "right_fd_max_abs_error": float(np.max(np.abs(JR-fdR))),
        "retinal_edge_angle_left_rad": thetaL,
        "retinal_edge_angle_right_rad": thetaR,
        "retinal_chart_angle_difference_rad": projective_angle_difference(thetaL, thetaR),
        "pulled_back_scene_angle_left_rad": scene_angle_L,
        "pulled_back_scene_angle_right_rad": scene_angle_R,
        "common_scene_frame_difference_rad": projective_angle_difference(scene_angle_L, scene_angle_R),
        "det_left": float(np.linalg.det(JL)),
        "det_right": float(np.linalg.det(JR)),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
