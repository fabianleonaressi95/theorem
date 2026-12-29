#!/usr/bin/env python3
"""Compare disparity-only and common-plus-differential binocular coordinates."""
from __future__ import annotations
import argparse
import json
import math


def angular_coordinates(x: float, y: float, z: float, a: float):
    if z <= 0 or a <= 0:
        raise ValueError("Require z > 0 and a > 0.")
    alpha_l = math.atan2(x + a, z)
    alpha_r = math.atan2(x - a, z)
    beta_l = math.atan2(y, math.hypot(x + a, z))
    beta_r = math.atan2(y, math.hypot(x - a, z))
    return alpha_l, beta_l, alpha_r, beta_r


def binocular_split(x: float, y: float, z: float, a: float, f: float):
    al, bl, ar, br = angular_coordinates(x, y, z, a)
    fixation = math.atan(a / f)
    delta_h = al - ar - 2.0 * fixation
    delta_v = bl - br
    gamma_h = 0.5 * (al + ar)
    gamma_v = 0.5 * (bl + br)
    return delta_h, delta_v, gamma_h, gamma_v


def analytic_fixation_jacobians(a: float, f: float):
    r2 = a*a + f*f
    # Rows: delta_h, delta_v, gamma_h, gamma_v; columns: x,y,z.
    disparity = (
        (0.0, 0.0, -2.0*a/r2),
        (0.0, 0.0, 0.0),
    )
    full = (
        (0.0, 0.0, -2.0*a/r2),
        (0.0, 0.0, 0.0),
        (f/r2, 0.0, 0.0),
        (0.0, 1.0/math.sqrt(r2), 0.0),
    )
    return disparity, full


def audit(a: float = 0.06, f: float = 4.0, eps: float = 1e-5):
    if a <= 0 or f <= 0 or eps <= 0:
        raise ValueError("a, f and eps must be positive.")
    jd, jf = analytic_fixation_jacobians(a, f)
    r2 = a*a + f*f
    singular_values = sorted((f/r2, 1.0/math.sqrt(r2), 2.0*a/r2), reverse=True)
    # Columns of J_full are mutually orthogonal in this symmetric model.
    condition = singular_values[0] / singular_values[-1]
    samples = [(-0.02, 0.01, 3.8), (0.0, 0.0, f), (0.03, -0.02, 4.4)]
    reconstruction_errors = []
    for x, y, z in samples:
        dh, dv, gh, gv = binocular_split(x, y, z, a, f)
        theta = math.atan(a/f)
        al_rec = gh + 0.5*(dh + 2*theta)
        ar_rec = gh - 0.5*(dh + 2*theta)
        bl_rec = gv + 0.5*dv
        br_rec = gv - 0.5*dv
        al, bl, ar, br = angular_coordinates(x, y, z, a)
        reconstruction_errors.append(max(abs(al-al_rec), abs(ar-ar_rec),
                                         abs(bl-bl_rec), abs(br-br_rec)))
    return {
        "parameters": {"a": a, "baseline": 2*a, "fixation_depth": f, "eps": eps},
        "analytic_jacobians": {"disparity_2x3": jd, "full_split_4x3": jf},
        "ranks": {"disparity_only": 1, "full_split": 3},
        "full_split_singular_values": singular_values,
        "full_split_condition_number": condition,
        "angular_coordinate_reconstruction_max_error": max(reconstruction_errors),
        "interpretation": {
            "disparity_only": "rank-deficient at fixation; common angular coordinates discarded",
            "full_split": "locally full rank; not necessarily well-conditioned",
            "information": "the common/differential split is invertible and adds no new measurements",
            "citti_sarti": "a cortical kernel may regularize association but cannot create missing geometric measurements"
        },
        "status": {
            "jacobian_ranks": "PROVED_ANALYTICALLY",
            "coordinate_split_invertibility": "PROVED_ANALYTICALLY",
            "conditioning": "EXACT_FOR_THIS_LINEARIZATION",
            "physiological_validation": "OPEN",
            "cortical_kernel_benefit": "OPEN"
        }
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type=float, default=0.06)
    parser.add_argument("--f", type=float, default=4.0)
    parser.add_argument("--eps", type=float, default=1e-5)
    args = parser.parse_args()
    print(json.dumps(audit(args.a, args.f, args.eps), indent=2))


if __name__ == "__main__":
    main()
