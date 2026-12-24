#!/usr/bin/env python3
"""Levi-Civita spin connection of the FPS Kerr-Schild orthonormal coframe.

The connection is reconstructed from the coframe anholonomy coefficients
and Koszul's formula. This avoids an unnecessary coordinate Christoffel
inverse while preserving an exact symbolic audit.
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


def fps_coframe_and_inverse():
    l = sp.Matrix([-1, eps*Sigma/Dr, 0, -Dy/a])
    eb = sp.diag(1, sp.sqrt(Sigma/Dr), sp.sqrt(Sigma/Dy),
                 sp.sqrt(Dr*Dy)/a)
    eb_inv = sp.diag(1, sp.sqrt(Dr/Sigma), sp.sqrt(Dy/Sigma),
                     a/sp.sqrt(Dr*Dy))
    l_flat = eb_inv.T*l
    l_up = eta*l_flat
    E = eb + Phi*sp.Rational(1, 2)*(l_up*l.T)
    # Exact null rank-one inverse; l_a l^a = 0.
    e = eb_inv - Phi*sp.Rational(1, 2)*(eb_inv*l_up)*(l.T*eb_inv)
    return E, e


def anholonomy(E, e):
    """C^a_bc from [e_b,e_c]=C^a_bc e_a; C is antisymmetric in b,c."""
    C = [[[sp.S.Zero for _ in range(4)] for _ in range(4)]
         for _ in range(4)]
    for A in range(4):
        for B in range(4):
            for Cidx in range(B+1, 4):
                value = sum(e[mu,B]*e[nu,Cidx]*(
                    sp.diff(E[A,nu], coords[mu])
                    - sp.diff(E[A,mu], coords[nu]))
                    for mu in range(4) for nu in range(4))
                value = sp.simplify(value)
                C[A][B][Cidx] = value
                C[A][Cidx][B] = -value
    return C


def spin_connection_frame(C):
    """Return Gamma^a_bc = omega^a_b(e_c), using Koszul's formula."""
    # Lower the first index of the anholonomy coefficients.
    Cl = [[[sp.simplify(eta[A,A]*C[A][B][D])
            for D in range(4)] for B in range(4)] for A in range(4)]
    G = [[[sp.S.Zero for _ in range(4)] for _ in range(4)]
         for _ in range(4)]
    for A in range(4):
        for B in range(4):
            for D in range(4):
                # 2 <nabla_{e_D} e_B,e_A>
                low = ( -Cl[A][B][D] + Cl[D][A][B]
                        - Cl[B][D][A] ) / 2
                G[A][B][D] = sp.simplify(eta[A,A]*low)
    return G


def audit():
    E, e = fps_coframe_and_inverse()
    C = anholonomy(E, e)
    G = spin_connection_frame(C)
    torsion = []
    metric_compat = []
    for A in range(4):
        for B in range(4):
            for D in range(B+1, 4):
                torsion.append(sp.simplify(
                    G[A][D][B] - G[A][B][D] - C[A][B][D]))
    for D in range(4):
        for A in range(4):
            for B in range(A, 4):
                metric_compat.append(sp.simplify(
                    eta[A,A]*G[A][B][D] + eta[B,B]*G[B][A][D]))
    return {
        "coordinates": ["t", "r", "y", "phi"],
        "signature": "(-,+,+,+)",
        "connection_definition": "omega^a_b(e_c)=Gamma^a_bc; Gamma from Koszul and [e_b,e_c]=C^a_bc e_a",
        "koszul_formula_lowered": "Gamma_abc = (-C_abc + C_cab - C_bca)/2",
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
