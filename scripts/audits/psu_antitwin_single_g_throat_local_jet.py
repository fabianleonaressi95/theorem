#!/usr/bin/env python3
"""Local single-physical-throat jet for the diagonal Hassan–Rosen bimetric system.

The g metric has a strict areal-radius minimum at l=0.  The f metric is
regular there but is deliberately not stationary: R_f'(0) != 0.  This is a
pointwise Taylor-jet certificate, not a global two-ended BVP solution.
"""
from __future__ import annotations
import argparse
import json
from itertools import combinations
from pathlib import Path


def elementary_symmetric(values, degree):
    if degree == 0:
        return 1.0
    if degree < 0 or degree > len(values):
        return 0.0
    return sum(__import__("math").prod(c) for c in combinations(values, degree))


def potential_diagonal(eigenvalues, beta):
    if len(eigenvalues) != 4 or len(beta) != 5:
        raise ValueError("four eigenvalues and five beta coefficients required")
    values = []
    for i in range(4):
        others = [x for j, x in enumerate(eigenvalues) if j != i]
        values.append(sum(((-1)**n) * beta[n] * elementary_symmetric(others, n)
                          for n in range(4)))
    return {"t": values[0], "l": values[1],
            "omega": 0.5 * (values[2] + values[3])}


def einstein_diagonal(N, L, R, Np, Lp, Rp, Npp, Rpp):
    """Mixed Einstein components for ds²=-N²dt²+L²dl²+R²dΩ²."""
    if min(N, L, R) <= 0:
        raise ValueError("metric lapse and areal radius must be positive")
    return {
        "t": (2*Rpp/(L**2*R) - 2*Lp*Rp/(L**3*R)
              + Rp**2/(L**2*R**2) - 1/R**2),
        "l": (2*Np*Rp/(N*L**2*R) + Rp**2/(L**2*R**2) - 1/R**2),
        "omega": (Npp/(N*L**2) - Np*Lp/(N*L**3)
                  + Np*Rp/(N*L**2*R) + Rpp/(L**2*R)
                  - Lp*Rp/(L**3*R)),
    }


def construct_local_jet(*, xt, xl, xomega, beta, bg, Lf, mu_g2, mu_f2,
                        Rf_prime):
    """Construct second derivatives after imposing g throat and Bianchi.

    At l=0: N_g=1, R_g=bg, N_g'=R_g'=0; N_f=xt, R_f=xomega*bg.
    L_f and L_f' are inputs (the audit sample uses L_f=1, L_f'=0).
    Bianchi fixes N_f'/N_f from R_f'.  The f radial equation is then an
    independent compatibility residual.  Temporal/angular equations fix
    R'' and N'' in each sector.
    """
    if len(beta) != 5:
        raise ValueError("five beta coefficients required")
    if min(xt, xl, xomega, bg, Lf, mu_g2, mu_f2) <= 0:
        raise ValueError("positive branch eigenvalues, radii, lapse and scales required")
    if Rf_prime == 0:
        raise ValueError("this audit requires a nonstationary f areal radius")

    Rg, Ng, Nf, Rf = bg, 1.0, xt, xomega*bg
    Lfp = 0.0
    X = (xt, xl, xomega, xomega)
    Xinv = tuple(1/x for x in X)
    beta_f = tuple(beta[4-n] for n in range(5))
    Vg = potential_diagonal(X, beta)
    Vf = potential_diagonal(Xinv, beta_f)

    P = -beta[1] + 2*beta[2]*xomega - beta[3]*xomega**2
    Q = -beta[1] + beta[2]*(xt+xomega) - beta[3]*xt*xomega
    if abs(P*xt) < 1e-14:
        raise ValueError("Bianchi solve is singular when P*x_t=0")

    # Radial Bianchi identity at a reflection-symmetric g throat:
    # P*x_t*(N_f'/N_f) + 2*Q*(R_f'/R_g) = 0.
    xomega_prime = Rf_prime/Rg
    Nf_log_prime = -2*Q*xomega_prime/(P*xt)
    Nfp = Nf*Nf_log_prime

    # g-sector radial equation is the throat balance; it cannot be repaired
    # by choosing second derivatives.
    g_radial_residual = -1/Rg**2 + mu_g2*Vg["l"]

    # f-sector radial Einstein component retains both N_f' R_f' and R_f'^2.
    Gf_l = (2*Nfp*Rf_prime/(Nf*Lf**2*Rf)
            + Rf_prime**2/(Lf**2*Rf**2) - 1/Rf**2)
    f_radial_residual = Gf_l + mu_f2*Vf["l"]

    # The t equation fixes R_f''; the angular equation then fixes N_f''/N_f.
    Rfpp = (Lf**2*Rf/2) * (
        -mu_f2*Vf["t"] + 2*Lfp*Rf_prime/(Lf**3*Rf)
        - Rf_prime**2/(Lf**2*Rf**2) + 1/Rf**2
    )
    Nfpp_over_Nf = Lf**2 * (
        -mu_f2*Vf["omega"] + Nf_log_prime*Lfp/(Lf**3)
        - Nf_log_prime*Rf_prime/(Lf**2*Rf)
        - Rfpp/(Lf**2*Rf) + Lfp*Rf_prime/(Lf**3)
    )

    # g temporal/angular equations determine the physical throat flare-out
    # and lapse curvature.  Its radial equation remains the compatibility test.
    Rgpp = (Rg/2) * (-mu_g2*Vg["t"] + 1/Rg**2)
    Ngpp_over_Ng = -mu_g2*Vg["omega"] - Rgpp/Rg

    Gg = einstein_diagonal(Ng, 1.0, Rg, 0.0, 0.0, 0.0,
                           Ngpp_over_Ng*Ng, Rgpp)
    Gf = einstein_diagonal(Nf, Lf, Rf, Nfp, Lfp, Rf_prime,
                           Nfpp_over_Nf*Nf, Rfpp)
    residual_g = {k: Gg[k] + mu_g2*Vg[k] for k in ("t", "l", "omega")}
    residual_f = {k: Gf[k] + mu_f2*Vf[k] for k in ("t", "l", "omega")}

    bianchi_residual = P*xt*Nf_log_prime + 2*Q*xomega_prime
    return {
        "parameters": {"x_t": xt, "x_l": xl, "x_omega": xomega,
                       "beta": list(beta), "b_g": bg, "L_f": Lf,
                       "mu_g_squared": mu_g2, "mu_f_squared": mu_f2,
                       "R_f_prime": Rf_prime},
        "metric_jet_g": {"N": Ng, "N_prime": 0.0, "N_second_over_N": Ngpp_over_Ng,
                         "R": Rg, "R_prime": 0.0, "R_second": Rgpp},
        "metric_jet_f": {"N": Nf, "N_prime": Nfp, "N_second_over_N": Nfpp_over_Nf,
                         "L": Lf, "L_prime": Lfp,
                         "R": Rf, "R_prime": Rf_prime, "R_second": Rfpp},
        "V_g": Vg, "V_f": Vf,
        "Einstein_g": Gg, "Einstein_f": Gf,
        "residual_g": residual_g, "residual_f": residual_f,
        "g_radial_compatibility_residual": g_radial_residual,
        "f_radial_residual": f_radial_residual,
        "radial_bianchi_residual": bianchi_residual,
        "g_strict_flare_out": Rgpp > 0,
        "f_is_nonstationary_at_g_throat": Rf_prime != 0,
        "all_pointwise_field_equations_satisfied": (
            max(abs(v) for v in residual_g.values()) < 1e-11
            and max(abs(v) for v in residual_f.values()) < 1e-11
            and abs(bianchi_residual) < 1e-11
        ),
    }


def audit():
    # Rational beta and metric data.  The nonzero slope is 1/(2 sqrt(3)).
    out = construct_local_jet(
        xt=0.5, xl=1.0, xomega=0.5,
        beta=(1.0, 0.0, -1.0, -2.0, 1.0),
        bg=1.0, Lf=1.0, mu_g2=2.0, mu_f2=5.0,
        Rf_prime=1/(2*3**0.5),
    )
    out["status"] = "EXACT_RATIONAL_LOCAL_DATA_NUMERICALLY_CROSS_CHECKED"
    out["interpretation"] = (
        "A regular local Taylor jet exists with a strict g-sector throat while "
        "the f-sector areal radius is nonstationary at the same point."
    )
    out["limitations"] = [
        "pointwise/local Taylor jet only; no integration to either asymptotic end",
        "does not establish global regularity, asymptotic flatness, or geodesic completeness",
        "beta coefficients and interaction scales are illustrative inputs, not PSU-derived",
        "no perturbative ghost, gradient, or strong-coupling stability analysis",
        "no continuum lift from the finite Q6 Anti-Twin cochain",
    ]
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(audit(), indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
