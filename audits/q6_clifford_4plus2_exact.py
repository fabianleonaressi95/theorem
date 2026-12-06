#!/usr/bin/env python3
"""Exact SymPy verification of the algebraic Cl(6) = Cl(4) tensor Cl(2) model.

This verifies a Clifford-module factorization only. It does not assert that the
4+2 split is invariant under the geometric A5 action (it is not; see the
separate Q6 A5 stabilizer audit).
"""
from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def pauli():
    one = sp.Integer(1)
    zero = sp.Integer(0)
    return (
        sp.Matrix([[zero, one], [one, zero]]),
        sp.Matrix([[zero, -sp.I], [sp.I, zero]]),
        sp.Matrix([[one, zero], [zero, -one]]),
    )


def build_gamma():
    s1, s2, s3 = pauli()
    eye2 = sp.eye(2)
    eye4 = sp.eye(4)
    gamma4 = (
        sp.kronecker_product(s1, eye2),
        sp.kronecker_product(s2, eye2),
        sp.kronecker_product(s3, s1),
        sp.kronecker_product(s3, s2),
    )
    gamma6 = tuple(
        sp.kronecker_product(g, s3) for g in gamma4
    ) + (
        sp.kronecker_product(eye4, s1),
        sp.kronecker_product(eye4, s2),
    )
    return gamma4, gamma6


def run_audit():
    gamma4, gamma6 = build_gamma()
    eye4, eye8 = sp.eye(4), sp.eye(8)

    cl4_checks = {}
    for i, gi in enumerate(gamma4):
        for j, gj in enumerate(gamma4):
            target = 2 * eye4 if i == j else sp.zeros(4)
            cl4_checks[f"cl4_{i+1}_{j+1}"] = gi * gj + gj * gi == target

    cl6_checks = {}
    for i, gi in enumerate(gamma6):
        for j, gj in enumerate(gamma6):
            target = 2 * eye8 if i == j else sp.zeros(8)
            cl6_checks[f"cl6_{i+1}_{j+1}"] = gi * gj + gj * gi == target

    hermitian_checks = {
        f"Gamma_{i+1}_hermitian": g.conjugate().T == g
        for i, g in enumerate(gamma6)
    }
    product = sp.eye(8)
    for g in gamma6:
        product = product * g
    chirality = sp.simplify(sp.I * product)
    chirality_checks = {
        "Gamma_star_hermitian": chirality.conjugate().T == chirality,
        "Gamma_star_squared_identity": chirality * chirality == eye8,
        "Gamma_star_trace_zero": sp.trace(chirality) == 0,
        "Gamma_star_anticommutes_all_generators": all(
            chirality * g + g * chirality == sp.zeros(8) for g in gamma6
        ),
        "positive_chirality_rank_four": ((eye8 + chirality) / 2).rank() == 4,
        "negative_chirality_rank_four": ((eye8 - chirality) / 2).rank() == 4,
    }
    checks = {
        **cl4_checks,
        **cl6_checks,
        **hermitian_checks,
        **chirality_checks,
    }
    return {
        "classification": "EXACT_CLIFFORD_MODULE_IDENTITY_OVER_Q_I",
        "factorization": "C^8 = C^4 tensor C^2; Gamma_a=gamma_a tensor sigma_3; Gamma_5=I_4 tensor sigma_1; Gamma_6=I_4 tensor sigma_2",
        "arithmetic": "exact SymPy matrices over Q(i); no floating-point tolerances",
        "dimensions": {"Cl4_module": 4, "Cl6_module": 8, "chirality_sectors": [4, 4]},
        "checks": checks,
        "check_count": len(checks),
        "pass": all(checks.values()),
        "epistemic_boundary": [
            "This is an algebraic Euclidean Clifford representation identity.",
            "It does not make the 4+2 split invariant under the geometric A5 action.",
            "The A5-adapted geometric carrier decomposition is the T121 3+3-prime split.",
            "It does not select Lorentzian signature, physical time, or a continuum 3+1 operator."
        ],
    }


def main():
    result = run_audit()
    output = Path("audits/Q6_CLIFFORD_4PLUS2_EXACT_AUDIT.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if not result["pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
