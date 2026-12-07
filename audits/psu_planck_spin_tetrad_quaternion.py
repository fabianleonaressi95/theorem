"""Algebraic checks for the PSU Kerr-like ZAMO coframe.

This verifies the orthonormal frame and ZAMO kinematics, not the Einstein tensor
or a microscopic spin/torsion model.
"""
from __future__ import annotations

import math


def coframe(ell: float, chi: float, r0: float, a: float, omega: float):
    if r0 <= 0 or abs(a) >= r0 or not (-1.0 < chi < 1.0):
        raise ValueError("Require r0>0, |a|<r0, and -1<chi<1")
    r2 = ell * ell + r0 * r0 - a * a
    sigma = ell * ell + r0 * r0 - a * a * (1.0 - chi * chi)
    A = sigma / r2
    B = sigma / (1.0 - chi * chi)
    C = (1.0 - chi * chi) * (ell * ell + r0 * r0)
    if min(A, B, C) <= 0:
        raise ValueError("The chosen point is outside the regular tetrad domain")
    sA, sB, sC = math.sqrt(A), math.sqrt(B), math.sqrt(C)
    # Rows are orthonormal coframe components; columns are (t, ell, chi, phi).
    e = (
        (1.0, 0.0, 0.0, 0.0),
        (0.0, sA, 0.0, 0.0),
        (0.0, 0.0, sB, 0.0),
        (-sC * omega, 0.0, 0.0, sC),
    )
    # Dual frame vectors in coordinate components.
    E = (
        (1.0, 0.0, 0.0, omega),
        (0.0, 1.0 / sA, 0.0, 0.0),
        (0.0, 0.0, 1.0 / sB, 0.0),
        (0.0, 0.0, 0.0, 1.0 / sC),
    )
    return {"A": A, "B": B, "C": C, "coframe": e, "frame": E}


def metric_from_coframe(e):
    eta = (-1.0, 1.0, 1.0, 1.0)
    return tuple(
        tuple(sum(eta[a] * e[a][mu] * e[a][nu] for a in range(4))
              for nu in range(4))
        for mu in range(4)
    )


def dot_metric(g, x, y):
    return sum(x[mu] * g[mu][nu] * y[nu]
               for mu in range(4) for nu in range(4))


def audit():
    samples = [
        (-2.3, -0.7, 1.8, 0.4, 0.13),
        (-0.2, 0.1, 1.8, 0.4, 0.13),
        (0.0, 0.6, 1.8, 0.4, 0.13),
        (1.4, -0.3, 1.8, 0.4, 0.13),
        (3.1, 0.8, 1.8, 0.4, 0.13),
    ]
    max_norm_error = 0.0
    max_orthogonality_error = 0.0
    max_duality_error = 0.0
    for ell, chi, r0, a, omega in samples:
        data = coframe(ell, chi, r0, a, omega)
        g = metric_from_coframe(data["coframe"])
        u = (1.0, 0.0, 0.0, omega)
        e_phi = data["frame"][3]
        max_norm_error = max(max_norm_error, abs(dot_metric(g, u, u) + 1.0))
        max_orthogonality_error = max(
            max_orthogonality_error, abs(dot_metric(g, u, e_phi))
        )
        # coframe_a(E_b)=delta_ab
        for aa in range(4):
            for bb in range(4):
                val = sum(data["coframe"][aa][mu] * data["frame"][bb][mu]
                          for mu in range(4))
                max_duality_error = max(
                    max_duality_error, abs(val - (1.0 if aa == bb else 0.0))
                )
    return {
        "sample_points": len(samples),
        "max_zamo_unit_norm_abs_error": max_norm_error,
        "max_zamo_azimuthal_orthogonality_abs_error": max_orthogonality_error,
        "max_coframe_dual_frame_abs_error": max_duality_error,
        "status": "PASS" if max(max_norm_error, max_orthogonality_error,
                                max_duality_error) < 1e-12 else "FAIL",
        "epistemic_status": "ALGEBRAIC_TETRAD_KINEMATICS_AUDIT",
        "not_established": [
            "full Levi-Civita spin connection coefficients",
            "independent Einstein tensor and ZAMO stress components",
            "nonzero torsion or intrinsic PSU spin current",
            "Planck-scale quantum dynamics",
            "continuum-to-Q6 or quaternion-to-Q6 map",
        ],
    }


if __name__ == "__main__":
    import json
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    assert result["status"] == "PASS"
