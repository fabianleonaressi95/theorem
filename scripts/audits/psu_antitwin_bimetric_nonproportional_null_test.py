#!/usr/bin/env python3
"""Exact-form algebraic audit of the HR interaction radial null contraction.

Convention: T_int^mu_nu = -m^2 M_eff^2 V^mu_nu, with
V_i = sum_n (-1)^n beta_n e_n(X with eigenvalue i omitted).
This checks an algebraic identity for a diagonal spherical X; it does not
solve the bimetric equations or derive the coefficients from PSU.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def elementary_symmetric(values: tuple[float, ...], degree: int) -> float:
    if degree == 0:
        return 1.0
    if degree < 0 or degree > len(values):
        return 0.0
    import itertools
    total = 0.0
    for subset in itertools.combinations(values, degree):
        product = 1.0
        for value in subset:
            product *= value
        total += product
    return total


def interaction_eigenvalue(
    omitted_index: int, eigenvalues: tuple[float, float, float, float],
    beta: tuple[float, float, float, float, float]
) -> float:
    remaining = tuple(x for i, x in enumerate(eigenvalues) if i != omitted_index)
    return sum(
        ((-1.0) ** n) * beta[n] * elementary_symmetric(remaining, n)
        for n in range(5)
    )


def radial_null_contraction(
    x_t: float, x_l: float, x_omega: float,
    beta: tuple[float, float, float, float, float],
    m2_meff2: float = 1.0,
) -> float:
    """T^r_r - T^t_t for g+ orthonormal radial null k, under stated convention."""
    if min(x_t, x_l, x_omega, m2_meff2) <= 0:
        raise ValueError("principal-root eigenvalues and m2_meff2 must be positive")
    x = (x_t, x_l, x_omega, x_omega)
    v_t = interaction_eigenvalue(0, x, beta)
    v_l = interaction_eigenvalue(1, x, beta)
    return -m2_meff2 * (v_l - v_t)


def closed_form_radial_null_contraction(
    x_t: float, x_l: float, x_omega: float,
    beta: tuple[float, float, float, float, float],
    m2_meff2: float = 1.0,
) -> float:
    c = -beta[1] + 2.0 * beta[2] * x_omega - beta[3] * x_omega**2
    return -m2_meff2 * (x_t - x_l) * c


def audit() -> dict:
    beta = (0.0, -1.0, 0.0, 0.0, 0.0)
    cases = [
        {"x_t": 1.0, "x_l": 1.0, "x_omega": 1.0},
        {"x_t": 2.0, "x_l": 1.0, "x_omega": 1.0},
        {"x_t": 1.0, "x_l": 2.0, "x_omega": 1.0},
        {"x_t": 2.0, "x_l": 1.0, "x_omega": 2.0},
    ]
    rows = []
    max_identity_residual = 0.0
    for case in cases:
        args = (case["x_t"], case["x_l"], case["x_omega"], beta)
        direct = radial_null_contraction(*args)
        closed = closed_form_radial_null_contraction(*args)
        max_identity_residual = max(max_identity_residual, abs(direct - closed))
        rows.append({**case, "Tkk": direct})
    return {
        "status": "EXACT_ALGEBRAIC_IDENTITY_NUMERICALLY_CROSS_CHECKED",
        "convention": "T_int^mu_nu = -m^2 M_eff^2 V^mu_nu",
        "physical_metric": "g_plus",
        "principal_square_root_eigenvalues": ["x_t", "x_l", "x_omega", "x_omega"],
        "formula": "T_kk = -m^2 M_eff^2 (x_t-x_l) (-beta_1 + 2 beta_2 x_omega - beta_3 x_omega^2)",
        "negative_sign_condition": "(x_t-x_l) * (-beta_1 + 2 beta_2 x_omega - beta_3 x_omega^2) > 0",
        "illustrative_beta": list(beta),
        "illustrative_cases": rows,
        "max_direct_vs_closed_form_residual": max_identity_residual,
        "not_established": [
            "bimetric field-equation solution",
            "radial profiles x_t(l), x_l(l), x_omega(l)",
            "PSU derivation of beta coefficients",
            "regular two-ended throat",
            "absence of ghosts, gradient instabilities or strong coupling",
            "that the interaction stress alone is the complete physical source",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
