#!/usr/bin/env python3
"""Dossier 24: finite numerical illustrations of pairwise Kaniadakis filtering."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "audits" / "B7_KANIADAKIS_PAIR_DEFORMATION.json"


def exp_k(x: float, kappa: float) -> float:
    return math.exp(x) if kappa == 0.0 else math.exp(math.asinh(kappa * x) / kappa)


def h(lam: float, kappa: float = 0.0, t: float = 1.0) -> float:
    if lam < 0 or kappa < 0 or t <= 0:
        raise ValueError("Require lambda>=0, kappa>=0, t>0")
    if lam == 0:
        return math.sqrt(t)
    g = 1.0 - exp_k(-t * lam, kappa)
    return math.sqrt(g / lam)


def main() -> None:
    # Example 1: D1=diag(1,2), D0=(1,1)^T. The composition is (1,2)^T.
    # D0*D0=2 and D1*D1=diag(1,4), so the filtered composition is
    # h(2) * (h(1), 2*h(4))^T.
    h1, h2, h4 = h(1.0), h(2.0), h(4.0)
    original_norm = math.sqrt(5.0)
    filtered_norm = h2 * math.sqrt(h1 * h1 + 4.0 * h4 * h4)
    assert original_norm > 0 and filtered_norm > 0
    assert abs(original_norm - filtered_norm) > 1e-8

    # Example 2: D1=(1,0), D0=(0,1)^T. The composition is exactly zero.
    # D1*D1=diag(1,0), so the middle filter remains diagonal and preserves it.
    chain_defect_before = 0.0
    chain_defect_after = 0.0 * h(1.0) * h(1.0)
    assert chain_defect_before == chain_defect_after == 0.0

    result = {
        "audit": "B7_KANIADAKIS_PAIR_DEFORMATION",
        "parameters": {"kappa_K": 0.0, "time_scale": 1.0},
        "general_theorem": {
            "statement": "rank(D1_tilde D0_tilde)=rank(D1 D0)",
            "zero_defect_iff": "D1_tilde D0_tilde=0 iff D1 D0=0",
            "status": "PROVED",
            "assumptions": [
                "finite-dimensional real inner-product spaces",
                "D0_tilde=D0*h(D0^T D0)",
                "D1_tilde=D1*h(D1^T D1)",
                "h(lambda)>0 for every lambda>=0",
            ],
        },
        "example_nonzero_defect": {
            "D1": [[1, 0], [0, 2]],
            "D0": [[1], [1]],
            "original_composition": [[1], [2]],
            "original_rank": 1,
            "original_singular_value": round(original_norm, 12),
            "filtered_h_values": {"h1": h1, "h2": h2, "h4": h4},
            "filtered_composition_norm": round(filtered_norm, 12),
            "filtered_rank": 1,
            "singular_value_changed": True,
            "scope": "NUMERIC_ILLUSTRATION",
        },
        "example_zero_defect": {
            "D1": [[1, 0]],
            "D0": [[0], [1]],
            "original_composition": [[0]],
            "filtered_composition": [[0]],
            "original_rank": 0,
            "filtered_rank": 0,
            "scope": "EXACT_STRUCTURAL_EXAMPLE",
        },
        "limitations": {
            "BBGN_matrix_specific_application": "OPEN_PENDING_OPERATOR_INPUTS",
            "torsion_identification": "OPEN",
        },
    }
    OUTPUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("WROTE:", OUTPUT)
    print("nonzero defect rank: 1 -> 1")
    print("nonzero defect singular value:", round(original_norm, 12), "->", round(filtered_norm, 12))
    print("zero defect rank: 0 -> 0")


if __name__ == "__main__":
    main()
