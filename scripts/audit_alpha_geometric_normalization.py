"""Reproducible audit of geometric 2/3 and proposed fine-structure estimates.

The script deliberately separates:
- the exact cube/tetrahedron volume partition;
- numerical evaluations of Wyler and two Pellis expressions;
- the algebra of Maxwell-term normalization;
- the missing physical input needed to turn a geometric factor into alpha.

It does not fit a coefficient to CODATA and does not claim to derive alpha.
"""
from __future__ import annotations

import math


ALPHA_INV_CODATA_2022 = 137.035999177
ALPHA_INV_CODATA_U = 0.000000021


def wyler_alpha_inverse() -> float:
    """Wyler's published expression, evaluated in ordinary SI-independent math."""
    alpha = (9.0 / (8.0 * math.pi**4)) * (
        math.pi**5 / (2**4 * math.factorial(5))
    ) ** 0.25
    return 1.0 / alpha


def pellis_golden_alpha_inverse() -> float:
    """Pellis golden-ratio expression recorded in the research notes."""
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    return 360.0 * phi**-2 - 2.0 * phi**-3 + (3.0 * phi)**-5


def pellis_log_alpha_inverse() -> float:
    """Pellis logarithmic expression recorded in the research notes."""
    return (2.0 * 3.0 * 11.0 * 41.0 / 43.0) * math.log(2.0) * math.pi


def cube_partition() -> dict[str, float]:
    """Unit-cube volume split into four corner right tetrahedra and one regular one."""
    corner_total = 4.0 / 6.0
    central_regular_tetrahedron = 1.0 / 3.0
    return {
        "four_corner_tetrahedra_fraction": corner_total,
        "central_regular_tetrahedron_fraction": central_regular_tetrahedron,
        "sum": corner_total + central_regular_tetrahedron,
        "central_edge_over_cube_edge": math.sqrt(2.0),
    }


def relative_error(value: float, reference: float = ALPHA_INV_CODATA_2022) -> float:
    return (value - reference) / reference


def gauge_normalization(q: float, kinetic_coefficient: float) -> dict[str, float]:
    """For S=-(C/4) int F(A)^2 and D=d+i q A, canonicalize A_c=sqrt(C) A.

    Then q_eff=q/sqrt(C), alpha_eff=q_eff^2/(4 pi).
    This exposes that C alone is insufficient: q (charge normalization) is
    independent input unless fixed by a separately specified representation.
    """
    if kinetic_coefficient <= 0:
        raise ValueError("kinetic_coefficient must be positive")
    q_effective = q / math.sqrt(kinetic_coefficient)
    alpha_effective = q_effective**2 / (4.0 * math.pi)
    return {
        "q_input": q,
        "C": kinetic_coefficient,
        "q_effective": q_effective,
        "alpha_effective": alpha_effective,
        "alpha_inverse_effective": 1.0 / alpha_effective if alpha_effective else math.inf,
    }


def audit() -> dict[str, object]:
    cube = cube_partition()
    estimates = {
        "Wyler": wyler_alpha_inverse(),
        "Pellis_golden": pellis_golden_alpha_inverse(),
        "Pellis_log": pellis_log_alpha_inverse(),
    }
    errors = {name: relative_error(value) for name, value in estimates.items()}
    naive_wyler_inverse = estimates["Wyler"] * (3.0 / 2.0) ** 0.25

    # A geometric fraction is not itself a gauge coupling. Show the action
    # normalization map for the illustrative q=1, C=3/2 choice, without
    # presenting it as a physical prediction.
    illustrative = gauge_normalization(q=1.0, kinetic_coefficient=1.5)

    return {
        "reference": {
            "source": "NIST 2022 CODATA",
            "alpha_inverse": ALPHA_INV_CODATA_2022,
            "standard_uncertainty": ALPHA_INV_CODATA_U,
        },
        "cube_partition": cube,
        "estimates_alpha_inverse": estimates,
        "relative_errors_vs_CODATA_2022": errors,
        "pellis_golden_difference_in_standard_uncertainties":
            (estimates["Pellis_golden"] - ALPHA_INV_CODATA_2022) / ALPHA_INV_CODATA_U,
        "pellis_log_difference_in_standard_uncertainties":
            (estimates["Pellis_log"] - ALPHA_INV_CODATA_2022) / ALPHA_INV_CODATA_U,
        "naive_wyler_alpha_inverse_after_multiplying_alpha_by_(2/3)^1/4":
            naive_wyler_inverse,
        "naive_wyler_relative_shift": (naive_wyler_inverse / estimates["Wyler"]) - 1.0,
        "illustrative_gauge_normalization_q1_C3over2": illustrative,
        "derivation_status": "NOT_DERIVED",
        "reason": (
            "The volume fraction 2/3 does not determine the gauge charge q, "
            "the Maxwell kinetic coefficient C, the gauge representation, "
            "or the renormalization scale."
        ),
    }


if __name__ == "__main__":
    report = audit()
    for key, value in report.items():
        print(f"{key}: {value}")
    cube = report["cube_partition"]
    assert math.isclose(cube["sum"], 1.0, rel_tol=0.0, abs_tol=1e-15)
    assert math.isclose(cube["four_corner_tetrahedra_fraction"], 2.0 / 3.0)
    assert math.isclose(cube["central_regular_tetrahedron_fraction"], 1.0 / 3.0)
    assert report["derivation_status"] == "NOT_DERIVED"
