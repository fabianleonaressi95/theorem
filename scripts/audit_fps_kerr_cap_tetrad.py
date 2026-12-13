#!/usr/bin/env python3
"""Exact FPS Kerr-Schild angular shift and opposite-spin cap pullback audit."""
import json
from pathlib import Path
import sympy as sp

t,r,y,p,a,M,Phi=sp.symbols("t r y phi a M Phi", real=True, nonzero=True)
eps=sp.Integer(1)  # outgoing Kerr-Schild branch; epsilon^2=1
Sigma=r**2+y**2
Dr=r**2+a**2
Dy=a**2-y**2

def metric(av):
    drv=r**2+av**2
    dyv=av**2-y**2
    yy=dyv*Phi+drv
    g=sp.zeros(4)
    g[0,0]=-(1-Phi)
    g[0,1]=g[1,0]=-eps*Phi*Sigma/drv
    g[0,3]=g[3,0]=Phi*dyv/av
    g[1,1]=Sigma*(Phi*Sigma+drv)/drv**2
    g[1,3]=g[3,1]=-eps*Phi*Sigma*dyv/(av*drv)
    g[2,2]=Sigma/dyv
    g[3,3]=dyv*yy/av**2
    return g

def build_report():
    gp=metric(a)
    gm=metric(-a)
    J=sp.diag(1,1,1,-1)
    metric_res=sp.simplify(J.T*gm*J-gp)
    omega=sp.factor(-gp[0,3]/gp[3,3])
    omega_local=sp.factor(omega.subs(Phi,2*M*r/Sigma))
    A=(r**2+a**2)**2-a**2*(r**2-2*M*r+a**2)*(1-y**2/a**2)
    omega_bl=sp.factor(-2*M*a*r/A)
    local_res=sp.simplify(omega_local-omega_bl)
    eb=sp.diag(1,sp.sqrt(Sigma/Dr),sp.sqrt(Sigma/Dy),sp.sqrt(Dr*Dy)/a)
    lc=sp.Matrix([-1,eps*Sigma/Dr,0,-Dy/a])
    eta=sp.diag(-1,1,1,1)
    lflat=sp.simplify(eb.inv().T*lc)
    lup=eta*lflat
    E=sp.simplify(eb+(Phi/2)*(lup*lc.T))
    tetrad_res=sp.simplify(E.T*eta*E-gp)
    P=sp.diag(1,1,1,-1)
    ebm=eb.subs(a,-a)
    coframe_res=sp.simplify(ebm*P-eb)
    return {
      "omega_FPS":str(omega),
      "omega_local_KerrSchild_limit":str(omega_local),
      "omega_standard_BL_orientation_reversed":str(omega_bl),
      "local_limit_identity_residual":str(local_res),
      "opposite_spin_metric_pullback_residual":[str(x) for x in metric_res],
      "KS_tetrad_metric_residual":[str(x) for x in tetrad_res],
      "opposite_spin_background_coframe_pullback_residual":[str(x) for x in coframe_res],
      "tetrad":"Kerr-Schild orthonormal coframe, not Carter principal tetrad",
      "scope":"Exact algebraic identities for arbitrary Phi(r,y); no full FPS field equations or smooth PSU throat."
    }

if __name__=="__main__":
    report=build_report()
    out=Path("research/data/FPS_KERR_CAP_TETRAD_2026-12-13.json")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
