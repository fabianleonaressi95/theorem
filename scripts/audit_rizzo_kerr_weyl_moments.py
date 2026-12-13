#!/usr/bin/env python3
"""Kerr Weyl moments on a signed-l Ellis proxy; not a throat field solution."""
from __future__ import annotations
import argparse, json
import numpy as np

def curvature_moments(mass, throat_radius, chi, n_l=240, n_mu=120):
    if mass <= 0 or throat_radius <= 0 or abs(chi) > 1:
        raise ValueError("mass and throat_radius must be positive; |chi|<=1")
    x, wx = np.polynomial.legendre.leggauss(n_l)
    t, wt = (x + 1.0)/2.0, wx/2.0
    mu, wmu = np.polynomial.legendre.leggauss(n_mu)
    ell = throat_radius*t/(1.0-t)
    jac = throat_radius/(1.0-t)**2
    r2 = ell**2 + throat_radius**2
    a = chi*mass
    sigma = r2[:,None] + a*a*mu[None,:]**2
    # W=sqrt((C.C)^2+(*C.C)^2)=48 M^2/Sigma^3 for Kerr type D.
    w2 = 2304.0*mass**4/sigma**6
    common = w2*r2[:,None]*jac[:,None]*wt[:,None]*wmu[None,:]
    vals = {}
    for n in (2,4):
        # 2 for both signed-l sheets; 2*pi for azimuth.
        vals[str(n)] = float(8.0*np.pi*np.sum(ell[:,None]**n*common))
    rb = float(np.sqrt(vals["4"]/vals["2"]))
    return {"mass_geometric":float(mass),"throat_radius":float(throat_radius),
            "chi":float(chi),"spin_length":float(a),"I2":vals["2"],
            "I4":vals["4"],"rbar":rb,"m_rbar":float(mass*rb),
            "I3_signed":0.0,"status":"NUMERIC_PROXY_NOT_A_KERR_THROAT_SOLUTION"}

def audit(n_l=240,n_mu=120):
    f=curvature_moments(1.0,2.0,0.6,n_l,n_mu)
    s=curvature_moments(0.5,4.0,0.6,n_l,n_mu)
    f0=curvature_moments(1.0,2.0,0.0,n_l,n_mu)
    s0=curvature_moments(0.5,4.0,0.0,n_l,n_mu)
    return {
      "audit":"RIZZO_KERR_WEYL_FOURTH_TO_SECOND_MOMENT_PROXY",
      "measure":"Ellis proxy dV=r(l)^2 dl dOmega, r(l)=sqrt(l^2+r0^2)",
      "curvature":"Kerr type-D invariant W=48 M^2/(r^2+a^2 mu^2)^3",
      "warning":"Not the induced Kerr spatial volume and not a rotating-throat field solution.",
      "fixed_chi_pair":{"configuration_1":f,"configuration_2":s,
        "rbar_ratio":s["rbar"]/f["rbar"],
        "relative_deviation_from_2":s["rbar"]/f["rbar"]/2.0-1.0,
        "m_rbar_ratio":s["m_rbar"]/f["m_rbar"]},
      "nonrotating_control":{"configuration_1":f0,"configuration_2":s0,
        "rbar_ratio":s0["rbar"]/f0["rbar"],
        "m_rbar_ratio":s0["m_rbar"]/f0["m_rbar"]},
      "quadrature":{"l_nodes":n_l,"mu_nodes":n_mu},
      "status":{"integrals":"NUMERIC","nonrotating_scaling":"NUMERIC",
        "rotating_scaling":"NUMERIC_APPROXIMATE",
        "physical_throat_metric":"OPEN","Q6_projection":"OPEN",
        "Green_Kubo_correlator":"OPEN"}}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--n-l",type=int,default=240)
    p.add_argument("--n-mu",type=int,default=120)
    p.add_argument("--output",default="")
    a=p.parse_args()
    out=json.dumps(audit(a.n_l,a.n_mu),indent=2)
    if a.output:
        with open(a.output,"w",encoding="utf-8") as h: h.write(out+"\n")
    print(out)
if __name__=="__main__": main()
