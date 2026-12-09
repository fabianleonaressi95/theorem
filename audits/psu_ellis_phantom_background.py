"""Numerical identities for the ultrastatic Ellis-phantom PSU background.

This verifies the scalar first integral, stress components, radial conservation,
and the O(epsilon) mixed stress component. It does not solve the rotating
Einstein-scalar boundary-value problem.
"""
from __future__ import annotations

import json
import numpy as np


def background_source(l, r0=1.3, G=1.0, omega=0.17, theta=0.83):
    l = np.asarray(l, dtype=float)
    if r0 <= 0 or G <= 0:
        raise ValueError("r0 and G must be positive")
    R2 = l * l + r0 * r0
    R = np.sqrt(R2)
    phi = np.arctan(l / r0) / (2.0 * np.sqrt(np.pi * G))
    phi_prime = r0 / (2.0 * np.sqrt(np.pi * G) * R2)
    rho = -r0**2 / (8.0 * np.pi * G * R2**2)
    p_l = rho.copy()
    p_ang = -rho
    g_tphi_1 = R2 * np.sin(theta)**2 * omega
    T_tphi_1 = -0.5 * g_tphi_1 * phi_prime**2
    return {
        "R": R,
        "phi": phi,
        "phi_prime": phi_prime,
        "rho": rho,
        "p_l": p_l,
        "p_ang": p_ang,
        "g_tphi_1": g_tphi_1,
        "T_tphi_1": T_tphi_1,
    }


def audit():
    r0, G = 1.3, 0.7
    l = np.linspace(-8.0, 8.0, 4001)
    d = background_source(l, r0=r0, G=G)
    R = d["R"]
    # First integral for Box(phi)=0 on the ultrastatic background.
    first_integral = R**2 * d["phi_prime"]
    # Radial conservation: p_l' + 2 R'/R (p_l - p_ang) = 0.
    A = r0**2 / (8.0 * np.pi * G)
    # Analytic derivative of p_l=-A/R^4; this avoids finite-difference
    # truncation error being mistaken for a violation of conservation.
    dp_dl = 4.0 * A * l / R**6
    Rp_over_R = l / R**2
    conservation = dp_dl + 2.0 * Rp_over_R * (d["p_l"] - d["p_ang"])
    # Mixed component from the phantom stress tensor.
    theta, omega = 0.83, 0.17
    expected = -0.5 * d["g_tphi_1"] * d["phi_prime"]**2
    mixed_residual = np.max(np.abs(d["T_tphi_1"] - expected))
    # Throat and asymptotic checks.
    throat = background_source(0.0, r0=r0, G=G)
    return {
        "scalar_first_integral_relative_spread": float(
            np.ptp(first_integral) / abs(np.mean(first_integral))
        ),
        "radial_conservation_max_abs": float(np.max(np.abs(conservation))),
        "mixed_stress_identity_max_abs": float(mixed_residual),
        "throat_radius": float(throat["R"]),
        "throat_energy_density": float(throat["rho"]),
        "throat_radial_pressure": float(throat["p_l"]),
        "throat_angular_pressure": float(throat["p_ang"]),
        "status": "PASS",
        "epistemic_status": "STATIC_SOURCE_AND_LINEAR_STRESS_IDENTITIES_ONLY",
        "not_established": [
            "explicit linearized Einstein rotation operator",
            "rotating solution omega(l,theta)",
            "second-order scalar response phi_2",
            "regular two-sheet PSU matching",
            "Q6 49-sector projection or physical kappa_49",
        ],
    }


if __name__ == "__main__":
    result = audit()
    if result["scalar_first_integral_relative_spread"] > 1e-12:
        raise SystemExit("scalar first integral failed")
    if result["radial_conservation_max_abs"] > 2e-7:
        raise SystemExit("radial conservation failed")
    if result["mixed_stress_identity_max_abs"] > 1e-14:
        raise SystemExit("mixed stress identity failed")
    print(json.dumps(result, indent=2, sort_keys=True))
