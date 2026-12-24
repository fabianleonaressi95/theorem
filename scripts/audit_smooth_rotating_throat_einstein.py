#!/usr/bin/env python3
"""Exact-symbolic Einstein tensor audit for the smooth rotating throat.

Metric:
 ds^2=-dt^2+dl^2+r(l)^2 dtheta^2
       +r(l)^2 sin(theta)^2 (dphi-Omega(l)dt)^2
 r(l)^2=r0^2+l^2, Omega(l)=2 J0 l/(r0^2+l^2)^2.

This script computes the coordinate Einstein tensor symbolically, transforms
it to the orthonormal coframe, and evaluates throat NEC contractions.
Requires sympy and numpy. No field equations are solved.
"""
from __future__ import annotations
import argparse
import json
import math
import sympy as sp

t, l, th, ph = sp.symbols("t l theta phi", real=True)
r0, J0 = sp.symbols("r0 J0", positive=True, real=True)
coords = (t, l, th, ph)
r2 = r0**2 + l**2
Om = 2*J0*l/r2**2
s = sp.sin(th)
g = sp.Matrix([
    [-1 + r2*s**2*Om**2, 0, 0, -r2*s**2*Om],
    [0, 1, 0, 0],
    [0, 0, r2, 0],
    [-r2*s**2*Om, 0, 0, r2*s**2],
])
ginv = sp.simplify(g.inv())

def compute_einstein():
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
            Ric[mu,nu] = sp.factor(value)
    scalar = sp.factor(sum(ginv[i,j]*Ric[i,j]
                           for i in range(dim) for j in range(dim)))
    Ein = sp.MutableDenseMatrix.zeros(dim, dim)
    for i in range(dim):
        for j in range(dim):
            Ein[i,j] = sp.factor(Ric[i,j] - g[i,j]*scalar/2)
    return Ein, Ric, scalar

def throat_tetrad_components(E):
    # Coframe e^0=dt, e^1=dl, e^2=r dtheta,
    # e^3=r sin(theta)(dphi-Omega dt). At l=0, Omega=0.
    # Orthonormal frame vectors at the throat are
    # E_0=partial_t, E_1=partial_l, E_2=(1/r0)partial_theta,
    # E_3=(1/(r0 sin theta))partial_phi.
    frame = sp.diag(1, 1, 1/r0, 1/(r0*sp.sin(th)))
    Et = sp.simplify(frame.T * E.subs(l, 0) * frame)
    return Et.applyfunc(sp.factor)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--r0", type=float, default=1.0)
    parser.add_argument("--J0", type=float, nargs="+", default=[0.0, 0.1, 0.25, 0.5])
    parser.add_argument("--theta", type=float, default=1.5707963267948966)
    parser.add_argument("--output")
    args = parser.parse_args()
    E, Ric, scalar = compute_einstein()
    Et = throat_tetrad_components(E)
    subs_base = {r0: args.r0, th: args.theta}
    components = {}
    for i in range(4):
        for j in range(i,4):
            expr = sp.factor(Et[i,j])
            components[f"Ghat_{i}{j}"] = str(expr)
    result = {
        "metric": "smooth rotating two-ended throat",
        "units": "G=c=1",
        "throat_tetrad_Einstein_components_exact": components,
        "evaluations": []
    }
    for spin in args.J0:
        sub = {**subs_base, J0: spin}
        vals = [[float(sp.N(Et[i,j].subs(sub))) for j in range(4)]
                for i in range(4)]
        # k radial=(1,1,0,0), k azimuthal=(1,0,0,1).
        radial_nec = vals[0][0] + 2*vals[0][1] + vals[1][1]
        azimuthal_nec = vals[0][0] + 2*vals[0][3] + vals[3][3]
        result["evaluations"].append({
            "J0": spin,
            "Ghat_matrix": vals,
            "radial_null_contraction": radial_nec,
            "azimuthal_null_contraction": azimuthal_nec,
            "effective_stress_radial_NEC": float(radial_nec/(8*math.pi))
        })
    rendered = json.dumps(result, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(rendered+"\n")
    print(rendered)

if __name__ == "__main__":
    main()
