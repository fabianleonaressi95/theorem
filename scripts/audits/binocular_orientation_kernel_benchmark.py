#!/usr/bin/env python3
"""Synthetic binocular reconstruction benchmark with an orientation-kernel smoother.

The cortical-inspired stage uses known cyclic neighborhood on a synthetic conic.
It tests geometric denoising, NOT blind correspondence discovery or the full
Citti-Sarti PDE.
"""
from __future__ import annotations

import argparse
import json
import math
import random
from statistics import mean


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def sub(u, v):
    return tuple(x-y for x, y in zip(u, v))


def add(u, v):
    return tuple(x+y for x, y in zip(u, v))


def scale(c, u):
    return tuple(c*x for x in u)


def norm(u):
    return math.sqrt(dot(u, u))


def scene_conic(n=64, a_axis=0.70, b_axis=0.45, z0=4.0, tilt=0.25):
    """A planar ellipse tilted about the x-axis, hence with varying depth."""
    points = []
    for i in range(n):
        t = 2.0*math.pi*i/n
        points.append((a_axis*math.cos(t),
                       b_axis*math.cos(tilt)*math.sin(t),
                       z0 + b_axis*math.sin(tilt)*math.sin(t)))
    return points


def angles(point, eye):
    q = sub(point, eye)
    x, y, z = q
    if z <= 0:
        raise ValueError("All scene points must lie in front of both eyes.")
    return (math.atan2(x, z), math.atan2(y, math.hypot(x, z)))


def ray_direction(pair):
    alpha, beta = pair
    return (math.cos(beta)*math.sin(alpha),
            math.sin(beta),
            math.cos(beta)*math.cos(alpha))


def noisy_observations(points, a, sigma, seed):
    rng = random.Random(seed)
    left_eye, right_eye = (-a, 0.0, 0.0), (a, 0.0, 0.0)
    left, right = [], []
    for p in points:
        l, r = angles(p, left_eye), angles(p, right_eye)
        left.append(tuple(v+rng.gauss(0.0, sigma) for v in l))
        right.append(tuple(v+rng.gauss(0.0, sigma) for v in r))
    return left, right


def triangulate_pair(left_angles, right_angles, a):
    """Closest-point midpoint of the two measured unit rays."""
    c_l, c_r = (-a, 0.0, 0.0), (a, 0.0, 0.0)
    d_l, d_r = ray_direction(left_angles), ray_direction(right_angles)
    w = sub(c_l, c_r)
    b = dot(d_l, d_r)
    d, e = dot(d_l, w), dot(d_r, w)
    den = 1.0-b*b
    if den <= 1e-14:
        raise ValueError("Stereo rays are numerically parallel.")
    s = (b*e-d)/den
    t = (e-b*d)/den
    p_l = add(c_l, scale(s, d_l))
    p_r = add(c_r, scale(t, d_r))
    return scale(0.5, add(p_l, p_r))


def triangulate_all(left, right, a):
    return [triangulate_pair(l, r, a) for l, r in zip(left, right)]


def tangent_orientations(observations):
    n = len(observations)
    result = []
    for i in range(n):
        before, after = observations[(i-1) % n], observations[(i+1) % n]
        result.append(math.atan2(after[1]-before[1], after[0]-before[0]))
    return result


def orientation_kernel_smooth(points3d, left, right, strength=0.25,
                              position_scale=0.10, orientation_scale=0.25):
    """One-step graph regularizer with binocular position/orientation weights.

    The graph edges are the known predecessor/successor pairs of the synthetic
    conic. This is an explicit surrogate, not the original Citti-Sarti kernel.
    """
    n = len(points3d)
    theta_l, theta_r = tangent_orientations(left), tangent_orientations(right)
    out = []
    for i in range(n):
        accum = points3d[i]
        total = 1.0
        for j in ((i-1) % n, (i+1) % n):
            dl2 = sum((left[i][k]-left[j][k])**2 for k in range(2))
            dr2 = sum((right[i][k]-right[j][k])**2 for k in range(2))
            dtheta_l = theta_l[i]-theta_l[j]
            dtheta_r = theta_r[i]-theta_r[j]
            orient_penalty = ((1.0-math.cos(2.0*dtheta_l)) +
                              (1.0-math.cos(2.0*dtheta_r))) / (orientation_scale**2)
            position_penalty = (dl2+dr2)/(2.0*position_scale**2)
            weight = math.exp(-position_penalty-orient_penalty)
            coeff = strength*weight
            accum = add(accum, scale(coeff, points3d[j]))
            total += coeff
        out.append(scale(1.0/total, accum))
    return out


def rmse(estimates, truth):
    total = sum(sum((p[k]-q[k])**2 for k in range(3))
                for p, q in zip(estimates, truth))
    return math.sqrt(total/(3.0*len(truth)))


def fixation_ranks(a, f):
    r2 = a*a+f*f
    # Analytic Jacobians: disparity has rank 1; four angular coordinates rank 3.
    j_delta = ((0.0, 0.0, -2.0*a/r2), (0.0, 0.0, 0.0))
    j_full = ((0.0, 0.0, -2.0*a/r2),
              (0.0, 0.0, 0.0),
              (f/r2, 0.0, 0.0),
              (0.0, 1.0/math.sqrt(r2), 0.0))
    return {"disparity_only_rank": 1, "four_angle_rank": 3,
            "disparity_jacobian": j_delta, "four_angle_jacobian": j_full}


def run_benchmark(seeds=20, n=64, a=0.06, f=4.0, sigma=0.0005,
                  strength=0.25):
    if seeds < 1 or n < 8 or a <= 0 or f <= 0 or sigma < 0:
        raise ValueError("Require seeds>=1, n>=8, a,f>0 and sigma>=0.")
    truth = scene_conic(n=n)
    errors_b, errors_c = [], []
    for seed in range(seeds):
        left, right = noisy_observations(truth, a, sigma, seed)
        raw = triangulate_all(left, right, a)
        regularized = orientation_kernel_smooth(raw, left, right,
                                                  strength=strength)
        errors_b.append(rmse(raw, truth))
        errors_c.append(rmse(regularized, truth))
    return {
        "parameters": {"seeds": seeds, "points_per_conic": n,
                       "baseline_m": 2*a, "fixation_depth_m": f,
                       "angular_noise_std_rad": sigma,
                       "kernel_strength": strength},
        "local_observability": fixation_ranks(a, f),
        "model_A_disparity_only": {
            "status": "NOT_IDENTIFIABLE_AS_3D_AT_FIXATION",
            "rank": 1,
            "interpretation": "disparity alone does not provide three local scene coordinates"
        },
        "model_B_four_angle_triangulation": {
            "mean_3d_rmse_m": mean(errors_b),
            "seed_rmse_m": errors_b,
            "uses": "both eyes' measured azimuth and elevation"
        },
        "model_C_orientation_kernel_regularization": {
            "mean_3d_rmse_m": mean(errors_c),
            "seed_rmse_m": errors_c,
            "relative_rmse_change_vs_B": (mean(errors_c)-mean(errors_b))/mean(errors_b),
            "uses": "same four angular measurements plus known cyclic conic adjacency"
        },
        "scope_limitations": [
            "synthetic calibrated pinhole geometry only",
            "the conic point order is supplied; this is not blind correspondence matching",
            "the orientation kernel is a Citti-Sarti-inspired graph surrogate, not the original cortical PDE",
            "no physiological Panum covariance is assumed or calibrated"
        ],
        "epistemic_status": {
            "fixation_ranks": "PROVED_ANALYTICALLY",
            "triangulation_and_noise_results": "NUMERIC_SYNTHETIC",
            "kernel_improvement": "NUMERIC_SYNTHETIC_IF_ERROR_DECREASES",
            "blind_matching": "OPEN",
            "original_citti_sarti_validation": "OPEN",
            "physiological_validation": "OPEN"
        }
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=20)
    parser.add_argument("--points", type=int, default=64)
    parser.add_argument("--baseline", type=float, default=0.12)
    parser.add_argument("--fixation", type=float, default=4.0)
    parser.add_argument("--noise", type=float, default=0.0005)
    parser.add_argument("--kernel-strength", type=float, default=0.25)
    args = parser.parse_args()
    print(json.dumps(run_benchmark(args.seeds, args.points, args.baseline/2,
                                   args.fixation, args.noise,
                                   args.kernel_strength), indent=2))


if __name__ == "__main__":
    main()
