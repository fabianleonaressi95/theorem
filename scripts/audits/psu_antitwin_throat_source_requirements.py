#!/usr/bin/env python3
"""Necessary source conditions for replacing Ellis phantom matter by PSU/Anti-Twin.

This is an inverse Einstein-source audit. It does NOT invent a PSU Lagrangian:
it computes the effective stress tensor required by the fixed Ellis geometry
and exposes the precise condition any proposed PSU action must reproduce.
"""
from __future__ import annotations

import json
import math
from pathlib import Path


def required_source(l: float, b: float, G_newton: float = 1.0) -> dict[str, float]:
    if b <= 0 or G_newton <= 0:
        raise ValueError("b and Newton's constant must be positive")
    r2 = l * l + b * b
    r4 = r2 * r2
    scale = b * b / (8.0 * math.pi * G_newton * r4)
    rho = -scale
    p_radial = -scale
    p_tangential = scale
    return {
        "areal_radius": math.sqrt(r2),
        "rho": rho,
        "p_radial": p_radial,
        "p_tangential": p_tangential,
        "einstein_orthonormal_00": 8.0 * math.pi * G_newton * rho,
        "einstein_orthonormal_11": 8.0 * math.pi * G_newton * p_radial,
        "einstein_orthonormal_22": 8.0 * math.pi * G_newton * p_tangential,
        "radial_null_contraction": rho + p_radial,
        "tangential_null_contraction": rho + p_tangential,
        "radial_nec_margin": rho + p_radial,
    }


def canonical_scalar_null_contraction(phi_dot_along_null: float) -> float:
    """For a minimally coupled canonical scalar, T_kk=(k.grad phi)^2."""
    return phi_dot_along_null * phi_dot_along_null


def phantom_scalar_null_contraction(phi_dot_along_null: float, G_newton: float = 1.0) -> float:
    """Reversed-kinetic scalar in the 1/(16*pi*G) action convention."""
    return -(phi_dot_along_null * phi_dot_along_null) / (4.0 * math.pi * G_newton)


def audit() -> dict:
    b = 1.0
    samples = [-10.0, -2.0, -1.0, 0.0, 1.0, 2.0, 10.0]
    rows = [required_source(l, b) for l in samples]
    phi_prime = lambda l: b / (l * l + b * b)
    phantom_null = [phantom_scalar_null_contraction(phi_prime(l)) for l in samples]
    expected_null = [x["radial_null_contraction"] for x in rows]
    matching_error = max(abs(a - c) for a, c in zip(phantom_null, expected_null))
    canonical_null = [canonical_scalar_null_contraction(phi_prime(l)) for l in samples]
    min_canonical = min(canonical_null)
    min_required = min(expected_null)
    if not math.isclose(matching_error, 0.0, abs_tol=1e-14):
        raise AssertionError("phantom scalar does not reproduce the required radial null source")
    if not min_required < 0.0 or min_canonical < 0.0:
        raise AssertionError("NEC sign test failed")
    throat = required_source(0.0, b)
    return {
        "schema": "psu-antitwin-throat-source-requirements-v1",
        "epistemic_status": {
            "ellis_required_effective_stress_tensor": "EXACT_ANALYTIC_INVERSE_SOURCE",
            "radial_nec_violation": "EXACT",
            "canonical_minimally_coupled_sector_no_go": "EXACT_CONDITIONAL_ON_NEC",
            "phantom_scalar_reconstruction": "EXACT_KNOWN_SOURCE",
            "psu_antitwin_source_realization": "OPEN_NO_ACTION_OR_FIELD_EQUATIONS_SPECIFIED"
        },
        "background": {
            "metric": "ds^2=-c^2*dt^2+dl^2+(l^2+b^2)*dOmega_2^2",
            "lapse": 1,
            "areal_radius": "r(l)=sqrt(l^2+b^2)",
            "throat_conditions": {
                "r0": "b",
                "r_prime_0": 0,
                "r_second_0": "1/b"
            }
        },
        "required_orthonormal_stress_tensor": {
            "rho": "-b^2/(8*pi*G*(l^2+b^2)^2)",
            "p_radial": "-b^2/(8*pi*G*(l^2+b^2)^2)",
            "p_tangential": "+b^2/(8*pi*G*(l^2+b^2)^2)",
            "radial_null_contraction": "-b^2/(4*pi*G*(l^2+b^2)^2)",
            "tangential_null_contraction": "0"
        },
        "throat_values_b_equals_1_G_equals_1": throat,
        "control_sources": {
            "canonical_minimally_coupled_scalar": "T_kk=(k^mu partial_mu phi)^2 >= 0; cannot by itself reproduce the required negative radial T_kk",
            "phantom_scalar": "T_kk=-(k^mu partial_mu phi)^2; phi=atan(l/b) reproduces the required radial null contraction"
        },
        "two_sheet_constraints": {
            "background_exchange": "l -> -l",
            "metric_parity": "even",
            "required_stress_tensor_parity": "even",
            "radial_null_contraction_parity": "even",
            "source_split": "T_even=(T_plus+J_pullback(T_minus))/2; T_odd=(T_plus-J_pullback(T_minus))/2",
            "symmetric_background_requirement": "T_odd must vanish on an exactly exchange-symmetric solution, or be balanced by other sectors"
        },
        "psu_source_acceptance_criteria": [
            "Specify a covariant four-dimensional (or explicitly higher-dimensional) action S_PSU[g, fields, connection].",
            "Vary it with respect to the metric to obtain T_mu_nu^PSU; do not postulate T_mu_nu from the desired answer.",
            "Derive field equations and a regular two-ended solution with positive lapse and r(0)=b, r'(0)=0, r''(0)>0.",
            "Show T_mu_nu^PSU k^mu k^nu = -b^2/(4*pi*G*(l^2+b^2)^2) at the throat, including all interaction and geometric terms.",
            "Demonstrate conservation (or the correct modified-gravity identity), Anti-Twin exchange parity, and perturbative stability.",
            "If using modified gravity, identify the effective gravitational coupling and check it does not become negative or singular."
        ],
        "numerical_checks": {
            "radial_samples": len(samples),
            "phantom_vs_required_radial_null_max_abs_error": matching_error,
            "canonical_scalar_null_minimum": min_canonical,
            "required_radial_null_maximum": max(expected_null),
            "all_checks_pass": True
        },
        "conclusion": "The fixed Ellis throat demands negative radial null energy. Any PSU replacement must derive this from its action or from explicitly identified modified-gravity terms. The current g_plus/minus sheet notation and discrete Q6 connection certificate do not yet define such an action or stress tensor.",
        "warning": "No PSU source, wormhole solution, or stability result is claimed."
    }


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
