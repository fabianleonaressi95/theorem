"""Screen generic Stachel Case-3 graph configurations before nonlinear panel lifting.

This is deliberately a *necessary-condition screen*: it samples the explicit
two-parameter spherical graph family, verifies the seven bar constraints and
the 24x44 panel-plane incidence assembly, and rejects accidental coincidences
among the six quotient normals. It does not solve the 24 quadratic panel metric
constraints and therefore never labels a sample a static mechanical lift.
"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

import numpy as np

# Support both direct execution (python scripts/<file>.py) and package imports
# (from scripts.<module> import ...). Direct execution puts scripts/, not the
# repository root, on sys.path; the sibling modules use scripts.* imports.
_REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(_REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPOSITORY_ROOT))

from scripts.audit_vesica_jitterbug_stachel_case3_graph import (
    configuration, spherical_jacobian, GRAPH_EDGES, COS_BAR,
)
from scripts.audit_vesica_jitterbug_case3_panel_lift import assemble

DEFAULT_GRID = (0.35, 0.8, 1.25, 1.7, 2.2)


def screen(theta_c_values=DEFAULT_GRID, theta_d_values=DEFAULT_GRID,
           separation_tol=1e-6):
    samples = []
    rejected = []
    for tc in theta_c_values:
        for td in theta_d_values:
            try:
                points = configuration(float(tc), float(td))
            except ValueError as exc:
                rejected.append({"theta_C": float(tc), "theta_D": float(td),
                                 "reason": str(exc)})
                continue
            dots = np.clip(points @ points.T, -1.0, 1.0)
            angles = np.arccos(dots[np.triu_indices(6, 1)])
            min_angle = float(np.min(angles))
            J, _ = spherical_jacobian(points)
            graph_rank = int(np.linalg.matrix_rank(J, tol=1e-10))
            panel = assemble(float(tc), float(td))
            bar_error = max(abs(float(points[i] @ points[j]) - COS_BAR)
                            for i, j in GRAPH_EDGES)
            record = {
                "theta_C": float(tc), "theta_D": float(td),
                "minimum_distinct_node_angle_rad": min_angle,
                "graph_jacobian_rank": graph_rank,
                "panel_plane_matrix_rank": int(panel["plane_rank"]),
                "panel_plane_matrix_shape": list(panel["plane_matrix"].shape),
                "max_quotient_bar_cosine_residual": float(bar_error),
                "all_six_quotient_normals_distinct": min_angle > separation_tol,
                "static_panel_metric_feasibility": "NOT_TESTED",
            }
            samples.append(record)
    generic = [s for s in samples if s["all_six_quotient_normals_distinct"]
               and s["graph_jacobian_rank"] == 7
               and s["panel_plane_matrix_rank"] == 24
               and s["max_quotient_bar_cosine_residual"] < 1e-10]
    return {
        "status": "PASS" if generic else "FAIL",
        "grid": {"theta_C": list(map(float, theta_c_values)),
                 "theta_D": list(map(float, theta_d_values))},
        "counts": {"evaluated": len(samples), "invalid_graph_branch": len(rejected),
                   "generic_graph_and_incidence_samples": len(generic)},
        "generic_samples": generic,
        "samples": samples,
        "rejected": rejected,
        "interpretation": (
            "PASS establishes that non-special Case-3 graph points exist with six "
            "distinct quotient normals, full seven-row graph Jacobian rank, and a "
            "full-row-rank 24x44 plane-incidence system. It does NOT establish a "
            "static rigid-panel lift: the 24 quadratic unit-edge equations remain "
            "unsolved, and no 20-body/24-revolute Jacobian is computed here."
        ),
        "next_gate": (
            "Solve the 24 quadratic panel metric constraints over the plane-incidence "
            "affine nullspace for each generic sample; only feasible solutions may "
            "be passed to the nonlinear 20-body DAP closure and second-order audit."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grid", type=int, default=5)
    args = parser.parse_args()
    values = np.linspace(0.35, 2.2, max(2, args.grid))
    report = screen(values, values)
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("No generic Case-3 graph/incidence samples found")


if __name__ == "__main__":
    main()
