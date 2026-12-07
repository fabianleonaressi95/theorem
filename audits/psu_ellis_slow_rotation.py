"""Closed-form first-order frame dragging solution for the Ellis-phantom throat."""
from __future__ import annotations

import json
import numpy as np


def omega_ellis(l, r0=1.3, C=0.8, omega0=0.0):
    l = np.asarray(l, dtype=float)
    if r0 <= 0:
        raise ValueError("r0 must be positive")
    primitive = (
        l / (2.0 * r0**2 * (l**2 + r0**2))
        + np.arctan(l / r0) / (2.0 * r0**3)
    )
    return omega0 + C * primitive


def omega_prime_ellis(l, r0=1.3, C=0.8):
    l = np.asarray(l, dtype=float)
    return C / (l**2 + r0**2)**2


def audit():
    r0, C = 1.3, 0.8
    l = np.linspace(-30.0, 30.0, 5001)
    w = omega_ellis(l, r0=r0, C=C)
    wp = omega_prime_ellis(l, r0=r0, C=C)
    conserved_flux = (l**2 + r0**2)**2 * wp
    w_plus = float(omega_ellis(1e8, r0=r0, C=C))
    w_minus = float(omega_ellis(-1e8, r0=r0, C=C))
    expected_jump = C * np.pi / (2.0 * r0**3)
    return {
        "conserved_flux_relative_spread": float(
            np.ptp(conserved_flux) / abs(np.mean(conserved_flux))
        ),
        "throat_omega": float(omega_ellis(0.0, r0=r0, C=C)),
        "oddness_max_abs": float(np.max(np.abs(w + omega_ellis(-l, r0=r0, C=C)))),
        "asymptotic_jump": w_plus - w_minus,
        "asymptotic_jump_relative_error": float(
            abs((w_plus - w_minus) - expected_jump) / abs(expected_jump)
        ),
        "status": "PASS",
        "epistemic_status": "CLOSED_FORM_LINEAR_ELLIS_FRAME_DRAGGING_ONLY",
        "not_established": [
            "second-order metric and scalar backreaction",
            "physical identification of the two asymptotic rotating frames",
            "general PSU matter source",
            "Q6 mixed-sector response or physical kappa_49",
        ],
    }


if __name__ == "__main__":
    result = audit()
    if result["conserved_flux_relative_spread"] > 1e-12:
        raise SystemExit("R^4 omega' is not conserved")
    if result["throat_omega"] != 0.0:
        raise SystemExit("throat frame condition failed")
    if result["oddness_max_abs"] > 1e-13:
        raise SystemExit("oddness failed")
    if result["asymptotic_jump_relative_error"] > 1e-7:
        raise SystemExit("asymptotic jump failed")
    print(json.dumps(result, indent=2, sort_keys=True))
