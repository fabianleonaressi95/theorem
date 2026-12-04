"""Rational stereographic coordinates for the Stachel Case-3 spherical normals.

For t=tan(theta/2)>0, define
  A=(0,0,1), B=(2 sqrt(2)/3,0,1/3),
  C(t)=(2 sqrt(2)(1-t^2)/(3(1+t^2)),
        4 sqrt(2)t/(3(1+t^2)), 1/3),
  D(t)=(4 sqrt(2)/(t^2+9), 4 sqrt(2)t/(t^2+9),
        (t^2-7)/(t^2+9)).

These are rational functions over Q(sqrt(2)). Direct algebra gives
|A|=|B|=|C|=|D|=1 and
A.B=A.C=C.D=D.B=1/3.
The sign in D(t) is the same continuous branch used by
audit_vesica_jitterbug_stachel_case3_graph.configuration for 0<theta<pi.

The two Case-3 quadrilaterals are parameterized independently by t_C,t_D:
(A,B,C(t_C),D(t_C),C(t_D),D(t_D)).
This removes arccos/atan2 from the spherical-normal dependence and provides
an algebraic parameterization for subsequent exact metric elimination.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_stachel_case3_graph import (
    configuration as trigonometric_configuration,
    GRAPH_EDGES,
    COS_BAR,
)
from scripts.audit_vesica_jitterbug_case3_panel_lift import assemble_from_normals


SQRT2 = float(np.sqrt(2.0))


def four_bar_nodes(t: float) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return A,B,C(t),D(t) on the selected rational spherical branch."""
    t = float(t)
    if not np.isfinite(t) or t <= 0.0:
        raise ValueError("stereographic parameter t must be finite and positive")
    den_c = 1.0 + t * t
    den_d = 9.0 + t * t
    a = np.array([0.0, 0.0, 1.0])
    b = np.array([2.0 * SQRT2 / 3.0, 0.0, 1.0 / 3.0])
    c = np.array([
        2.0 * SQRT2 * (1.0 - t * t) / (3.0 * den_c),
        4.0 * SQRT2 * t / (3.0 * den_c),
        1.0 / 3.0,
    ])
    d = np.array([
        4.0 * SQRT2 / den_d,
        4.0 * SQRT2 * t / den_d,
        (t * t - 7.0) / den_d,
    ])
    return a, b, c, d


def rational_configuration(t_c: float, t_d: float) -> np.ndarray:
    """Return the six Case-3 normals in A,B,C,D,E,F order."""
    a, b, c, d = four_bar_nodes(t_c)
    _a, _b, e, f = four_bar_nodes(t_d)
    return np.asarray([a, b, c, d, e, f], dtype=float)


def rational_panel_data(t_c: float, t_d: float) -> dict:
    """Assemble the original 8-panel/12-joint constraints from rational normals."""
    return assemble_from_normals(rational_configuration(t_c, t_d))


def audit(samples: int = 17) -> dict:
    if samples < 1:
        raise ValueError("samples must be positive")
    values = np.linspace(0.35, 2.2, int(samples))
    sphere_errors = []
    bar_errors = []
    branch_errors = []
    for theta in values:
        t = float(np.tan(theta / 2.0))
        a, b, c, d = four_bar_nodes(t)
        sphere_errors.extend(abs(float(v @ v) - 1.0) for v in (a, b, c, d))
        bar_errors.extend(abs(float(x @ y) - COS_BAR)
                          for x, y in ((a, b), (a, c), (c, d), (d, b)))
        trig = trigonometric_configuration(theta, theta)
        rat = rational_configuration(t, t)
        branch_errors.append(float(np.max(np.abs(trig - rat))))

    # Also check independent quadrilateral parameters against all seven
    # quotient-graph bars, including the shared A-B bar.
    pair_bar_errors = []
    for tc in values:
        for td in values:
            points = rational_configuration(
                float(np.tan(tc / 2.0)), float(np.tan(td / 2.0))
            )
            pair_bar_errors.extend(
                abs(float(points[i] @ points[j]) - COS_BAR)
                for i, j in GRAPH_EDGES
            )

    max_sphere = max(sphere_errors, default=0.0)
    max_bar = max(bar_errors + pair_bar_errors, default=0.0)
    max_branch = max(branch_errors, default=0.0)
    passed = max_sphere < 2e-14 and max_bar < 2e-14 and max_branch < 2e-14
    return {
        "status": "PASS" if passed else "FAIL",
        "parameter": "t = tan(theta/2), t > 0",
        "field": "Q(sqrt(2))",
        "rational_nodes": {
            "A": "(0, 0, 1)",
            "B": "(2 sqrt(2)/3, 0, 1/3)",
            "C(t)": "(2 sqrt(2)(1-t^2)/(3(1+t^2)), 4 sqrt(2)t/(3(1+t^2)), 1/3)",
            "D(t)": "(4 sqrt(2)/(t^2+9), 4 sqrt(2)t/(t^2+9), (t^2-7)/(t^2+9))",
        },
        "checks": {
            "theta_samples": int(samples),
            "independent_parameter_pairs": int(samples) ** 2,
            "max_unit_sphere_residual": max_sphere,
            "max_spherical_bar_dot_residual": max_bar,
            "max_difference_from_existing_trigonometric_branch": max_branch,
        },
        "epistemic_status": "ALGEBRAIC_RATIONAL_PARAMETERIZATION; FLOATING_POINT_REGRESSION_CHECKED",
        "interpretation": (
            "The spherical normal family is expressed by rational functions "
            "of t_C,t_D over Q(sqrt(2)); the existing arccos/atan2 construction "
            "is retained only as an independent branch comparison. This creates "
            "an algebraic route to the reduced metric equations but does not "
            "yet solve or certify their nondegenerate feasibility."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=17)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = audit(args.samples)
    rendered = json.dumps(report, indent=2)
    print(rendered)
    if args.output:
        args.output.write_text(rendered + "\\n", encoding="utf-8")
    if report["status"] != "PASS":
        raise SystemExit("Case-3 rational spherical parameterization failed")


if __name__ == "__main__":
    main()
