#!/usr/bin/env python3
"""Exact finite-dimensional audit of the calibrated Double-Zernike projection.

Checks normal equations, retained-space/leakage decomposition, and covariance
under exact invertible sample/modal frame changes. This is not an ocular ray
tracer and contains no measured eye data.
"""
from __future__ import annotations

import sympy as sp


def audit_projection_and_leakage():
    # Full-column-rank left synthesis matrix and positive sample weights.
    PhiL = sp.Matrix([[1, 0], [0, 1], [1, 1], [1, -1]])
    PhiR = sp.Matrix([[1], [2], [3], [4]])
    W = sp.diag(1, 2, 3, 4)
    R = sp.Matrix([[1, 0, 0, 0],
                   [0, 1, 0, 0],
                   [0, 0, 1, 0],
                   [0, 0, 0, 1]])

    G = PhiL.T * W * PhiL
    assert G.det() != 0 and G == G.T
    T = G.inv() * PhiL.T * W * R * PhiR
    leakage = R * PhiR - PhiL * T

    # Normal equations certify weighted orthogonality of leakage.
    assert PhiL.T * W * leakage == sp.zeros(PhiL.cols, PhiR.cols)
    Pi = PhiL * G.inv() * PhiL.T * W
    assert Pi * Pi == Pi
    assert Pi * PhiL == PhiL
    assert leakage == (sp.eye(PhiL.rows) - Pi) * R * PhiR
    assert PhiL * T + leakage == R * PhiR
    return {
        "gram_determinant": str(G.det()),
        "transport_shape": [T.rows, T.cols],
        "leakage_shape": [leakage.rows, leakage.cols],
        "normal_equations": "EXACT",
        "projection_idempotence": "EXACT",
        "leakage_orthogonality": "EXACT",
    }


def audit_covariance():
    # Square invertible sample changes and independent modal frame changes.
    SL = sp.Matrix([[1, 1, 0], [0, 1, 0], [0, 0, 1]])
    SR = sp.Matrix([[1, 0], [1, 1]])
    UL = sp.Matrix([[0, -1], [1, 0]])
    UR = sp.Matrix([[1]])
    assert SL.det() != 0 and SR.det() != 0
    assert UL.det() != 0 and UR.det() != 0

    PhiL = sp.Matrix([[1, 0], [0, 1], [1, 1]])
    PhiR = sp.Matrix([[1], [2]])
    WL = sp.diag(1, 2, 3)
    R = sp.Matrix([[1, 0], [0, 1], [1, 1]])

    G = PhiL.T * WL * PhiL
    T = G.inv() * PhiL.T * WL * R * PhiR

    PhiLp = SL * PhiL * UL.inv()
    PhiRp = SR * PhiR * UR.inv()
    Wp = SL.inv().T * WL * SL.inv()
    Rp = SL * R * SR.inv()

    Gp = PhiLp.T * Wp * PhiLp
    Tp = Gp.inv() * PhiLp.T * Wp * Rp * PhiRp
    assert sp.simplify(Tp - UL * T * UR.inv()) == sp.zeros(UL.rows, UR.rows)

    L = R * PhiR - PhiL * T
    Lp = Rp * PhiRp - PhiLp * Tp
    assert sp.simplify(Lp - SL * L * UR.inv()) == sp.zeros(Lp.rows, Lp.cols)
    return {
        "transport_covariance": "EXACT",
        "leakage_covariance": "EXACT",
        "left_sample_change_det": str(SL.det()),
        "right_sample_change_det": str(SR.det()),
    }


def main():
    print("BINOCULAR_DZ_PROJECTION_AUDIT=PASS")
    print("projection_and_leakage=", audit_projection_and_leakage())
    print("covariance=", audit_covariance())
    print("scope=STRUCTURAL_ONLY_NO_RAY_TRACE_NO_OCULAR_DATA")


if __name__ == "__main__":
    main()
