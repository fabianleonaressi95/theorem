#!/usr/bin/env python3
"""
Exact SymPy certificate for 720-degree Spinor Periodicity (Part V) and
Supergolden / Pellis Core Evaluation (Part VII).

Run: python3 scripts/audits/spinor_720_and_supergolden_audit.py
"""
from __future__ import annotations

import sympy as sp


def audit_spinor_720():
    theta = sp.Symbol("theta", real=True)
    nx, ny, nz = sp.symbols("nx ny nz", real=True)
    # Pauli matrices
    s1 = sp.Matrix([[0, 1], [1, 0]])
    s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    s3 = sp.Matrix([[1, 0], [0, -1]])
    # Along unit axis n = (nx, ny, nz) with nx^2+ny^2+nz^2 = 1:
    # U(theta) = cos(theta/2) I - i sin(theta/2) (n . sigma)
    n_dot_s = nx * s1 + ny * s2 + nz * s3
    U = sp.cos(theta / 2) * sp.eye(2) - sp.I * sp.sin(theta / 2) * n_dot_s
    # Verify (n.sigma)^2 = (nx^2+ny^2+nz^2) I
    assert sp.expand(n_dot_s**2) == (nx**2 + ny**2 + nz**2) * sp.eye(2)

    U_2pi = U.subs(theta, 2 * sp.pi)
    U_4pi = U.subs(theta, 4 * sp.pi)
    assert U_2pi == -sp.eye(2)
    assert U_4pi == sp.eye(2)

    # Distinguish R^2 = +I (involution, e.g. sigma_1) vs R^2 = -I (order-4 central lift, e.g. i*sigma_3)
    R_inv = s1
    R_ord4 = sp.I * s3
    assert R_inv**2 == sp.eye(2)
    assert R_ord4**2 == -sp.eye(2) and R_ord4**4 == sp.eye(2)
    return {
        "U_2pi": "-I_2",
        "U_4pi": "+I_2",
        "R_involution_square": "+I_2",
        "R_order4_lift_square": "-I_2 (NOT an involution)",
        "kind": "EXACT_IDENTITY",
    }


def audit_supergolden_pellis():
    phi = (1 + sp.sqrt(5)) / 2
    P_core = sp.simplify(360 * phi**(-2) - 2 * phi**(-3) + (3 * phi)**(-5))
    exact = (sp.Integer(264373) - sp.Integer(88447) * sp.sqrt(5)) / 486
    assert sp.simplify(P_core - exact) == 0

    psi = sp.Symbol("psi", positive=True)
    w = 1 / psi
    num, _ = sp.fraction(sp.together(w**3 + w - 1))
    assert sp.expand(num + (psi**3 - psi**2 - 1)) == 0
    return {
        "P_core_exact": "(264373 - 88447*sqrt(5))/486",
        "supergolden_reciprocal_cubic": "w^3 + w - 1 = 0",
        "kind": "EXACT_IDENTITY",
    }


def main():
    print("Spinor 720:", audit_spinor_720())
    print("Supergolden/Pellis:", audit_supergolden_pellis())
    print("\nALL SPINOR 720 & SUPERGOLDEN CHECKS PASSED.")


if __name__ == "__main__":
    main()
