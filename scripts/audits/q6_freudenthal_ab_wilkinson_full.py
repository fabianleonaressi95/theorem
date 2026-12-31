#!/usr/bin/env python3
"""Apply the validated exact Wilkinson kernel to the four complete Q6 pencils.

The kernel is run on the full assembled rational matrices, never on principal
submatrices. A zero leading minor is reported as an unsupported case rather
than silently regularized. Successful endpoint counts are checked against the
previously declared A/B crossing pattern.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp
import q6_freudenthal_ab_exact_audit as geometry
import q6_freudenthal_ab_exact_inertia as endpoint
from q6_wilkinson_exact import exact_wilkinson_inertia, ZeroLeadingMinor


def main():
    report = {
        "status": "RUNNING",
        "method": "exact sparse Wilkinson stabilized row elimination over QQ",
        "matrix_scope": "four complete Q6 Freudenthal A/B endpoint pencils",
        "cases": [],
    }
    out = Path("audits")
    out.mkdir(exist_ok=True)
    target_negative = {
        "A_left": 7, "A_right": 6,
        "B_left": 6, "B_right": 7,
    }
    cases = [
        ("A_left", geometry.A, endpoint.EPS[0], endpoint.MU[0]),
        ("A_right", geometry.A, endpoint.EPS[1], endpoint.MU[1]),
        ("B_left", geometry.B, endpoint.EPS[0], endpoint.MU[0]),
        ("B_right", geometry.B, endpoint.EPS[1], endpoint.MU[1]),
    ]
    for label, vectors, eps, mu in cases:
        print(f"ASSEMBLE_FULL {label} eps={eps} mu={mu}", flush=True)
        M, n = endpoint.build_pencil(vectors, eps, mu)
        print(f"WILKINSON_FULL_START {label} dimension={n} "
              f"nnz={len(M.todok())}", flush=True)
        try:
            inertia = exact_wilkinson_inertia(M, progress_interval=50)
        except ZeroLeadingMinor as exc:
            report["status"] = "UNSUPPORTED_ZERO_LEADING_MINOR"
            report["failed_case"] = label
            report["failure"] = str(exc)
            report["completed_cases"] = len(report["cases"])
            (out / "Q6_AB_WILKINSON_FULL_INERTIA.json").write_text(
                json.dumps(report, indent=2) + "\n", encoding="utf-8")
            raise
        case = {
            "label": label,
            "epsilon": str(eps),
            "mu": str(mu),
            "dimension": n,
            "input_nnz": len(M.todok()),
            "inertia": inertia,
            "expected_negative": target_negative[label],
            "negative_count_matches_expected":
                inertia["negative"] == target_negative[label],
        }
        report["cases"].append(case)
        (out / "Q6_AB_WILKINSON_FULL_INERTIA.json").write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(f"WILKINSON_FULL_DONE {label} "
              f"positive={inertia['positive']} negative={inertia['negative']} "
              f"zero={inertia['zero']} swaps={inertia['row_swaps']} "
              f"max_nnz={inertia['max_nnz']}", flush=True)
    assert len(report["cases"]) == 4
    assert all(c["inertia"]["zero"] == 0 for c in report["cases"])
    assert all(c["negative_count_matches_expected"] for c in report["cases"])
    report["status"] = "EXACT_CERTIFICATE"
    report["crossing_uniqueness"] = "OPEN"
    report["scope_note"] = (
        "Exact endpoint inertias only. Existence of a crossing follows by "
        "continuity under a positive-definite metric pencil; uniqueness is "
        "not established by endpoint inertia."
    )
    (out / "Q6_AB_WILKINSON_FULL_INERTIA.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
