#!/usr/bin/env python3
"""T339: robustness audit for the T338 local continuation.

Runs the same five-step T323/T335 continuation under controlled changes to
predictor step size and finite-difference Jacobian scale. This is a numerical
sensitivity check, not an exact rank or integrability proof.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

# Direct script execution places scripts/audits, not the repository root,
# on sys.path. Add the root explicitly so the namespace-package import is stable.
REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from scripts.audits import t338_integrated_tangent_continuation as t338

CASES = (
    {"name": "baseline", "step_size": 1.0e-4, "jac_eps": 2.0e-6},
    {"name": "half_step", "step_size": 5.0e-5, "jac_eps": 2.0e-6},
    {"name": "double_step", "step_size": 2.0e-4, "jac_eps": 2.0e-6},
    {"name": "half_jacobian_epsilon", "step_size": 1.0e-4, "jac_eps": 1.0e-6},
    {"name": "double_jacobian_epsilon", "step_size": 1.0e-4, "jac_eps": 4.0e-6},
)


def run_case(case):
    t338.STEP_SIZE = case["step_size"]
    t338.JAC_EPS = case["jac_eps"]
    report = t338.audit()
    if report["status"] != "PASS":
        raise AssertionError(f'{case["name"]}: T338 audit returned {report["status"]}')
    if report["body_count"] != 20 or report["revolute_incidence_count"] != 24:
        raise AssertionError(f'{case["name"]}: T323 model cardinalities changed')
    if report["scalar_constraint_count"] != 120 or report["step_count"] != 5:
        raise AssertionError(f'{case["name"]}: incomplete continuation')
    if report["final_constraint_inf_norm"] >= t338.CONSTRAINT_TOL:
        raise AssertionError(f'{case["name"]}: final constraint residual too large')
    if report["total_T335_witness_change"] <= 1.0e-7:
        raise AssertionError(f'{case["name"]}: witness change not robustly positive')
    return {
        "case": case["name"],
        "step_size": case["step_size"],
        "jacobian_epsilon": case["jac_eps"],
        "initial_constraint_inf_norm": report["initial_constraint_inf_norm"],
        "final_constraint_inf_norm": report["final_constraint_inf_norm"],
        "total_T335_witness_change": report["total_T335_witness_change"],
        "minimum_step_witness_increment": min(
            row["witness_distance_increment"] for row in report["steps"]
        ),
        "maximum_newton_corrections": max(
            row["newton_correction_iterations"] for row in report["steps"]
        ),
        "ranks": sorted({row["jacobian_rank_at_predictor"] for row in report["steps"]}),
    }


def audit():
    results = [run_case(case) for case in CASES]
    if any(row["ranks"] != [113] for row in results):
        raise AssertionError("effective numerical rank was not stable at 113")
    if any(row["minimum_step_witness_increment"] <= 1.0e-9 for row in results):
        raise AssertionError("a continuation step failed the positive-increment test")
    return {
        "status": "PASS",
        "audit": "T339 continuation robustness",
        "cases": results,
        "case_count": len(results),
        "epistemic_status": (
            "NUMERIC_SENSITIVITY_AUDIT; FIVE_FINITE_DIFFERENCE_CONFIGURATIONS; "
            "NOT AN EXACT RANK OR INTEGRABILITY PROOF; "
            "NO GLOBAL COMPONENT OR M_O_TO_M_T CLAIM"
        ),
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T339 continuation robustness failed")
