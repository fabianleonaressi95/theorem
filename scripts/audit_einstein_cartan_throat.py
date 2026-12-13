#!/usr/bin/env python3
"""Einstein–Cartan Cartan-equation audit at the PSU–Anti-Twin throat.

Conventions:
  T_ab^c = Gamma_ab^c - Gamma_ba^c
  T_a = T_ab^b
  T_ab^c + delta_a^c T_b - delta_b^c T_a = kappa sigma_ab^c
where sigma_ab^c is antisymmetric in (a,b), and kappa=8*pi*G (c=1).

For a minimally coupled Dirac field the spin current is totally
antisymmetric. Its trace vanishes, so the Cartan equation gives
T_ab^c = kappa sigma_ab^c. The metric equation is NOT solved here:
the null projection of the induced spin-spin stress must be supplied
by a specified matter state/action before its sign can be asserted.
"""
from __future__ import annotations
import argparse
import json
import sympy as sp

DIM = 4
kappa = sp.symbols("kappa", positive=True, real=True)
r0, r2 = sp.symbols("r0 r2", positive=True, real=True)
T = sp.MutableDenseNDimArray.zeros(DIM, DIM, DIM)
S = sp.MutableDenseNDimArray.zeros(DIM, DIM, DIM)
delta = lambda i, j: sp.Integer(1) if i == j else sp.Integer(0)

def cartan_solution(spin):
    trace = [sum(spin[a,b,b] for b in range(DIM)) for a in range(DIM)]
    torsion = sp.MutableDenseNDimArray.zeros(DIM, DIM, DIM)
    for a in range(DIM):
        for b in range(DIM):
            for c in range(DIM):
                torsion[a,b,c] = sp.simplify(
                    kappa*spin[a,b,c]
                    + kappa*sp.Rational(1,2)*
                    (delta(a,c)*trace[b] - delta(b,c)*trace[a])
                )
    return torsion, trace

def verify_cartan(torsion, spin):
    trace = [sum(torsion[a,b,b] for b in range(DIM)) for a in range(DIM)]
    residuals = []
    for a in range(DIM):
        for b in range(DIM):
            for c in range(DIM):
                residuals.append(sp.simplify(
                    torsion[a,b,c] + delta(a,c)*trace[b]
                    - delta(b,c)*trace[a] - kappa*spin[a,b,c]
                ))
    return all(x == 0 for x in residuals), trace

def dirac_axial_spin_current():
    # sigma_ab^c = (1/4) epsilon_abd e eta^{ec} A^d
    # epsilon_0123=+1; signature (-,+,+,+).
    eta = sp.diag(-1,1,1,1)
    A0,A1,A2,A3 = sp.symbols("A0 A1 A2 A3", real=True)
    A = (A0,A1,A2,A3)
    spin = sp.MutableDenseNDimArray.zeros(DIM,DIM,DIM)
    eps = sp.LeviCivita
    for a in range(DIM):
        for b in range(DIM):
            for c in range(DIM):
                spin[a,b,c] = sp.simplify(sum(
                    sp.Rational(1,4)*eps(a,b,d,e)*eta[e,c]*A[d]
                    for d in range(DIM) for e in range(DIM)
                ))
    return spin, A

def radial_threshold():
    # From the already audited Levi-Civita throat geometry:
    # G_hat(k_r,k_r)=-2 r2/r0, hence T_eff,kk=-r2/(4*pi*r0).
    return sp.simplify(-r2/(4*sp.pi*r0))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--kappa",type=float,default=1.0)
    parser.add_argument("--r0",type=float,default=1.0)
    parser.add_argument("--r2",type=float,default=1.0)
    parser.add_argument("--matter-null",type=float,default=0.0,
                        help="assumed ordinary-matter T_kk in geometrized units")
    parser.add_argument("--output")
    args=parser.parse_args()

    spin,A=dirac_axial_spin_current()
    torsion,spin_trace=cartan_solution(spin)
    ok, torsion_trace=verify_cartan(torsion,spin)
    axial_trace_zero=all(sp.simplify(x)==0 for x in spin_trace)
    axial_reduction=all(sp.simplify(torsion[a,b,c]-kappa*spin[a,b,c])==0
                        for a in range(DIM) for b in range(DIM) for c in range(DIM))
    eff=radial_threshold()
    spin_required=sp.simplify(eff-sp.Symbol("T_matter_kk"))
    numeric_eff=float(eff.subs({r0:args.r0,r2:args.r2}))
    numeric_spin=numeric_eff-args.matter_null
    result={
      "status":"EXACT_CARTAN_ALGEBRA; METRIC_BACKREACTION_OPEN",
      "conventions":{
        "torsion":"T_ab^c = Gamma_ab^c - Gamma_ba^c",
        "cartan_equation":"T_ab^c + delta_a^c T_b - delta_b^c T_a = kappa sigma_ab^c",
        "trace":"T_a=T_ab^b",
        "kappa":"8*pi*G (c=1); normalization of sigma fixed by this equation"
      },
      "general_solution":"T_ab^c = kappa*sigma_ab^c + (kappa/2)*(delta_a^c*sigma_b - delta_b^c*sigma_a), sigma_a=sigma_ab^b",
      "dirac_axial_sector":{
        "spin_current":"sigma_ab^c=(1/4)*epsilon_abd^e*eta_ec*A^d",
        "spin_trace_zero":axial_trace_zero,
        "torsion_reduces_to":"T_ab^c=kappa*sigma_ab^c",
        "cartan_equation_verified":ok,
        "pure_axial_reduction_verified":axial_reduction,
        "axial_current_components":[str(x) for x in A]
      },
      "throat_metric_equation_gate":{
        "levi_civita_radial_Gkk":"-2*r2/r0",
        "required_total_effective_Tkk":str(eff),
        "required_spin_correction":"T_spin,kk = -r2/(4*pi*r0) - T_matter,kk",
        "numeric_assumptions":{"r0":args.r0,"r2":args.r2,"T_matter_kk":args.matter_null},
        "numeric_required_total_Tkk":numeric_eff,
        "numeric_required_spin_Tkk":numeric_spin,
        "interpretation":"For ordinary matter satisfying T_matter,kk>=0, the effective spin-sector correction must be negative enough to make the total equal the negative throat requirement. Its value/sign cannot be inferred from Cartan's algebraic equation alone."
      },
      "scope":"Cartan equation solved exactly for a Dirac-type totally antisymmetric spin source. No Dirac state, spin density profile, effective stress tensor, or metric backreaction has been specified/solved; no claim that torsion supports a traversable throat."
    }
    payload=json.dumps(result,indent=2)
    if args.output:
      with open(args.output,"w",encoding="utf-8") as f:f.write(payload+"\n")
    print(payload)

if __name__=="__main__": main()
