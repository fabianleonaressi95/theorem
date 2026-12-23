#!/usr/bin/env python3
"""Reproducible Euclidean audit: binocular triangle vs. classical vesica."""
from __future__ import annotations
import json
import math
from pathlib import Path

BASELINE_M = 0.065
VESICA_RADIUS_M = BASELINE_M
DEPTHS_M = (0.5, 1.0, 2.0)
ECCENTRICITIES_M = (0.0, 0.05, 0.10, 0.20)
TOL = 1e-12

def row(x: float, z: float) -> dict:
    b = BASELINE_M
    r_l = math.hypot(x + b / 2, z)
    r_r = math.hypot(x - b / 2, z)
    alpha_l = math.atan2(x + b / 2, z)
    alpha_r = math.atan2(x - b / 2, z)
    u_l, u_r = math.tan(alpha_l), math.tan(alpha_r)
    disparity = u_l - u_r
    z_hat = b / disparity
    x_hat = z_hat * (u_l + u_r) / 2
    cos_gamma = (r_l*r_l + r_r*r_r - b*b) / (2*r_l*r_r)
    sin_gamma = b*z / (r_l*r_r)
    return {
        "X_m": x, "Z_m": z, "rL_m": r_l, "rR_m": r_r,
        "radius_difference_m": r_l-r_r,
        "alphaL_rad": alpha_l, "alphaR_rad": alpha_r,
        "normalized_disparity_f1": disparity,
        "X_reconstructed_m": x_hat, "Z_reconstructed_m": z_hat,
        "triangle_cos_gamma": cos_gamma, "triangle_sin_gamma": sin_gamma,
        "reconstruction_max_abs_error_m": max(abs(x_hat-x), abs(z_hat-z))
    }

def main() -> None:
    b, r = BASELINE_M, VESICA_RADIUS_M
    if not (0 < b <= 2*r):
        raise ValueError("Equal-circle intersection requires 0 < B <= 2R")
    half_chord = math.sqrt(r*r-(b/2)**2)
    lens_area = 2*r*r*math.acos(b/(2*r)) - (b/2)*math.sqrt(4*r*r-b*b)
    rows = [row(x, z) for z in DEPTHS_M for x in ECCENTRICITIES_M]
    assert all(v["reconstruction_max_abs_error_m"] < TOL for v in rows)
    classical = math.isclose(b, r, rel_tol=0.0, abs_tol=TOL)
    if classical:
        assert math.isclose(half_chord, math.sqrt(3)*r/2, rel_tol=0.0, abs_tol=TOL)
    out = {
        "audit": "Q6 triangle-vesica continuous-geometry bridge",
        "status": {
            "triangle_and_pinhole_identities": "EXACT_CERTIFICATE",
            "classical_vesica_geometry": "EXACT_CERTIFICATE",
            "numerical_sweep": "NUMERIC",
            "vesica_as_physiological_eye_model": "OPEN",
            "Q6_zone_quantization_and_sector_occupancy": "OPEN",
            "physical_dynamics_or_predictive_gain": "OPEN"
        },
        "conventions": {
            "eye_centres": "E_L=(-B/2,0), E_R=(+B/2,0)",
            "target": "P=(X,Z), Z>0",
            "camera": "parallel pinhole axes, normalized focal length f=1",
            "disparity": "d=u_L-u_R=B/Z",
            "warning": "The vesica is a special equal-circle construction, not an automatic model of binocular physiology."
        },
        "vesica": {
            "baseline_m": b, "circle_radius_m": r, "B_over_R": b/r,
            "intersection_condition": "0 < B <= 2R",
            "half_chord_m": half_chord, "lens_area_m2": lens_area,
            "classical_B_equals_R": classical,
            "classical_half_chord_formula": "sqrt(3)*R/2",
            "classical_lens_area_formula": "(2*pi/3 - sqrt(3)/2)*R^2"
        },
        "triangle_sweep": rows
    }
    path = Path(__file__).resolve().parents[1] / "audits" / "Q6_TRIANGLE_VESICA_GEOMETRY.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
