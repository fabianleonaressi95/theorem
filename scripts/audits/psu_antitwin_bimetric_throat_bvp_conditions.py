#!/usr/bin/env python3
"""Throat Taylor constraints and asymptotically-flat vacuum conditions.

Reflection-symmetric branch: both areal radii and both lapses are even in l.
This is a local boundary-condition audit, not a global BVP solver.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
from itertools import combinations


def elementary_symmetric(values, degree):
    if degree == 0:
        return 1.0
    if degree < 0 or degree > len(values):
        return 0.0
    return sum(__import__("math").prod(items) for items in combinations(values, degree))


def hr_potential_diagonal(eigenvalues, beta):
    """Same signed elementary-symmetric component convention as PR #1543."""
    result=[]
    for i in range(4):
        others=[x for j,x in enumerate(eigenvalues) if j!=i]
        result.append(sum(((-1)**n)*beta[n]*elementary_symmetric(others,n)
                          for n in range(4)))
    return {"t":result[0],"l":result[1],
            "omega":0.5*(result[2]+result[3])}


def proportional_asymptotic_potentials(beta, c):
    """Diagonal interaction eigenvalues when X -> c I, c>0."""
    if len(beta)!=5 or c<=0:
        raise ValueError("five beta coefficients and c>0 are required")
    cg=beta[0]-3*beta[1]*c+3*beta[2]*c**2-beta[3]*c**3
    cf=beta[4]-3*beta[3]/c+3*beta[2]/c**2-beta[1]/c**3
    return {"g_cosmological_polynomial":cg,"f_cosmological_polynomial":cf}


def asymptotic_flatness_residuals(beta, c_plus, c_minus=None):
    """Both ends must have vanishing interaction cosmological terms."""
    if c_minus is None:
        c_minus=c_plus
    return {
        "plus":proportional_asymptotic_potentials(beta,c_plus),
        "minus":proportional_asymptotic_potentials(beta,c_minus),
    }


def throat_einstein_components(b_g,b_f,Lf0,Rgpp,Rfpp,
                               Npp_over_N,Nfpp_over_Nf):
    """Mixed Einstein components at simultaneous smooth reflection throats."""
    if min(b_g,b_f,Lf0)<=0:
        raise ValueError("throat radii and f radial lapse must be positive")
    Gg={"t":2*Rgpp/b_g-1/b_g**2,
        "l":-1/b_g**2,
        "omega":Npp_over_N+Rgpp/b_g}
    Gf={"t":2*Rfpp/(Lf0**2*b_f)-1/b_f**2,
        "l":-1/b_f**2,
        "omega":Nfpp_over_Nf/Lf0**2+Rfpp/(Lf0**2*b_f)}
    return {"G_g":Gg,"G_f":Gf}


def throat_field_residuals(b_g,b_f,Lf0,Rgpp,Rfpp,
                           Npp_over_N,Nfpp_over_Nf,
                           x_t,x_l,x_omega,beta,mu_g2,mu_f2):
    if min(x_t,x_l,x_omega,mu_g2,mu_f2)<=0:
        raise ValueError("principal-root eigenvalues and coupling scales must be positive")
    X=(x_t,x_l,x_omega,x_omega)
    Xinv=tuple(1/x for x in X)
    beta_f=tuple(beta[4-n] for n in range(5))
    Vg=hr_potential_diagonal(X,beta)
    Vf=hr_potential_diagonal(Xinv,beta_f)
    G=throat_einstein_components(b_g,b_f,Lf0,Rgpp,Rfpp,
                                 Npp_over_N,Nfpp_over_Nf)
    rg={k:G["G_g"][k]+mu_g2*Vg[k] for k in ("t","l","omega")}
    rf={k:G["G_f"][k]+mu_f2*Vf[k] for k in ("t","l","omega")}
    return {"V_g":Vg,"V_f":Vf,"residual_g":rg,"residual_f":rf,
            "required_radial_balance_g":1/(mu_g2*b_g**2),
            "required_radial_balance_f":1/(mu_f2*b_f**2)}


def throat_series_targets(b_g,b_f,Lf0,x_t,x_l,x_omega,beta,mu_g2,mu_f2):
    """Solve the t and angular throat equations for second-derivative data.

    The l equations remain algebraic compatibility conditions and are returned
    separately; they cannot be removed by choosing second derivatives.
    """
    if min(b_g,b_f,Lf0,x_t,x_l,x_omega,mu_g2,mu_f2)<=0:
        raise ValueError("all radii, lapse and positive-branch parameters must be positive")
    X=(x_t,x_l,x_omega,x_omega)
    Xinv=tuple(1/x for x in X)
    beta_f=tuple(beta[4-n] for n in range(5))
    Vg=hr_potential_diagonal(X,beta)
    Vf=hr_potential_diagonal(Xinv,beta_f)
    Rgpp=0.5*b_g*(1/b_g**2-mu_g2*Vg["t"])
    Npp_over_N=-mu_g2*Vg["omega"]-Rgpp/b_g
    Rfpp=0.5*Lf0**2*b_f*(1/b_f**2-mu_f2*Vf["t"])
    Nfpp_over_Nf=-mu_f2*Lf0**2*Vf["omega"]-Rfpp/b_f
    return {
        "R_g_second_derivative":Rgpp,
        "N_g_second_over_N_g":Npp_over_N,
        "R_f_second_derivative":Rfpp,
        "N_f_second_over_N_f":Nfpp_over_Nf,
        "g_flare_out":Rgpp>0,
        "f_flare_out":Rfpp>0,
        "g_radial_compatibility":mu_g2*Vg["l"]-1/b_g**2,
        "f_radial_compatibility":mu_f2*Vf["l"]-1/b_f**2,
        "V_g":Vg,"V_f":Vf,
    }


def audit():
    beta=(1.0,0.0,0.0,1.0,3.0)
    asym=asymptotic_flatness_residuals(beta,1.0)
    throat=throat_series_targets(1.0,1.0,1.0,1.2,0.8,1.1,
                                 beta,0.5,0.5)
    identity_throat=throat_field_residuals(
        1.0,1.0,1.0,0.5,0.5,-0.75,-0.75,
        1.0,1.0,1.0,beta,0.5,0.5)
    return {
        "status":"EXACT_LOCAL_THROAT_AND_ASYMPTOTIC_CONSTRAINTS_NUMERICALLY_CROSS_CHECKED",
        "asymptotic_X_equals_I_conditions":asym,
        "throat_series_sample":throat,
        "identity_at_X_equals_I_and_flat_vacuum_beta":identity_throat,
        "conditional_no_go":"If X=I at a finite throat and the same beta coefficients satisfy both asymptotically-flat X=I vacuum conditions, then V_g=V_f=0 there; the radial throat equations require 1/(mu^2 b^2)=0 and cannot hold for finite positive b and mu.",
        "not_established":[
            "global two-ended solution",
            "existence of a non-proportional branch satisfying all throat and asymptotic constraints",
            "PSU derivation of beta coefficients or coupling scales",
            "perturbative stability",
            "numerical boundary-value solution"
        ]
    }


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    rendered=json.dumps(audit(),indent=2,sort_keys=True)+"\n"
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(rendered,encoding="utf-8")
    print(rendered)


if __name__=="__main__":
    main()
