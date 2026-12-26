#!/usr/bin/env python3
"""Dossier 23: polar Kaniadakis deformation of a rectangular operator."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "audits" / "B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json"
OUTPUT = ROOT / "audits" / "B7_KANIADAKIS_RECTANGULAR_OPERATOR.json"
KAPPA_K_VALUES = (0.0, 0.2, 0.5, 0.8)
TIME_SCALE = 1.0


def log_exp_k(x: float, kappa: float) -> float:
    return x if kappa == 0.0 else math.asinh(kappa * x) / kappa


def transformed_singular_gap(lambda_min: float, kappa: float) -> float:
    if lambda_min <= 0.0 or kappa < 0.0:
        raise ValueError("Require lambda_min>0 and kappa_K>=0")
    log_value = log_exp_k(-TIME_SCALE * lambda_min, kappa)
    return math.sqrt(-math.expm1(log_value))


def summarize(source: dict, key: str) -> dict:
    rows = source[key]["sweep"]
    assert len(rows) == 10
    assert all(row["rank_A"] == 42 and row["lambda_min_Delta1"] > 0 for row in rows)
    results = {}
    for kappa in KAPPA_K_VALUES:
        gaps = [
            transformed_singular_gap(row["lambda_min_Delta1"], kappa)
            for row in rows
        ]
        assert all(0.0 < gap < 1.0 for gap in gaps)
        results[str(kappa)] = {
            "kappa_K": kappa,
            "minimum_singular_gap_samples": [round(x, 12) for x in gaps],
            "sampled_minimum": round(min(gaps), 12),
            "positive_and_below_one": True,
        }
    return {
        "label": source[key]["label"],
        "bbgn_kappa_samples": [row["kappa"] for row in rows],
        "lambda_min_AstarA_samples": [row["lambda_min_Delta1"] for row in rows],
        "kappa_K_grid": list(KAPPA_K_VALUES),
        "time_scale": TIME_SCALE,
        "transformed": results,
        "scope": "NUMERIC_FINITE_SAMPLES",
    }


def audit() -> dict:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    return {
        "audit": "B7_KANIADAKIS_RECTANGULAR_OPERATOR",
        "construction": {
            "A_shape": [46, 42],
            "polar_decomposition": "A=U(A^T A)^(1/2)",
            "deformed_operator": "A_kappa,t=U*g_kappa,t(A^T A)^(1/2)",
            "g": "1-exp_kappa_K(-t*lambda)",
            "kappa_BBGN_and_kappa_K_independent": True,
        },
        "theorem": {
            "if_rank_A_42": {
                "rank_deformed_A": 42,
                "kernel_dimension": 0,
                "cokernel_dimension": 4,
                "image_preserved": True,
                "kernel_preserved": True,
                "transpose_index": 4,
                "minimum_singular_value": "sqrt(1-exp_kappa_K(-t*sigma_min(A)^2))",
            },
            "status": "PROVED_CONDITIONALLY_ON_FULL_COLUMN_RANK_OF_INPUT_A",
        },
        "source_dossier19": {
            "flat_exact_rank_certificate": source["flat_exact_rational_rank"],
            "finite_regimes_rank42": sum(row["rank_A"] == 42 for row in source["regimes"]),
            "scope": "FLAT_EXACT_CERTIFICATE / OTHER_REGIMES_NUMERIC",
        },
        "sweeps": {
            "bgtd_LC": summarize(source, "kappa_sweep_bgtd_LC"),
            "bgtd_apex_anti": summarize(source, "kappa_sweep_apex_anti"),
        },
        "limitations": {
            "continuous_rank_of_original_BBGN_family": "OPEN",
            "D1D0_defect_compatibility": "OPEN",
            "torsion_relation": "OPEN",
        },
    }


def main() -> None:
    result = audit()
    OUTPUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("WROTE:", OUTPUT)
    print("Theorem:", result["theorem"]["status"])
    for name, regime in result["sweeps"].items():
        print(name)
        for kappa, values in regime["transformed"].items():
            print("  kappa_K=", kappa, "sampled min gap=", values["sampled_minimum"])


if __name__ == "__main__":
    main()
