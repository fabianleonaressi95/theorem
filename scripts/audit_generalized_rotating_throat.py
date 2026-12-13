#!/usr/bin/env python3
"""Generic throat Einstein/NEC audit for a stationary axisymmetric wormhole ansatz.

Metric:
 ds^2=-N(l)^2 dt^2+dl^2+r(l)^2 dtheta^2
      +r(l)^2 sin(theta)^2 (dphi-Omega(l)dt)^2.

At a reflection-symmetric throat: r'=N'=Omega=0, with
 r=r0, r''=r2, N=N0, N''=N2, Omega'=w1.
This is Levi-Civita geometry only; no torsion or nonlocal field equation
is inserted by this calculation.
"""
from __future__ import annotations
import argparse
import json
import math
import sympy as sp

t, l, th, ph = sp.symbols("t l theta phi", real=True)
Nf, rf, Of = sp.Function("N"), sp.Function("r"), sp.Function("Omega")
N0, r0, N2, r2, w1 = sp.symbols("N0 r0 N2 r2 w1", positive=True, real=True)
coords = (t, l, th, ph)
s = sp.sin(th)
N, r, Om = Nf(l), rf(l), Of(l)
g = sp.Matrix([
    [-N**2 + r**2*s**2*Om**2, 0, 0, -r**2*s**2*Om],
    [0, 1, 0, 0],
    [0, 0, r**2, 0],
    [-r**2*s**2*Om, 0, 0, r**2*s**2],
])
ginv = sp.simplify(g.inv())

def throat_substitutions():
    # Expressions are first evaluated at l=0. Derivatives therefore appear
    # as Subs(Derivative(f(l),l,...), l, 0), not as derivatives at generic l.
    return {
        Nf(0): N0, rf(0): r0, Of(0): 0,
        sp.Subs(sp.Derivative(Nf(l), l), l, 0): 0,
        sp.Subs(sp.Derivative(rf(l), l), l, 0): 0,
        sp.Subs(sp.Derivative(Of(l), l), l, 0): w1,
        sp.Subs(sp.Derivative(Nf(l), l, l), l, 0): N2,
        sp.Subs(sp.Derivative(rf(l), l, l), l, 0): r2,
        sp.Subs(sp.Derivative(Of(l), l, l), l, 0): 0,
    }

def compute_throat_einstein():
    dim = 4
    dg = [[[sp.diff(g[i,j], coords[k]) for k in range(dim)]
           for j in range(dim)] for i in range(dim)]
    Gamma = [[[
        sp.simplify(sum(ginv[a,d] * (
            dg[d][b][c] + dg[d][c][b] - dg[b][c][d]
        ) for d in range(dim))/2)
        for c in range(dim)] for b in range(dim)] for a in range(dim)]
    Ric = sp.MutableDenseMatrix.zeros(dim, dim)
    for mu in range(dim):
        for nu in range(dim):
            value = 0
            for rho in range(dim):
                value += sp.diff(Gamma[rho][mu][nu], coords[rho])
                value -= sp.diff(Gamma[rho][mu][rho], coords[nu])
                for sig in range(dim):
                    value += Gamma[rho][rho][sig]*Gamma[sig][mu][nu]
                    value -= Gamma[rho][nu][sig]*Gamma[sig][mu][rho]
            Ric[mu,nu] = value
    scalar = sum(ginv[i,j]*Ric[i,j] for i in range(dim) for j in range(dim))
    Ein = sp.MutableDenseMatrix(4,4,lambda i,j: Ric[i,j]-g[i,j]*scalar/2)
    sub = throat_substitutions()
    # Apply l=0 first, then replace jets of N,r,Omega at the throat.
    E0 = Ein.applyfunc(lambda x: sp.factor(x.subs(l,0).doit().subs(sub)))
    # Orthonormal coframe at throat: (N0 dt, dl, r0 dtheta, r0 sin(theta)dphi).
    frame = sp.diag(1/N0, 1, 1/r0, 1/(r0*s))
    return E0, sp.simplify(frame.T*E0*frame)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--N0",type=float,default=1.0)
    p.add_argument("--r0",type=float,default=1.0)
    p.add_argument("--N2",type=float,nargs="+",default=[0.0,0.1,-0.1])
    p.add_argument("--r2",type=float,nargs="+",default=[1.0])
    p.add_argument("--w1",type=float,nargs="+",default=[0.0,0.1,0.25,0.5])
    p.add_argument("--theta",type=float,default=math.pi/2)
    p.add_argument("--output")
    a=p.parse_args()
    Ecoord,Ehat=compute_throat_einstein()
    base={N0:a.N0,r0:a.r0,th:a.theta}
    exact={f"Ghat_{i}{j}":str(sp.factor(Ehat[i,j])) for i in range(4) for j in range(i,4)}
    rows=[]
    for n2 in a.N2:
      for rr2 in a.r2:
       for ww in a.w1:
        sub={**base,N2:n2,r2:rr2,w1:ww}
        M=[[float(sp.N(Ehat[i,j].subs(sub))) for j in range(4)] for i in range(4)]
        radial=M[0][0]+2*M[0][1]+M[1][1]
        azimuthal=M[0][0]+2*M[0][3]+M[3][3]
        rows.append({"N2":n2,"r2":rr2,"Omega_prime":ww,"Ghat":M,
                     "radial_null_contraction":radial,
                     "azimuthal_null_contraction":azimuthal,
                     "radial_effective_Tkk":radial/(8*math.pi)})
    result={"model":"generic reflection-symmetric rotating throat; Levi-Civita",
            "throat_conditions":"r'=N'=Omega=Omega''=0",
            "free_throat_data":{"N0":"positive","r0":"positive","N2":"N''(0)","r2":"r''(0)","w1":"Omega'(0)"},
            "exact_throat_tetrad_Einstein":exact,"evaluations":rows,
            "scope":"local throat contractions only; no field equations, torsion source, or nonlocal operator solved"}
    out=json.dumps(result,indent=2)
    if a.output:
      with open(a.output,"w",encoding="utf-8") as f:f.write(out+"\n")
    print(out)

if __name__=="__main__":main()
