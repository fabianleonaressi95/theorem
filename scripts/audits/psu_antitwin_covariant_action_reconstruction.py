#!/usr/bin/env python3
"""Audit the proportional-branch null-contraction obstruction.

This is an algebraic consistency check for a cosmological-constant-like
interaction stress proportional to the physical metric. It is not a
derivation or numerical solution of a PSU/bimetric field theory.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def minkowski_null_contraction(k: tuple[float, float, float, float]) -> float:
    """Return eta_ab k^a k^b for signature (-,+,+,+)."""
    return -k[0] * k[0] + k[1] * k[1] + k[2] * k[2] + k[3] * k[3]


def proportional_interaction_null_contraction(
    coefficient: float, k: tuple[float, float, float, float]
) -> float:
    """T_ab = coefficient * eta_ab implies T_kk = coefficient * eta_kk."""
    return coefficient * minkowski_null_contraction(k)


def audit() -> dict:
    null_vectors = [
        (1.0, 1.0, 0.0, 0.0),
        (2.0, 0.0, 2.0, 0.0),
        (3.0, 1.0, 2.0, 2.0),
        (1.0, -1.0, 0.0, 0.0),
    ]
    coefficients = [-7.0, -1.0, 0.0, 0.5, 11.0]
    residuals = [
        proportional_interaction_null_contraction(c, k)
        for c in coefficients
        for k in null_vectors
    ]
    max_abs = max(abs(x) for x in residuals)
    return {
        "status": "EXACT_ALGEBRAIC_IDENTITY_NUMERICALLY_CHECKED",
        "scope": "T_int proportional to g on the proportional bimetric branch",
        "signature": "(-,+,+,+)",
        "null_vectors_checked": len(null_vectors),
        "coefficients_checked": coefficients,
        "max_abs_null_contraction": max_abs,
        "conclusion": "A metric-proportional interaction has zero null contraction; it cannot supply the negative Ellis radial T_kk on this branch.",
        "not_established": [
            "a PSU covariant action",
            "a non-proportional bimetric throat solution",
            "a continuum lift of the finite Q6 connection",
            "perturbative stability or physical PSU realization",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
