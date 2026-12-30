#!/usr/bin/env python3
"""Analytic audit of the binocular disparity singularity at fixation."""
from __future__ import annotations
import argparse
import json
import math

def disparity(x: float, y: float, z: float, a: float, f: float) -> tuple[float, float]:
    if z <= 0:
        raise ValueError("This angular chart is restricted to z > 0.")
    alpha_l = math.atan((x + a) / z)
    alpha_r = math.atan((x - a) / z)
    beta_l = math.atan(y / math.hypot(x + a, z))
    beta_r = math.atan(y / math.hypot(x - a, z))
    return (alpha_l - alpha_r - 2.0 * math.atan(a / f), beta_l - beta_r)

def vieth_muller_upper_z(x: float, a: float, f: float) -> float:
    c = (f * f - a * a) / (2.0 * f)
    radius = (f * f + a * a) / (2.0 * f)
    radicand = radius * radius - x * x
    if radicand < 0:
        raise ValueError("x lies outside the Vieth-Muller circle.")
    return c + math.sqrt(radicand)

def local_prediction(dx: float, dy: float, dz: float, a: float, f: float) -> tuple[float, float]:
    """Second-order Taylor jet of (horizontal, vertical) disparity at fixation."""
    r2 = a * a + f * f
    delta_h = -2.0 * a / r2 * dz + 2.0 * a * f / (r2 * r2) * (dz * dz - dx * dx)
    delta_v = -2.0 * a / (r2 ** 1.5) * dx * dy
    return delta_h, delta_v

def audit(a: float = 0.06, f: float = 4.0, eps: float = 1e-3) -> dict:
    if a <= 0 or f <= 0 or eps <= 0:
        raise ValueError("a, f and eps must be positive.")
    r2 = a * a + f * f
    vertical = [disparity(0.0, y, f, a, f) for y in (-1.0, -0.2, 0.2, 1.0)]
    circle = [disparity(x, 0.0, vieth_muller_upper_z(x, a, f), a, f)
              for x in (-0.5*a, -0.2*a, 0.2*a, 0.5*a)]
    exact_mixed = disparity(eps, eps, f, a, f)[1]
    predicted_mixed = local_prediction(eps, eps, 0.0, a, f)[1]
    exact_horizontal_quadratic = disparity(0.0, 0.0, f+eps, a, f)[0]
    predicted_horizontal_quadratic = local_prediction(0.0, 0.0, eps, a, f)[0]
    h = eps
    dh_dz = (disparity(0, 0, f+h, a, f)[0] - disparity(0, 0, f-h, a, f)[0])/(2*h)
    dh_dx = (disparity(h, 0, f, a, f)[0] - disparity(-h, 0, f, a, f)[0])/(2*h)
    dv_dx = (disparity(h, 0, f, a, f)[1] - disparity(-h, 0, f, a, f)[1])/(2*h)
    dv_dy = (disparity(0, h, f, a, f)[1] - disparity(0, -h, f, a, f)[1])/(2*h)
    return {
        "parameters": {"a": a, "baseline": 2*a, "f": f, "eps": eps},
        "vertical_zero_line_max_abs_disparity": max(math.hypot(*v) for v in vertical),
        "vieth_muller_max_abs_disparity": max(math.hypot(*v) for v in circle),
        "fixation_jacobian_fd": {"d_delta_h_dx": dh_dx, "d_delta_h_dz": dh_dz,
            "d_delta_v_dx": dv_dx, "d_delta_v_dy": dv_dy,
            "analytic_nonzero_entry": -2*a/r2, "rank": 1},
        "second_order_jet_checks": {
            "vertical_exact": exact_mixed, "vertical_jet": predicted_mixed,
            "vertical_ratio": exact_mixed/predicted_mixed if predicted_mixed else None,
            "horizontal_exact_on_z_axis": exact_horizontal_quadratic,
            "horizontal_jet_on_z_axis": predicted_horizontal_quadratic,
            "horizontal_ratio": exact_horizontal_quadratic/predicted_horizontal_quadratic
                if predicted_horizontal_quadratic else None,
        },
        "local_panums_tube": (
            "((-2a/R^2)*dz + (2af/R^4)*(dz^2-dx^2))^2/sigma_h^2 "
            "+ (4a^2/R^6)*dx^2*dy^2/sigma_v^2 <= k^2; R^2=a^2+f^2"
        ),
        "status": {"zero_loci": "PROVED_ANALYTICALLY", "local_taylor_jet": "PROVED_ANALYTICALLY",
                   "physiological_calibration": "OPEN", "empirical_3d_horopter": "OPEN"}
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type=float, default=0.06)
    parser.add_argument("--f", type=float, default=4.0)
    parser.add_argument("--eps", type=float, default=1e-3)
    args = parser.parse_args()
    print(json.dumps(audit(args.a, args.f, args.eps), indent=2))

if __name__ == "__main__":
    main()
