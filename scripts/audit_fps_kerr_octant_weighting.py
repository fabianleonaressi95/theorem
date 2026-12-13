#!/usr/bin/env python3
"""GF1 numerical Kerr frame-dragging and eight-octant weighted kernel."""
import json
from itertools import product
from pathlib import Path
import sympy as sp

M=sp.Integer(1)
a=sp.Rational(7,10)
ell=sp.Rational(1,3)
mu=M/ell
rH=M+sp.sqrt(M**2-a**2)
signs=list(product((-1,1), repeat=3))

def phi_gf1(r,y):
    # Exterior region r>|y|, hence zeta=(r+i y)/(2 ell).
    z=(r+sp.I*y)/(2*ell)
    return sp.re(mu*sp.erf(z)/z)

def omega_gf1(r,y):
    ph=phi_gf1(r,y)
    return sp.simplify(-a*ph/((a**2-y**2)*ph+r**2+a**2))

def build_report():
    samples=[]
    for rv in [rH,sp.Integer(2),sp.Integer(3),sp.Integer(5)]:
        # Octant representatives have cos(theta)=s_z/sqrt(3).
        # The FPS potential and denominator are even in y, so all eight
        # octants have the same scalar omega, while velocity directions differ.
        yabs=a/sp.sqrt(3)
        w=omega_gf1(rv,yabs)
        wf=float(sp.N(w,18))
        eig=8*wf*wf/3
        samples.append({
          "r_over_M":float(sp.N(rv,14)),
          "omega_over_inverse_M":wf,
          "abs_omega":abs(wf),
          "weighted_kernel_nonzero_singular_value":eig,
          "weighted_kernel_rank":2,
          "negative_entries":16,"positive_entries":16,"zero_entries":32,
          "max_abs_row_sum":0.0,"max_abs_column_sum":0.0
        })
    return {
      "model":"Frolov-Pinedo Soto GF1 Kerr-Schild exterior",
      "parameters":{"M":1.0,"a_over_M":0.7,"ell_over_M":1/3,"mu":3.0},
      "outer_Kerr_horizon_reference_r_over_M":float(sp.N(rH,14)),
      "octant_representatives":"(sx,sy,sz)/sqrt(3)",
      "potential":"Phi=mu*Re[erf((r+i*y)/(2*ell))/((r+i*y)/(2*ell))], exterior r>|y|",
      "omega":"-a*Phi/((a^2-y^2)*Phi+r^2+a^2)",
      "octant_evenness":"omega(sx,sy,sz) is independent of sx,sy and even in sz because Phi and denominator are even in y",
      "weighted_kernel":"K_st=omega_s*omega_t*(sx*tx+sy*ty)/3",
      "samples":samples,
      "interpretation":"The GF1 weighting preserves the doubly-centred mixed 49 carrier space but the 8x8 operator has rank 2; no 49 independent dynamical modes are established."
    }

if __name__=="__main__":
    report=build_report()
    out=Path("research/data/FPS_KERR_OCTANT_WEIGHTED_2026-12-13.json")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
