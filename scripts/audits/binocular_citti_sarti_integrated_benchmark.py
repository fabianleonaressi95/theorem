#!/usr/bin/env python3
"""Integrated two-eye Citti–Sarti kernel comparison with a Panum gate.

This is a numerical research benchmark, not a physiological calibration.
Each eye receives its own retinal lift of the same 3D feature pair; the
monocular SE(2) kernel is evaluated separately before cross-eye gating.
"""
from __future__ import annotations

import json
import math
import numpy as np

from scripts.audits.citti_sarti_se2_two_point_kernel import (
    solve_relative_kernel,
    two_point_kernel,
)
from scripts.audits.binocular_citti_sarti_panum_gate import (
    binocular_association_kernel,
    panum_gate,
)


def unit(v):
    v = np.asarray(v, dtype=float)
    n = float(np.linalg.norm(v))
    if n <= 1e-15:
        raise ValueError("zero vector has no direction")
    return v / n


def retinal_frame(eye, fixation):
    forward = unit(np.asarray(fixation, float) - np.asarray(eye, float))
    world_right = np.array([1.0, 0.0, 0.0])
    right = unit(world_right - np.dot(world_right, forward) * forward)
    up = unit(np.cross(forward, right))
    return right, up, forward


def retinal_chart(point, eye, frame):
    right, up, forward = frame
    ray = unit(np.asarray(point, float) - np.asarray(eye, float))
    depth = float(np.dot(ray, forward))
    if depth <= 1e-12:
        raise ValueError("point lies on or behind the retinal chart horizon")
    return np.array([np.dot(ray, right) / depth,
                     np.dot(ray, up) / depth])


def retinal_pose_pair(source, target, eye, frame):
    """Lift a 3D segment to source/target poses in this eye's SE(2) chart."""
    source = np.asarray(source, float)
    target = np.asarray(target, float)
    right, up, _ = frame
    poses = []
    for point, tangent in ((source, target - source),
                           (target, target - source)):
        ray = unit(point - np.asarray(eye, float))
        tangent_plane = tangent - np.dot(tangent, ray) * ray
        components = np.array([np.dot(tangent_plane, right),
                               np.dot(tangent_plane, up)])
        if np.linalg.norm(components) <= 1e-14:
            raise ValueError("segment direction is degenerate in retinal tangent plane")
        theta = math.atan2(float(components[1]), float(components[0])) % (2*np.pi)
        xy = retinal_chart(point, eye, frame)
        poses.append(np.array([xy[0], xy[1], theta]))
    return poses[0], poses[1]


def disparity_at(point, left, right, fixation):
    frame_l = retinal_frame(left, fixation)
    frame_r = retinal_frame(right, fixation)
    return retinal_chart(point, left, frame_l) - retinal_chart(point, right, frame_r)


def wrap_angle(a):
    return float((a + np.pi) % (2*np.pi) - np.pi)


def evaluate_pair(solution, source, target, left, right, fixation, covariance):
    frame_l = retinal_frame(left, fixation)
    frame_r = retinal_frame(right, fixation)
    gl, hl = retinal_pose_pair(source, target, left, frame_l)
    gr, hr = retinal_pose_pair(source, target, right, frame_r)
    kl = float(two_point_kernel(solution, gl, hl)["k_v1_symmetric"])
    kr = float(two_point_kernel(solution, gr, hr)["k_v1_symmetric"])
    ds = disparity_at(source, left, right, fixation)
    dt = disparity_at(target, left, right, fixation)
    baseline = kl * kr
    gated = float(binocular_association_kernel(kl, kr, ds, dt, covariance))
    return {
        "monocular_left": kl,
        "monocular_right": kr,
        "monocular_product_baseline": baseline,
        "source_disparity": ds.tolist(),
        "target_disparity": dt.tolist(),
        "source_gate": float(panum_gate(ds, covariance)),
        "target_gate": float(panum_gate(dt, covariance)),
        "binocular_gated_kernel": gated,
        "gated_to_monocular_ratio": gated / baseline if baseline > 0 else None,
        "orientation_left_rad": [float(gl[2]), float(hl[2])],
        "orientation_right_rad": [float(gr[2]), float(hr[2])],
        "raw_orientation_disagreement_rad": [
            wrap_angle(gl[2] - gr[2]), wrap_angle(hl[2] - hr[2])
        ],
    }


def run():
    half_baseline = 0.032
    left = np.array([-half_baseline, 0.0, 0.0])
    right = np.array([half_baseline, 0.0, 0.0])
    fixation = np.array([0.0, 0.0, 1.0])
    source = fixation.copy()

    # Vieth–Müller circle through the two eye centres and fixation.
    circle_center_z = (1.0 - half_baseline**2) / 2.0
    circle_radius = math.hypot(half_baseline, circle_center_z)
    x_target = 0.015
    angle = math.acos(x_target / circle_radius)
    horopter_target = np.array([
        x_target, 0.0, circle_center_z + circle_radius * math.sin(angle)
    ])
    # Same horizontal eccentricity, but moved off the ideal horopter.
    off_horopter_target = np.array([x_target, 0.0, 0.80])

    sigma_arcmin = 5.0  # illustrative only; not a universal Panum calibration
    sigma_rad = math.radians(sigma_arcmin / 60.0)
    covariance = np.diag([sigma_rad**2, sigma_rad**2])

    solution = solve_relative_kernel(
        nx=41, ny=41, ntheta=32, half_width=2.5,
        sigma_xy=0.12, sigma_theta=0.16, final_time=0.08
    )
    horopter = evaluate_pair(solution, source, horopter_target,
                             left, right, fixation, covariance)
    off = evaluate_pair(solution, source, off_horopter_target,
                        left, right, fixation, covariance)

    swapped = evaluate_pair(solution, source, off_horopter_target,
                            right, left, fixation, covariance)
    eye_swap_residual = abs(off["binocular_gated_kernel"] -
                            swapped["binocular_gated_kernel"])
    rotation_residual = abs(
        off["gated_to_monocular_ratio"] -
        float(binocular_association_kernel(
            1.0, 1.0,
            np.array(off["source_disparity"]),
            np.array(off["target_disparity"]),
            covariance
        ))
    )

    return {
        "epistemic_status": "NUMERIC",
        "model": "separate retinal lifts -> two monocular SE(2) kernels -> endpoint Panum gate",
        "geometry": {
            "half_baseline_m": half_baseline,
            "fixation_z_m": 1.0,
            "target_x_m": x_target,
            "horopter_target_z_m": float(horopter_target[2]),
            "off_horopter_target_z_m": float(off_horopter_target[2]),
            "panum_sigma_arcmin_illustrative": sigma_arcmin,
        },
        "monocular_solver": {
            "grid": solution["grid"],
            "dt": solution["dt"],
            "steps": solution["steps"],
            "mass": solution["mass"],
            "mass_error": abs(solution["mass"] - 1.0),
            "minimum_density": solution["minimum_density"],
            "boundary_cell_mass_fraction": solution["boundary_cell_mass_fraction"],
        },
        "horopter_pair": horopter,
        "off_horopter_pair": off,
        "eye_swap_residual": eye_swap_residual,
        "ratio_formula_residual": rotation_residual,
        "interpretation": [
            "The monocular product is the no-binocular-gate baseline.",
            "The gated value is the same two-eye product multiplied by symmetric endpoint Panum weights.",
            "The horopter/off-horopter contrast is a controlled geometric demonstration, not psychophysical validation.",
            "Raw orientation disagreement is reported but is not yet used as a gate; calibrated inter-eye orientation transport remains open.",
            "The illustrative 5 arcmin sigma must be replaced by subject/task-specific measured tolerance."
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
