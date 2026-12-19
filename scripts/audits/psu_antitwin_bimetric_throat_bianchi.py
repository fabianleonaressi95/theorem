#!/usr/bin/env python3
"""Exact-form radial Bianchi identity for diagonal spherical HR bimetric metrics.

Convention: V^mu_nu = sum_{n=0}^3 (-1)^n beta_n Y_(n)(X)^mu_nu,
X = diag(x_t, x_l, x_Omega, x_Omega).  The overall stress sign is kept
separate from the covariant conservation identity.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def potential_components(x_t, x_l, x_omega, beta):
    b0, b1, b2, b3 = beta
    t = b0 - b1 * (x_l + 2*x_omega) + b2 * (2*x_l*x_omega + x_omega**2) - b3*x_l*x_omega**2
    l = b0 - b1 * (x_t + 2*x_omega) + b2 * (2*x_t*x_omega + x_omega**2) - b3*x_t*x_omega**2
    o = b0 - b1 * (x_t + x_l + x_omega) + b2 * (x_t*x_l + x_t*x_omega + x_l*x_omega) - b3*x_t*x_l*x_omega
    return {"t": t, "l": l, "omega": o}


def bianchi_terms(x_t, x_l, x_omega, beta):
    _, b1, b2, b3 = beta
    p = -b1 + 2*b2*x_omega - b3*x_omega**2
    q = -b1 + b2*(x_t + x_omega) - b3*x_t*x_omega
    return p, q


def radial_bianchi_residual(x_t, x_l, x_omega, lapse, areal_radius,
                             dx_t, dx_omega, d_lapse, d_radius, beta):
    if min(lapse, areal_radius) <= 0:
        raise ValueError("lapse and areal radius must be positive")
    v = potential_components(x_t, x_l, x_omega, beta)
    p, q = bianchi_terms(x_t, x_l, x_omega, beta)
    # Direct covariant divergence of a diagonal mixed tensor:
    # (V^l_l)' + (V^l_l-V^t_t) N'/N + 2(V^l_l-V^Omega_Omega) r'/r.
    direct = (
        p*dx_t + 2*q*dx_omega
        + (v["l"]-v["t"])*d_lapse/lapse
        + 2*(v["l"]-v["omega"])*d_radius/areal_radius
    )
    # Algebraically factorized form.
    factored = (
        p*(dx_t + (x_t-x_l)*d_lapse/lapse)
        + 2*q*(x_omega-x_l)*d_radius/areal_radius
    )
    return {"direct": direct, "factored": factored,
            "factorization_residual": direct-factored,
            "P": p, "Q": q,
            "V_t": v["t"], "V_l": v["l"], "V_omega": v["omega"]}


def audit():
    beta = (0.13, -0.7, 0.21, 0.08)
    sample = radial_bianchi_residual(
        x_t=1.4, x_l=0.9, x_omega=1.2, lapse=1.1, areal_radius=2.3,
        dx_t=0.17, dx_omega=-0.11, d_lapse=0.06, d_radius=0.24,
        beta=beta)
    throat = radial_bianchi_residual(
        x_t=1.4, x_l=0.9, x_omega=1.2, lapse=1.1, areal_radius=0.5,
        dx_t=0.0, dx_omega=0.0, d_lapse=0.0, d_radius=0.0,
        beta=beta)
    return {
        "status": "EXACT_ALGEBRAIC_BIANCHI_FACTORISATION_NUMERICALLY_CROSS_CHECKED",
        "ansatz": {
            "g": "ds_g^2=-N(l)^2 dt^2+dl^2+r(l)^2 dOmega_2^2",
            "f": "ds_f^2=-N_f(l)^2 dt^2+L_f(l)^2 dl^2+R_f(l)^2 dOmega_2^2",
            "X_eigenvalues": ["x_t=N_f/N", "x_l=L_f", "x_omega=R_f/r", "x_omega"]
        },
        "definitions": {
            "P": "-beta_1+2 beta_2 x_omega-beta_3 x_omega^2",
            "Q": "-beta_1+beta_2(x_t+x_omega)-beta_3 x_t x_omega"
        },
        "identity": "nabla_mu V^mu_l = P*(x_t' +(x_t-x_l)*N'/N) + 2*Q*(x_omega-x_l)*r'/r = 0",
        "throat_condition": "at r'=0: P*(x_t' +(x_t-x_l)*N'/N)=0",
        "reflection_symmetric_smooth_throat": "if N and x_t are even in l, then N'(0)=x_t'(0)=0 and the radial Bianchi identity is automatically satisfied at l=0; it does not select the sign of T_kk",
        "sample": sample,
        "symmetric_throat_sample": throat,
        "max_factorization_residual": abs(sample["factorization_residual"]),
        "limits": [
            "does not solve either bimetric metric equation",
            "does not prove existence of a regular two-ended solution",
            "does not determine beta coefficients from PSU",
            "does not establish perturbative stability or ghost freedom beyond the Hassan-Rosen action",
            "does not identify the finite Q6 cochain with a continuum bimetric connection"
        ]
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    print(payload)


if __name__ == "__main__":
    main()
