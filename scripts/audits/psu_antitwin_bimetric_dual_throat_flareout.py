#!/usr/bin/env python3
"""Exact flare-out complementarity for simultaneous HR bimetric throats.

Assumptions: diagonal spherical metrics, positive principal square-root branch,
positive interaction scales, same signed field-equation convention in both
sectors, and both areal radii stationary at the same regular radial point.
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
    total=0.0
    for subset in combinations(values,degree):
        product=1.0
        for x in subset:
            product*=x
        total+=product
    return total


def potential_diagonal(eigenvalues,beta):
    if len(eigenvalues)!=4 or len(beta)!=5:
        raise ValueError("four eigenvalues and five beta coefficients required")
    values=[]
    for i in range(4):
        others=[x for j,x in enumerate(eigenvalues) if j!=i]
        values.append(sum(((-1)**n)*beta[n]*elementary_symmetric(others,n)
                          for n in range(4)))
    return {"t":values[0],"l":values[1],
            "omega":0.5*(values[2]+values[3])}


def dual_throat_flareout(xt,xl,xomega,beta,bg,L0,mu_g2,mu_f2):
    """Return both throat accelerations and their exact product identity."""
    vals=(xt,xl,xomega,bg,L0,mu_g2,mu_f2)
    if min(vals)<=0:
        raise ValueError("all eigenvalues, radii, lapse and coupling scales must be positive")
    if len(beta)!=5:
        raise ValueError("five beta coefficients required")
    X=(xt,xl,xomega,xomega)
    Xinv=tuple(1/x for x in X)
    beta_f=tuple(beta[4-n] for n in range(5))
    Vg=potential_diagonal(X,beta)
    Vf=potential_diagonal(Xinv,beta_f)
    P=-beta[1]+2*beta[2]*xomega-beta[3]*xomega*xomega
    Pf=-beta_f[1]+2*beta_f[2]/xomega-beta_f[3]/(xomega*xomega)
    delta_g=Vg["l"]-Vg["t"]
    delta_f=Vf["l"]-Vf["t"]
    identity_g=(xt-xl)*P
    identity_f=(1/xt-1/xl)*Pf
    bf=xomega*bg
    # These are the accelerations after imposing the two radial field equations.
    Rgpp=mu_g2*bg*delta_g/2
    Rfpp=mu_f2*L0*L0*bf*delta_f/2
    product=Rgpp*Rfpp
    predicted=-(mu_g2*mu_f2*L0*L0*bg*bf/4)*(
        (xt-xl)**2*P*P/(xt*xl*xomega*xomega)
    )
    return {
        "X_eigenvalues":X,
        "X_inverse_eigenvalues":Xinv,
        "V_g":Vg,
        "V_f":Vf,
        "P_g":P,
        "P_f":Pf,
        "P_f_equals_P_g_over_xomega_squared_residual":Pf-P/(xomega*xomega),
        "delta_g":delta_g,
        "delta_f":delta_f,
        "delta_g_identity_residual":delta_g-identity_g,
        "delta_f_identity_residual":delta_f-identity_f,
        "b_f":bf,
        "R_g_second_derivative":Rgpp,
        "R_f_second_derivative":Rfpp,
        "flareout_product":product,
        "predicted_nonpositive_product":predicted,
        "product_identity_residual":product-predicted,
        "strict_simultaneous_flareout_possible":Rgpp>0 and Rfpp>0,
        "radial_equations_assumed":True
    }


def audit():
    samples=[
        (1.7,0.8,1.2,(0.3,-0.7,0.4,0.2,-0.1),1.1,0.9,0.6,0.8),
        (0.6,2.1,0.7,(1.0,0.2,-0.5,0.8,0.4),0.9,1.3,1.2,0.7),
        (2.4,0.4,1.6,(-0.2,0.9,0.1,-0.3,0.5),1.4,0.6,0.5,1.1),
    ]
    rows=[dual_throat_flareout(*sample) for sample in samples]
    return {
        "status":"EXACT_ALGEBRAIC_FLAREOUT_COMPLEMENTARITY",
        "identity":"R_g'' R_f'' = -(mu_g^2 mu_f^2 L_0^2 b_g b_f / 4) * ((x_t-x_l)^2 P^2 / (x_t x_l x_omega^2)) <= 0",
        "consequence":"Under the stated assumptions both metrics cannot have strict minima at the same throat. If one second derivative is positive, the other is negative; if the product is zero, at least one throat is degenerate rather than a strict flare-out.",
        "samples":rows,
        "limitations":[
            "requires both metrics to have stationary areal radii at the same radial point",
            "does not rule out a throat in only the physical g metric",
            "does not rule out non-coincident throats, additional matter sources, modified interactions, or different sign conventions",
            "does not establish a global solution or perturbative stability",
            "does not derive beta coefficients or coupling scales from PSU"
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
