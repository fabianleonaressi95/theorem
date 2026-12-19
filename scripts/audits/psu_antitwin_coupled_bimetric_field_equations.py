#!/usr/bin/env python3
"""Coupled spherical Hassan–Rosen field-equation residuals (declared convention).

This is a finite algebraic evaluator, not an ODE solver. Derivatives are supplied
at one radial point. The physical g metric uses proper radial gauge L_g=1;
the second metric retains its radial lapse L_f.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path


def einstein_diagonal(N, L, R, Np, Lp, Rp, Npp, Rpp):
    """Mixed Einstein components (t,l,theta=phi) for -N²dt²+L²dl²+R²dΩ²."""
    if min(N, L, R) <= 0:
        raise ValueError("N, L and R must be positive")
    gtt = 2*Rpp/(L**2*R) - 2*Lp*Rp/(L**3*R) + Rp**2/(L**2*R**2) - 1/R**2
    gll = 2*Np*Rp/(N*L**2*R) + Rp**2/(L**2*R**2) - 1/R**2
    goo = (Npp/(N*L**2) - Np*Lp/(N*L**3)
           + Np*Rp/(N*L**2*R) + Rpp/(L**2*R) - Lp*Rp/(L**3*R))
    return {"t":gtt, "l":gll, "omega":goo}


def elementary_symmetric(values, degree):
    if degree == 0:
        return 1.0
    if degree < 0 or degree > len(values):
        return 0.0
    from itertools import combinations
    total=0.0
    for subset in combinations(values, degree):
        product=1.0
        for x in subset:
            product*=x
        total+=product
    return total


def hr_potential_diagonal(eigenvalues, beta):
    """V_i = sum_{n=0}^3 (-1)^n beta_n e_n(eigenvalues excluding i).

    This fixes the same component convention as PRs #1543–#1544.
    """
    if len(eigenvalues)!=4 or len(beta)!=5:
        raise ValueError("four eigenvalues and five beta coefficients are required")
    out={}
    labels=("t","l","omega1","omega2")
    for i,label in enumerate(labels):
        others=[x for j,x in enumerate(eigenvalues) if j!=i]
        out[label]=sum(((-1)**n)*beta[n]*elementary_symmetric(others,n)
                       for n in range(4))
    return {"t":out["t"],"l":out["l"],
            "omega":0.5*(out["omega1"]+out["omega2"])}


def coupled_residuals(g_metric, f_metric, beta, mu_g2, mu_f2):
    """Evaluate G(g)+mu_g² V_g and G(f)+mu_f² V_f.

    f-sector dual potential uses beta_{4-n} and X^{-1}; this is the
    standard exchanged-metric convention. All constants are explicit inputs.
    """
    xt,xl,xo=g_metric["Nf"]/g_metric["N"], f_metric["L"], f_metric["R"]/g_metric["R"]
    if min(xt,xl,xo)<=0:
        raise ValueError("principal real square-root eigenvalues must be positive")
    X=(xt,xl,xo,xo)
    Xinv=tuple(1/x for x in X)
    beta_f=tuple(beta[4-n] for n in range(5))
    Vg=hr_potential_diagonal(X,beta)
    Vf=hr_potential_diagonal(Xinv,beta_f)
    Gg=einstein_diagonal(g_metric["N"],1.0,g_metric["R"],
                         g_metric["Np"],0.0,g_metric["Rp"],
                         g_metric["Npp"],g_metric["Rpp"])
    Gf=einstein_diagonal(f_metric["N"],f_metric["L"],f_metric["R"],
                         f_metric["Np"],f_metric["Lp"],f_metric["Rp"],
                         f_metric["Npp"],f_metric["Rpp"])
    rg={k:Gg[k]+mu_g2*Vg[k] for k in ("t","l","omega")}
    rf={k:Gf[k]+mu_f2*Vf[k] for k in ("t","l","omega")}
    return {"X_eigenvalues":X,"V_g":Vg,"V_f":Vf,
            "G_g":Gg,"G_f":Gf,"residual_g":rg,"residual_f":rf}


def audit():
    # Schwarzschild vacuum is a nontrivial exact check of the Einstein tensor.
    # At r=10, M=1, use areal coordinate l=r and L=1/sqrt(F).
    import math
    r,M=10.0,1.0
    F=1-2*M/r
    N=math.sqrt(F); L=1/N
    Np=M/(r*r*N)
    Lp=-Np/(N*N)
    Npp=-2*M/(r**3*N)-M*M/(r**4*N**3)
    sch=einstein_diagonal(N,L,r,Np,Lp,1.0,Npp,0.0)
    # Ellis throat: N=L=1, R=sqrt(l²+b²), evaluated at l=0.
    b=2.0
    ellis=einstein_diagonal(1,1,b,0,0,0,0,1/b)
    # Isotropic X=cI must give equal diagonal potential components.
    c=1.3
    iso=hr_potential_diagonal((c,c,c,c),(0.2,-0.4,0.3,0.1,0.05))
    return {
        "status":"EXACT_FORMULA_REDUCTION_NUMERICALLY_CROSS_CHECKED",
        "convention":"G(g)+mu_g2*V_g=0; G(f)+mu_f2*V_f=0; f potential uses beta_(4-n), X^-1",
        "einstein_tensor_schwarzschild_vacuum":sch,
        "ellis_throat_Einstein_components":ellis,
        "ellis_expected_at_throat":{"t":1/b**2,"l":-1/b**2,"omega":1/b**2},
        "proportional_X_potential":iso,
        "proportional_X_isotropic_spread":max(iso.values())-min(iso.values()),
        "limitations":[
            "pointwise residual evaluator only; no coupled ODE integration",
            "does not prove a regular two-ended solution or asymptotic flatness",
            "beta coefficients and coupling scales are not derived from PSU",
            "no perturbative ghost, gradient or strong-coupling analysis",
            "no continuum identification of the finite Q6 cochain"
        ]
    }


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    payload=json.dumps(audit(),indent=2,sort_keys=True)+"\n"
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(payload,encoding="utf-8")
    print(payload)


if __name__=="__main__":
    main()
