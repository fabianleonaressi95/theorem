#!/usr/bin/env python3
"""3-D depth-layer audit for binocular projective geometry.

Shows exactly where a plane-induced homography stops applying, while the
epipolar constraint remains valid. NumPy only; synthetic parallel pinhole pair.
"""
from __future__ import annotations
import json
import math
import numpy as np


def skew(v):
    x, y, z = map(float, v)
    return np.array([[0., -z, y], [z, 0., -x], [-y, x, 0.]])


def project(X, C):
    q = np.asarray(X, dtype=float) - np.asarray(C, dtype=float)
    if q[2] <= 0:
        raise ValueError("point must be in front of camera")
    return np.array([q[0] / q[2], q[1] / q[2], 1.])


def plane_homography(baseline, z):
    if z <= 0:
        raise ValueError("plane depth must be positive")
    return np.array([[1., 0., -baseline/z], [0., 1., 0.], [0., 0., 1.]])


def fundamental_parallel(baseline):
    return skew([baseline, 0., 0.])


def sampson(xl, xr, F):
    Fx, Ftx = F @ xl, F.T @ xr
    e = float(xr @ F @ xl)
    den = Fx[0]**2 + Fx[1]**2 + Ftx[0]**2 + Ftx[1]**2
    return e*e/max(float(den), 1e-30)


def apply_H(H, x):
    y = H @ x
    return y/y[2]


def pascal_residual(points):
    """Normalized Pascal determinant for six cyclic points in P^2."""
    p = np.asarray(points, dtype=float)
    if p.shape != (6, 3):
        raise ValueError("six homogeneous image points required")
    pairs = (((0,1),(3,4)), ((1,2),(4,5)), ((2,3),(5,0)))
    q = []
    for (i,j),(k,l) in pairs:
        line1, line2 = np.cross(p[i],p[j]), np.cross(p[k],p[l])
        z = np.cross(line1,line2)
        nz = np.linalg.norm(z)
        if nz < 1e-14:
            raise ValueError("degenerate Pascal intersection")
        q.append(z/nz)
    q = np.asarray(q)
    return abs(float(np.linalg.det(q))) / max(float(np.prod(np.linalg.norm(q,axis=1))),1e-30)


def conic_at_depth(a, b, z, phases):
    return np.array([[a*math.cos(t), b*math.sin(t), z] for t in phases])


def audit():
    baseline, z_ref = 0.12, 4.0
    CL = np.array([-baseline/2, 0., 0.])
    CR = np.array([ baseline/2, 0., 0.])
    phases = np.array([0., .7, 1.8, 2.7, 4.1, 5.5])
    H = plane_homography(baseline, z_ref)
    F = fundamental_parallel(baseline)

    # Same six conic parameters, on two distinct fronto-parallel planes.
    layers = {}
    all_errors, all_epi, all_depth_errors = [], [], []
    for z in (z_ref, 6.0):
        scene = conic_at_depth(.70, .45, z, phases)
        left = np.array([project(X, CL) for X in scene])
        right = np.array([project(X, CR) for X in scene])
        predicted = np.array([apply_H(H, p) for p in left])
        hom_err = float(np.max(np.abs(predicted-right)))
        epi = [sampson(l,r,F) for l,r in zip(left,right)]
        # For this rectified pair disparity d = u_L-u_R = baseline/Z.
        disparities = left[:,0]-right[:,0]
        depth_est = baseline/disparities
        depth_err = float(np.max(np.abs(depth_est-z)))
        layers[str(z)] = {
            "pascal_left": pascal_residual(left),
            "pascal_right": pascal_residual(right),
            "reference_plane_homography_max_error": hom_err,
            "epipolar_sampson_max": max(epi),
            "triangulated_depth_max_abs_error": depth_err,
            "horizontal_disparity_mean": float(np.mean(disparities)),
        }
        all_errors.append(hom_err)
        all_epi.extend(epi)
        all_depth_errors.append(depth_err)

    # Six points with varying depth: no single z=z_ref homography maps all.
    depths = np.array([3.2, 3.6, 4.0, 4.5, 5.2, 6.0])
    scene = np.array([[.70*math.cos(t), .45*math.sin(t), z]
                      for t,z in zip(phases,depths)])
    left = np.array([project(X,CL) for X in scene])
    right = np.array([project(X,CR) for X in scene])
    predicted = np.array([apply_H(H,p) for p in left])
    per_point_error = np.linalg.norm(predicted[:,:2]-right[:,:2],axis=1)
    epi_mixed = [sampson(l,r,F) for l,r in zip(left,right)]
    disparity = left[:,0]-right[:,0]
    depth_est = baseline/disparity

    # A mixed-depth six-tuple is not asserted to be a conic: Pascal is
    # deliberately not applied to it. Each constant-depth layer is planar.
    return {
        "classification": "NUMERIC_SYNTHETIC_3D_RECTIFIED_STEREO_AUDIT",
        "camera_model": "calibrated parallel pinhole cameras, optical axis +z",
        "baseline": baseline,
        "reference_plane_depth": z_ref,
        "constant_depth_conic_layers": layers,
        "mixed_depth_scene": {
            "depths": depths.tolist(),
            "reference_plane_homography_errors": per_point_error.tolist(),
            "reference_plane_homography_max_error": float(np.max(per_point_error)),
            "epipolar_sampson_max": max(epi_mixed),
            "triangulated_depths": depth_est.tolist(),
            "triangulated_depth_max_abs_error": float(np.max(np.abs(depth_est-depths))),
            "disparities": disparity.tolist(),
        },
        "theorem_level_interpretation": {
            "plane_homography": "EXACT only for points on its defining plane",
            "epipolar_constraint": "EXACT for all finite 3-D point correspondences in this calibrated camera pair",
            "depth_from_rectified_disparity": "EXACT in the noiseless pinhole model when disparity is nonzero",
            "pascal": "applies to six points on one planar conic in each image; not to an arbitrary non-planar six-point set",
            "panum": "must be evaluated after correspondence and with independently calibrated covariance",
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
