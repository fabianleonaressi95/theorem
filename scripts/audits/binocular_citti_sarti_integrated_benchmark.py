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


def local_tangent_basis(ray, chart_frame):
    """Orthonormal basis of the ray's actual tangent plane."""
    chart_right, _, _ = chart_frame
    right = unit(chart_right - np.dot(chart_right, ray) * ray)
    up = unit(np.cross(ray, right))
    return right, up


def parallel_transport_orientation(point, tangent, eye_from, eye_to, fixation):
    """Levi-Civita transport along the shortest great-circle arc on S^2."""
    ray_from = unit(np.asarray(point, float) - np.asarray(eye_from, float))
    ray_to = unit(np.asarray(point, float) - np.asarray(eye_to, float))
    tangent_from = np.asarray(tangent, float)
    tangent_from = unit(tangent_from - np.dot(tangent_from, ray_from) * ray_from)
    cross = np.cross(ray_from, ray_to)
    sine = float(np.linalg.norm(cross))
    cosine = float(np.clip(np.dot(ray_from, ray_to), -1.0, 1.0))
    if sine <= 1e-14:
        transported = tangent_from if cosine > 0 else -tangent_from
    else:
        axis = cross / sine
        angle = math.atan2(sine, cosine)
        transported = (tangent_from * math.cos(angle)
                       + np.cross(axis, tangent_from) * math.sin(angle)
                       + axis * np.dot(axis, tangent_from) * (1.0-math.cos(angle)))
    transported = unit(transported - np.dot(transported, ray_to) * ray_to)
    frame_to = retinal_frame(eye_to, fixation)
    right_to, up_to = local_tangent_basis(ray_to, frame_to)
    return math.atan2(float(np.dot(transported, up_to)),
                      float(np.dot(transported, right_to)))


def gnomonic_differential_angle(point, tangent, eye, fixation):
    """Angle of the differential of the gnomonic chart applied to a 3D tangent."""
    frame = retinal_frame(eye, fixation)
    ray = unit(np.asarray(point, float) - np.asarray(eye, float))
    tangent = np.asarray(tangent, float)
    tangent = tangent - np.dot(tangent, ray) * ray
    right, up, forward = frame
    depth = float(np.dot(ray, forward))
    if depth <= 1e-12:
        raise ValueError("point lies on or behind the gnomonic horizon")
    ddepth = float(np.dot(tangent, forward))
    x = float(np.dot(ray, right))
    y = float(np.dot(ray, up))
    dx = (float(np.dot(tangent, right)) * depth - x * ddepth) / depth**2
    dy = (float(np.dot(tangent, up)) * depth - y * ddepth) / depth**2
    if math.hypot(dx, dy) <= 1e-14:
        raise ValueError("gnomonic differential is degenerate")
    return math.atan2(dy, dx)


def direct_projection_residual(point, tangent, left, right, fixation):
    """Identify tangent planes by ambient projection from left to right."""
    ray_l = unit(np.asarray(point, float) - np.asarray(left, float))
    ray_r = unit(np.asarray(point, float) - np.asarray(right, float))
    v_l = np.asarray(tangent, float)
    v_l = unit(v_l - np.dot(v_l, ray_l) * ray_l)
    projected = v_l - np.dot(v_l, ray_r) * ray_r
    if np.linalg.norm(projected) <= 1e-14:
        raise ValueError("direct projection is degenerate")
    projected = unit(projected)
    frame_r = retinal_frame(right, fixation)
    right_r, up_r = local_tangent_basis(ray_r, frame_r)
    theta_projected = math.atan2(float(np.dot(projected, up_r)),
                                 float(np.dot(projected, right_r)))
    v_r = np.asarray(tangent, float)
    v_r = unit(v_r - np.dot(v_r, ray_r) * ray_r)
    theta_r = math.atan2(float(np.dot(v_r, up_r)), float(np.dot(v_r, right_r)))
    return wrap_angle(theta_projected - theta_r)


def chart_induced_residual(point, tangent, left, right, fixation):
    """Compare differential angles in the two gnomonic coordinate charts."""
    theta_l = gnomonic_differential_angle(point, tangent, left, fixation)
    theta_r = gnomonic_differential_angle(point, tangent, right, fixation)
    return wrap_angle(theta_l - theta_r)


def compare_tangent_identifications(point, tangent, left, right, fixation):
    """Return residuals from three distinct tangent-plane identifications."""
    lc = orientation_transport_at(point, tangent, left, right, fixation, 0.0, 0.0)
    direct = direct_projection_residual(point, tangent, left, right, fixation)
    chart = chart_induced_residual(point, tangent, left, right, fixation)
    return {
        "levi_civita_residual_rad": lc["left_to_right_residual_rad"],
        "direct_projection_residual_rad": direct,
        "gnomonic_chart_residual_rad": chart,
    }


def orientation_transport_at(point, tangent, left, right, fixation,
                             theta_left, theta_right):
    ray_l = unit(np.asarray(point, float) - np.asarray(left, float))
    ray_r = unit(np.asarray(point, float) - np.asarray(right, float))
    frame_l = retinal_frame(left, fixation)
    frame_r = retinal_frame(right, fixation)
    right_l, up_l = local_tangent_basis(ray_l, frame_l)
    right_r, up_r = local_tangent_basis(ray_r, frame_r)
    tangent_l = unit(np.asarray(tangent, float) -
                     np.dot(tangent, ray_l) * ray_l)
    tangent_r = unit(np.asarray(tangent, float) -
                     np.dot(tangent, ray_r) * ray_r)
    theta_l_local = math.atan2(float(np.dot(tangent_l, up_l)),
                               float(np.dot(tangent_l, right_l)))
    theta_r_local = math.atan2(float(np.dot(tangent_r, up_r)),
                               float(np.dot(tangent_r, right_r)))
    transported = parallel_transport_orientation(
        point, tangent_l, left, right, fixation
    )
    residual = wrap_angle(transported - theta_r_local)
    reverse = parallel_transport_orientation(
        point, tangent_r, right, left, fixation
    )
    reverse_residual = wrap_angle(reverse - theta_l_local)
    return {
        "left_to_right_transported_angle_rad": transported,
        "right_measured_local_angle_rad": theta_r_local,
        "left_measured_local_angle_rad": theta_l_local,
        "left_to_right_residual_rad": residual,
        "right_to_left_residual_rad": reverse_residual,
        "reciprocity_residual_rad": wrap_angle(residual + reverse_residual),
    }


def evaluate_pair(solution, source, target, left, right, fixation, covariance,
                  sigma_orientation_rad):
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
    tangent = np.asarray(target, float) - np.asarray(source, float)
    source_transport = orientation_transport_at(
        source, tangent, left, right, fixation, gl[2], gr[2]
    )
    target_transport = orientation_transport_at(
        target, tangent, left, right, fixation, hl[2], hr[2]
    )
    angular_source = math.exp(-0.5 * (
        source_transport["left_to_right_residual_rad"] / sigma_orientation_rad
    )**2)
    angular_target = math.exp(-0.5 * (
        target_transport["left_to_right_residual_rad"] / sigma_orientation_rad
    )**2)
    angular_ratio = math.sqrt(angular_source * angular_target)
    combined = gated * angular_ratio
    source_methods = compare_tangent_identifications(
        source, tangent, left, right, fixation
    )
    target_methods = compare_tangent_identifications(
        target, tangent, left, right, fixation
    )
    method_width = sigma_orientation_rad
    method_gates = {}
    for method in ("levi_civita", "direct_projection", "gnomonic_chart"):
        rs = source_methods[method + "_residual_rad"]
        rt = target_methods[method + "_residual_rad"]
        reverse_rs = compare_tangent_identifications(
            source, tangent, right, left, fixation
        )[method + "_residual_rad"]
        reverse_rt = compare_tangent_identifications(
            target, tangent, right, left, fixation
        )[method + "_residual_rad"]
        gs = math.exp(-0.5 * (rs / method_width)**2)
        gt = math.exp(-0.5 * (rt / method_width)**2)
        reverse_gs = math.exp(-0.5 * (reverse_rs / method_width)**2)
        reverse_gt = math.exp(-0.5 * (reverse_rt / method_width)**2)
        forward_ratio = math.sqrt(gs * gt)
        reverse_ratio = math.sqrt(reverse_gs * reverse_gt)
        ratio = math.sqrt(forward_ratio * reverse_ratio)
        method_gates[method] = {
            "source_gate_forward": gs,
            "target_gate_forward": gt,
            "source_gate_reverse": reverse_gs,
            "target_gate_reverse": reverse_gt,
            "orientation_gate_ratio_forward": forward_ratio,
            "orientation_gate_ratio_reverse": reverse_ratio,
            "orientation_gate_ratio": ratio,
            "combined_score": gated * ratio,
            "combined_to_monocular_ratio": (gated * ratio / baseline
                                             if baseline > 0 else None),
        }
    return {
        "monocular_left": kl,
        "monocular_right": kr,
        "monocular_product_baseline": baseline,
        "source_disparity": ds.tolist(),
        "target_disparity": dt.tolist(),
        "source_gate": float(panum_gate(ds, covariance)),
        "target_gate": float(panum_gate(dt, covariance)),
        "binocular_panum_kernel": gated,
        "binocular_gated_kernel": gated,
        "gated_to_monocular_ratio": gated / baseline if baseline > 0 else None,
        "panum_to_monocular_ratio": gated / baseline if baseline > 0 else None,
        "source_orientation_transport": source_transport,
        "source_tangent_identifications": source_methods,
        "target_tangent_identifications": target_methods,
        "tangent_identification_gates": method_gates,
        "target_orientation_transport": target_transport,
        "source_orientation_gate": angular_source,
        "target_orientation_gate": angular_target,
        "orientation_gate_ratio": angular_ratio,
        "binocular_panum_orientation_kernel": combined,
        "combined_to_monocular_ratio": combined / baseline if baseline > 0 else None,
        "orientation_sigma_rad_illustrative": sigma_orientation_rad,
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

    circle_center_z = (1.0 - half_baseline**2) / 2.0
    circle_radius = math.hypot(half_baseline, circle_center_z)
    x_target = 0.015
    angle = math.acos(x_target / circle_radius)
    horopter_target = np.array([
        x_target, 0.0, circle_center_z + circle_radius * math.sin(angle)
    ])
    off_horopter_target = np.array([x_target, 0.0, 0.95])
    oblique_target = np.array([0.015, 0.012, 0.95])

    sigma_arcmin = 5.0
    sigma_rad = math.radians(sigma_arcmin / 60.0)
    covariance = np.diag([sigma_rad**2, sigma_rad**2])
    sigma_orientation_deg = 3.0
    sigma_orientation_rad = math.radians(sigma_orientation_deg)

    solution = solve_relative_kernel(
        nx=41, ny=41, ntheta=32, half_width=2.5,
        sigma_xy=0.12, sigma_theta=0.16, final_time=0.08
    )
    args = (solution, source)
    horopter = evaluate_pair(*args, horopter_target, left, right, fixation,
                             covariance, sigma_orientation_rad)
    off = evaluate_pair(*args, off_horopter_target, left, right, fixation,
                        covariance, sigma_orientation_rad)
    oblique = evaluate_pair(*args, oblique_target, left, right, fixation,
                            covariance, sigma_orientation_rad)
    sweep_targets = [
        np.array([0.015, 0.006, 0.95]),
        np.array([0.015, 0.012, 0.95]),
        np.array([0.015, 0.024, 0.95]),
        np.array([0.015, -0.012, 0.95]),
        np.array([0.015, 0.012, 0.90]),
        np.array([0.015, 0.012, 1.05]),
    ]
    orientation_sweep = []
    for target in sweep_targets:
        sample = evaluate_pair(*args, target, left, right, fixation,
                               covariance, sigma_orientation_rad)
        orientation_sweep.append({
            "target_m": target.tolist(),
            "residuals": sample["target_tangent_identifications"],
            "gate_ratios": {
                key: value["orientation_gate_ratio"]
                for key, value in sample["tangent_identification_gates"].items()
            },
        })

    swapped_off = evaluate_pair(*args, off_horopter_target, right, left, fixation,
                                covariance, sigma_orientation_rad)
    swapped_oblique = evaluate_pair(*args, oblique_target, right, left, fixation,
                                    covariance, sigma_orientation_rad)
    eye_swap_residual = abs(
        off["binocular_panum_orientation_kernel"] -
        swapped_off["binocular_panum_orientation_kernel"]
    )
    oblique_eye_swap_residual = abs(
        oblique["binocular_panum_orientation_kernel"] -
        swapped_oblique["binocular_panum_orientation_kernel"]
    )
    ratio_formula_residual = abs(
        off["panum_to_monocular_ratio"] -
        math.sqrt(off["source_gate"] * off["target_gate"])
    )
    reciprocity_residual = max(
        abs(oblique["source_orientation_transport"]["reciprocity_residual_rad"]),
        abs(oblique["target_orientation_transport"]["reciprocity_residual_rad"])
    )

    return {
        "epistemic_status": "NUMERIC",
        "model": "two eye-specific SE(2) kernels + endpoint Panum gate + spherical orientation transport gate",
        "geometry": {
            "half_baseline_m": half_baseline,
            "fixation_z_m": 1.0,
            "target_x_m": x_target,
            "horopter_target_z_m": float(horopter_target[2]),
            "off_horopter_target_z_m": float(off_horopter_target[2]),
            "oblique_target_m": oblique_target.tolist(),
            "panum_sigma_arcmin_illustrative": sigma_arcmin,
            "orientation_sigma_degrees_illustrative": sigma_orientation_deg,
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
        "oblique_pair": oblique,
        "orientation_sweep": orientation_sweep,
        "oblique_swapped_pair": swapped_oblique,
        "eye_swap_residual": eye_swap_residual,
        "oblique_eye_swap_residual": oblique_eye_swap_residual,
        "orientation_transport_reciprocity_residual_rad": reciprocity_residual,
        "ratio_formula_residual": ratio_formula_residual,
        "interpretation": [
            "The monocular product is the no-gate baseline.",
            "Panum disparity and transported orientation are gated independently at both endpoints.",
            "Orientation transport is Levi-Civita parallel transport along the shortest great-circle arc between the two eye rays.",
            "Both Gaussian widths are illustrative and are not psychophysically calibrated.",
            "The oblique test is a geometric numerical audit, not physiological validation."
        ],
    }

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
