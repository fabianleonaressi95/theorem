#!/usr/bin/env python3
"""Levi-Civita spin connection of the FPS Kerr-Schild orthonormal coframe.

Coordinates: (t,r,y,phi), signature (-,+,+,+).  The output is the
connection of the published FPS metric ansatz, not a solution of its
nonlocal field equations.
"""
import json
from pathlib import Path
import sympy as sp

t, r, y, phi, a = sp.symbols("t r y phi a", real=True)
coords = (t, r, y, phi)
Phi = sp.Function("Phi")(r, y)
eps = sp.Integer(1)
eta = sp.diag(-1, 1, 1, 1)
Sigma, Dr, Dy = r**2 + y**2, r**2 + a**2, a**2 - y**2


def fps_coframe():
    """Return E[a,mu], with g_mu_nu = eta_ab E[a,mu] E[b,nu]."""
    l = sp.Matrix([ -1, eps*Sigma/Dr, 0, -Dy/a ])
    eb = sp.diag(1, sp.sqrt(Sigma/Dr), sp.sqrt(Sigma/Dy),
                 sp.sqrt(Dr*Dy)/a)
    # l_a in the flat oblate orthonormal coframe; raise with eta.
    l_flat = sp.simplify(eb.inv().T*l)
    l_up = eta*l_flat
    return sp.simplify(eb + Phi*sp.Rational(1, 2)*(l_up*l.T))


def spin_connection():
    """Compute omega_mu^a_b from the tetrad postulate."""
    E = fps_coframe()
    e = E.inv()  # e[mu,a]
    g = sp.simplify(E.T*eta*E)
    gi = sp.simplify(g.inv())
    dg = [[[sp.diff(g[i,j], coords[k]) for j in range(4)]
           for i in range(4)] for k in range(4)]
    Gamma = [[[
        sp.simplify(sum(gi[rho,sig]*(dg[mu][sig][nu]
                       + dg[nu][sig][mu] - dg[sig][mu][nu])
                       for sig in range(4))/2)
        for nu in range(4)] for mu in range(4)] for rho in range(4)]
    omega = [[[sp.simplify(sum(E[A,nu]*(
        sp.diff(e[nu,B], coords[mu])
        + sum(Gamma[nu][mu][lam]*e[lam,B] for lam in range(4)))
        for nu in range(4)))
        for B in range(4)] for A in range(4)] for mu in range(4)]
    return E, e, g, Gamma, omega


def audit():
    E, e, g, Gamma, omega = spin_connection()
    # Torsion in coordinate components, computed from the tetrad postulate.
    torsion = []
    for A in range(4):
        for mu in range(4):
            for nu in range(mu+1, 4):
                value = sp.diff(E[A,nu], coords[mu])-sp.diff(E[A,mu], coords[nu])
                value += sum(omega[mu][A][B]*E[B,nu]
                             - omega[nu][A][B]*E[B,mu] for B in range(4))
                torsion.append(sp.simplify(value))
    # Lorentz metric compatibility: eta_ac omega^c_b + eta_bc omega^c_a = 0.
    metric_compat = []
    for mu in range(4):
        for A in range(4):
            for B in range(A, 4):
                value = sum(eta[A,C]*omega[mu][C][B]
                            + eta[B,C]*omega[mu][C][A] for C in range(4))
                metric_compat.append(sp.simplify(value))
    return {
        "coordinates": ["t", "r", "y", "phi"],
        "signature": "(-,+,+,+)",
        "connection_definition": "omega_mu^a_b = E^a_nu (d_mu e_b^nu + Gamma^nu_mu_lambda e_b^lambda)",
        "torsion_free_residuals": [str(x) for x in torsion],
        "metric_compatibility_residuals": [str(x) for x in metric_compat],
        "torsion_free_exact": all(x == 0 for x in torsion),
        "metric_compatibility_exact": all(x == 0 for x in metric_compat),
        "scope": "Levi-Civita connection of the FPS Kerr-Schild metric ansatz; no field-equation solution or PSU source inferred."
    }


if __name__ == "__main__":
    result = audit()
    out = Path("research/data/FPS_KERR_SPIN_CONNECTION_AUDIT_2026-12-13.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items()
                      if not k.endswith("_residuals")}, indent=2))
