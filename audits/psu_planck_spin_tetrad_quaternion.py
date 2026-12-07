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


def effective_source(ell: float, chi: float, r0: float, a: float, J: float):
    """Return the published Kerr-like ZAMO source projections multiplied by 8*pi.

    The formulas are Eqs. (57)-(58) of Sukaiti, Batic & Dutykh (2026),
    rewritten with r^2=ell^2+r0^2-a^2 and K=ell^2+r0^2.
    """
    if r0 <= 0 or abs(a) >= r0 or not (-1.0 < chi < 1.0):
        raise ValueError("Require r0>0, |a|<r0, and -1<chi<1")
    q = 1.0 - chi * chi
    r2 = ell * ell + r0 * r0 - a * a
    K = ell * ell + r0 * r0
    sigma = ell * ell + r0 * r0 - a * a * q
    W = 9.0 * q * J * J / (K * K * sigma)
    Nrho = (
        -(r2 ** 3)
        - a * a * q * (r2 ** 2)
        + (a ** 4) * (4.0 * chi * chi - 1.0) * r2
        + (a ** 6) * chi * chi * (1.0 + chi * chi)
    )
    rho8 = r0 * r0 * Nrho / (K * K * sigma ** 3) - W
    pr8 = -(r2 * r0 * r0) / (K * sigma * sigma) + W
    pchi8 = r0 * r0 * (r2 * r2 - a ** 4 * chi * chi) / (K * K * sigma * sigma) - W
    pphi8 = r0 * r0 * (r2 - a * a * chi * chi) / (sigma ** 3) - 3.0 * W
    return {
        "rho8pi": rho8,
        "pr8pi": pr8,
        "pchi8pi": pchi8,
        "pphi8pi": pphi8,
        "W": W,
        "r2": r2,
        "K": K,
        "Sigma": sigma,
    }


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
    # Published effective-source projections: throat finiteness, sheet parity,
    # J-sign parity, and the equatorial radial NEC identity.
    r0, a, J, chi = 1.8, 0.4, 0.23, 0.0
    throat = effective_source(0.0, chi, r0, a, J)
    mirror = effective_source(0.7, chi, r0, a, J)
    mirror_sheet = effective_source(-0.7, chi, r0, a, J)
    reversed_J = effective_source(0.7, chi, r0, a, -J)
    source_keys = ("rho8pi", "pr8pi", "pchi8pi", "pphi8pi")
    sheet_parity_error = max(abs(mirror[k] - mirror_sheet[k]) for k in source_keys)
    J_parity_error = max(abs(mirror[k] - reversed_J[k]) for k in source_keys)
    ahat = a / r0
    Jhat = J / (r0 * r0)
    nec8 = throat["rho8pi"] + throat["pr8pi"]
    nec8_exact = -(ahat**4 - 2.0 * ahat**2 + 2.0) / (
        r0**2 * (1.0 - ahat**2)**2
    )
    rho8_exact = -(ahat**4 - ahat**2 + 1.0
                   + 9.0 * Jhat**2 * (1.0 - ahat**2)) / (
                       r0**2 * (1.0 - ahat**2)**2
                   )
    source_finite = all(math.isfinite(throat[k]) for k in source_keys + ("W",))
    return {
        "sample_points": len(samples),
        "max_zamo_unit_norm_abs_error": max_norm_error,
        "max_zamo_azimuthal_orthogonality_abs_error": max_orthogonality_error,
        "max_coframe_dual_frame_abs_error": max_duality_error,
        "source_throat_finite": source_finite,
        "source_sheet_parity_max_abs_error": sheet_parity_error,
        "source_J_sign_parity_max_abs_error": J_parity_error,
        "equatorial_throat_radial_NEC_8pi": nec8,
        "equatorial_throat_radial_NEC_formula_8pi": nec8_exact,
        "equatorial_throat_density_8pi": throat["rho8pi"],
        "equatorial_throat_density_formula_8pi": rho8_exact,
        "radial_NEC_strictly_negative": nec8 < 0.0,
        "status": "PASS" if max(max_norm_error, max_orthogonality_error,
                                max_duality_error, sheet_parity_error,
                                J_parity_error, abs(nec8-nec8_exact),
                                abs(throat["rho8pi"]-rho8_exact)) < 1e-12
                  and source_finite and nec8 < 0.0 else "FAIL",
        "epistemic_status": "ALGEBRAIC_TETRAD_AND_PUBLISHED_SOURCE_FORMULA_AUDIT",
        "not_established": [
            "independent symbolic recomputation of the full Einstein tensor",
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
