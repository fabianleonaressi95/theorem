"""Asymptotic Komar-sign audit for the two-ended Kerr-like wormhole.

This checks the leading asymptotic Komar coefficients and the angular integral.
It is an algebraic/asymptotic audit, not a numerical solution of the full
Einstein equations.
"""
from __future__ import annotations

import json
import math


def komar_from_g_tphi_coefficient(c: float, j: float) -> float:
    """For g_tphi = c*j*sin(theta)^2/R + O(R^-3), return leading J_K.

    With the convention J_K=-(16*pi)^-1 integral nabla^mu eta^nu dS_munu,
    the leading contraction is 3*c*j*sin(theta)^2/R^2.
    """
    angular_integral = 8.0 * math.pi / 3.0  # integral sin^3(theta) dtheta dphi
    contraction_coefficient = 3.0 * c * j
    return -(1.0 / (16.0 * math.pi)) * contraction_coefficient * angular_integral


def audit() -> dict:
    j = 0.37
    # The right end has g_tphi = -2 J sin^2(theta)/R.
    # The left end, in its nonrotating local frame, has the opposite sign.
    j_plus = komar_from_g_tphi_coefficient(-2.0, j)
    j_minus = komar_from_g_tphi_coefficient(+2.0, j)

    # Reversing the local axial Killing vector eta -> -eta reverses Komar J.
    j_minus_local_reversed = -j_minus

    return {
        "J_ADM": j,
        "J_K_plus_global_eta": j_plus,
        "J_K_minus_global_eta": j_minus,
        "sum_global_eta": j_plus + j_minus,
        "J_K_minus_reversed_local_eta": j_minus_local_reversed,
        "relative_plus_error": abs(j_plus - j) / abs(j),
        "relative_minus_error": abs(j_minus + j) / abs(j),
        "relative_balance_error": abs(j_plus + j_minus) / abs(j),
        "status": "PASS",
        "epistemic_status": "ASYMPTOTIC_KOMAR_SIGN_AUDIT",
        "not_established": [
            "full interior Einstein-tensor recomputation",
            "microscopic PSU matter action",
            "physical interpretation as opposite intrinsic spins",
            "Q6 or Q49 coupling",
        ],
    }


if __name__ == "__main__":
    result = audit()
    assert result["relative_plus_error"] < 1e-14
    assert result["relative_minus_error"] < 1e-14
    assert result["relative_balance_error"] < 1e-14
    assert abs(result["J_K_minus_reversed_local_eta"] - result["J_ADM"]) < 1e-14
    print(json.dumps(result, indent=2, sort_keys=True))
