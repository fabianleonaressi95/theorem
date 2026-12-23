#!/usr/bin/env python3
"""Exact provenance audit for the two angles in issue #1581 / P2.

16.4675604... degrees is the standard uniform snub-cube twist angle.
22.5 degrees is the In2Infinity source claim pi/8 for a different, not yet
fully specified square-face rotation.  This audit records formulas,
provenance, and an exact algebraic reason the two cannot be the same
snub-cube twist parameter under the stated conventions.
"""
from __future__ import annotations

import json
from math import atan, degrees, pi, sqrt
from pathlib import Path


def tribonacci_root() -> float:
    lo, hi = 1.0, 2.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid**3 - mid**2 - mid - 1 < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def snub_twist_angle() -> tuple[float, float]:
    t = tribonacci_root()
    theta = atan((t - 1) / (t + 1))
    return theta, degrees(theta)


def cubic_at_1_plus_sqrt2() -> tuple[int, int]:
    """Evaluate t^3-t^2-t-1 at t=1+sqrt(2), returned as (a,b) for a+b*sqrt(2)."""
    # (1+s)^2 = 3+2s and (1+s)^3 = 7+5s.
    cubic = (7, 5)
    square = (3, 2)
    linear = (1, 1)
    one = (1, 0)

    def sub(x, y):
        return (x[0] - y[0], x[1] - y[1])

    def add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    return sub(sub(sub(cubic, square), linear), one)


def audit() -> dict:
    theta, theta_deg = snub_twist_angle()
    angle_22_5 = pi / 8
    angle_22_5_deg = degrees(angle_22_5)
    residue = cubic_at_1_plus_sqrt2()
    return {
        "status": "EXACT_CERTIFICATE",
        "angle_16_4675604": {
            "name": "standard uniform snub-cube twist angle",
            "formula": "theta_snub = atan((t-1)/(t+1)), t^3-t^2-t-1=0, t>1",
            "tribonacci_root_numeric": tribonacci_root(),
            "theta_radians_numeric": theta,
            "theta_degrees_numeric": theta_deg,
            "reported_value_degrees": 16.46756040038636,
            "provenance": [
                "NASA technical polyhedron data report 19960054372",
                "Sandoval-Salazar et al., Mundo Nano 15(29), 2022",
                "Wolfram MathWorld, Snub Cube",
            ],
        },
        "angle_22_5": {
            "name": "In2Infinity reported square-face rotation",
            "formula": "pi/8 = 22.5 degrees under the source's stated convention",
            "theta_degrees_numeric": angle_22_5_deg,
            "provenance": [
                "In2Infinity, Brillouin Zones and the Geometry of Ferromagnetic and Electrically Conductive Waves",
                "In2Infinity, D-orbital Geometry - Part 1",
            ],
            "missing_data": [
                "rotation axis",
                "moving panel set",
                "fixed reference frame",
                "local versus global/octagonal-frame angle",
            ],
        },
        "distinct_third_value": {
            "name": "Gray Jitterbug VE-icosahedron angle",
            "reported_degrees": 22.23875609,
            "note": "Different Jitterbug configuration; included to prevent conflation with pi/8.",
        },
        "relation_test": {
            "difference_degrees": angle_22_5_deg - theta_deg,
            "theta_snub_equals_pi8_iff": "t = 1+sqrt(2)",
            "cubic_at_1_plus_sqrt2_in_Q_sqrt2": {
                "coefficients_a_b_for_a_plus_b_sqrt2": residue,
                "is_zero": residue == (0, 0),
            },
            "conclusion": (
                "Under the standard snub-cube convention, theta_snub is not pi/8: "
                "the equality would force the Tribonacci root to be 1+sqrt(2), "
                "which does not satisfy its cubic."
            ),
        },
        "scope": {
            "proved": [
                "exact formulas and numerical values for both stated angles",
                "the two values differ under the standard snub-cube convention",
                "theta_snub=pi/8 would imply an algebraic contradiction",
            ],
            "not_proved": [
                "the precise geometric meaning of the source's 22.5-degree claim",
                "a common parametric family containing both angles",
                "any kinematic path realizing either angle",
            ],
        },
    }


def main() -> None:
    result = json.dumps(audit(), indent=2, sort_keys=True)
    print(result)
    out = Path("reports/DEVIN1581_P2_ANGLE_PROVENANCE.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(result + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
