#!/usr/bin/env python3
"""Dossier 22: Kaniadakis spectral transform of the B7 Dirac-Hodge operator.

Uses only the Python standard library. The BBGN deformation parameter in the
input sweep and the Kaniadakis parameter are independent variables.
"""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "audits" / "B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json"
OUTPUT = ROOT / "audits" / "B7_KANIADAKIS_SPECTRAL_DEFORMATION.json"

KAPPA_K_VALUES = (0.0, 0.2, 0.5, 0.8)
TIME_SCALE = 1.0


def log_exp_kaniadakis(x: float, kappa: float) -> float:
    """Return log(exp_kappa(x)), using the continuous kappa=0 limit."""
    if kappa == 0.0:
        return x
    return math.asinh(kappa * x) / kappa


def transformed_gap(lam: float, kappa: float, time_scale: float) -> float:
    if lam <= 0.0 or kappa < 0.0 or time_scale <= 0.0:
        raise ValueError("Require lambda>0, kappa_K>=0 and t>0")
    log_value = log_exp_kaniadakis(-time_scale * lam, kappa)
    return -math.expm1(log_value)


def summarize_sweep(source: dict, key: str) -> dict:
    rows = source[key]["sweep"]
    assert rows
    assert all(row["rank_A"] == 42 for row in rows)
    lambdas = [row["lambda_min_Delta1"] for row in rows]
    assert all(value > 0.0 for value in lambdas)
    transformed = {}
    for kappa in KAPPA_K_VALUES:
        gaps = [transformed_gap(value, kappa, TIME_SCALE) for value in lambdas]
        assert all(0.0 < value < 1.0 for value in gaps)
        transformed[str(kappa)] = {
            "kappa_K": kappa,
            "gap_samples": [round(value, 12) for value in gaps],
            "sampled_min_gap": round(min(gaps), 12),
            "positive_at_all_samples": True,
            "scope": "NUMERIC_TRANSFORM_OF_DOSSIER19_SAMPLES",
        }
    return {
        "label": source[key]["label"],
        "bbgn_kappa_samples": [row["kappa"] for row in rows],
        "lambda_min_AstarA_samples": lambdas,
        "sample_count": len(rows),
        "kappa_K_grid": list(KAPPA_K_VALUES),
        "time_scale": TIME_SCALE,
        "transformed_gaps": transformed,
        "rank_status": "NUMERIC_AT_FINITE_BBGN_SAMPLES",
    }


def audit() -> dict:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    assert all(row["rank_A"] == 42 for row in source["regimes"])
    return {
        "audit": "B7_KANIADAKIS_SPECTRAL_DEFORMATION",
        "operator": {
            "A_shape": [46, 42],
            "H": "A A^T",
            "H_shape": [46, 46],
            "conditional_rank_H": 42,
            "conditional_kernel_dimension_H": 4,
        },
        "definition": {
            "exp_kappa": "exp(asinh(kappa_K*x)/kappa_K), with exp_0(x)=exp(x)",
            "G": "I - exp_kappa_K(-t H)",
            "gap": "1 - exp_kappa_K(-t*lambda_min_positive(H))",
            "kappa_K_grid": list(KAPPA_K_VALUES),
            "time_scale": TIME_SCALE,
        },
        "theorem": {
            "kernel_preserved": True,
            "rank_preserved": True,
            "zero_modes_if_rank_A_42": 4,
            "gap_positive_if_rank_A_42": True,
            "status": "PROVED_CONDITIONALLY_ON_RANK_42",
        },
        "source_dossier19": {
            "file": "audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json",
            "flat_rank_certificate": source["flat_exact_rational_rank"],
            "finite_regimes_rank42": len(source["regimes"]),
            "scope": "FLAT_EXACT_CERTIFICATE / OTHER_REGIMES_NUMERIC",
        },
        "sweeps": {
            "bgtd_LC": summarize_sweep(source, "kappa_sweep_bgtd_LC"),
            "bgtd_apex_anti": summarize_sweep(source, "kappa_sweep_apex_anti"),
        },
        "limitations": {
            "continuous_BBGN_rank": "OPEN",
            "monotonicity_in_kappa_K": "NOT_CLAIMED",
            "semigroup_for_nonzero_kappa_K": "GENERALLY_FALSE",
            "torsion_defect_identity": "OPEN",
            "note": (
                "The Kaniadakis parameter kappa_K is independent of the "
                "BBGN sweep parameter. Finite samples do not certify a "
                "continuous rank or gap bound."
            ),
        },
    }


def main() -> None:
    payload = audit()
    OUTPUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUTPUT)
    print("Theorem:", payload["theorem"]["status"])
    for regime, result in payload["sweeps"].items():
        print(regime, "samples=", result["sample_count"])
        for kappa, row in result["transformed_gaps"].items():
            print("  kappa_K=", kappa, "sampled_min_gap=", row["sampled_min_gap"])


if __name__ == "__main__":
    main()
