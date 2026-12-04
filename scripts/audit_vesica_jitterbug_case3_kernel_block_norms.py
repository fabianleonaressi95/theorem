"""Kernel block-norm compatibility screen for the Case-3 phase-cycle system.

For a rank-15 15x16 phase matrix, a nonzero kernel generator is unique up to
scale. It represents eight unit phases iff its eight 2-vector blocks have
one common, nonzero norm. This module evaluates that necessary-and-sufficient
rank-15 condition numerically. It does not claim symbolic elimination.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import numpy as np

from scripts.audit_vesica_jitterbug_case3_phase_cycle_reduction import (
    PANEL_LIST,
    build_phase_cycle_matrix,
)


def kernel_block_norms(matrix: np.ndarray, *, rank_tolerance: float = 1e-10):
    """Return rank, unit-normalized block norms, and residuals for a 15x16 M.

    SVD supplies a numerical generator of ker(M) only when rank(M)=15.
    The returned block norms are divided by their mean squared norm, making
    the compatibility residual invariant under rescaling of the generator.
    """
    matrix = np.asarray(matrix, dtype=float)
    if matrix.shape != (15, 16):
        raise ValueError("phase-cycle matrix must have shape (15, 16)")
    _u, singular_values, vh = np.linalg.svd(matrix, full_matrices=True)
    threshold = rank_tolerance * max(float(singular_values[0]), 1.0)
    rank = int(np.count_nonzero(singular_values > threshold))
    if rank != 15:
        return {
            "rank": rank,
            "kernel_dimension": 16 - rank,
            "block_norms_squared": None,
            "normalized_block_norms_squared": None,
            "compatibility_residuals": None,
            "max_abs_compatibility_residual": None,
            "status": "HIGHER_DIMENSIONAL_KERNEL_REQUIRES_CIRCLE_INTERSECTION",
        }

    generator = vh[-1, :]
    blocks = generator.reshape(8, 2)
    norms_squared = np.einsum("ij,ij->i", blocks, blocks)
    mean_norm = float(np.mean(norms_squared))
    if not np.isfinite(mean_norm) or mean_norm <= np.finfo(float).tiny:
        raise ArithmeticError("SVD returned a zero or non-finite kernel generator")
    normalized = norms_squared / mean_norm
    residuals = normalized[1:] - normalized[0]
    return {
        "rank": rank,
        "kernel_dimension": 1,
        "block_norms_squared": norms_squared.tolist(),
        "normalized_block_norms_squared": normalized.tolist(),
        "compatibility_residuals": residuals.tolist(),
        "max_abs_compatibility_residual": float(np.max(np.abs(residuals))),
        "status": "RANK_15_BLOCK_NORM_COMPATIBILITY_EVALUATED",
    }


def compatibility_screen():
    """Evaluate all 256 chiralities at two generic and two diagonal samples."""
    patterns = list(itertools.product((-1, 1), repeat=8))
    samples = (
        ("generic_0p7_1p3", float(np.tan(0.7 / 2)), float(np.tan(1.3 / 2))),
        ("generic_1p0_1p5", float(np.tan(1.0 / 2)), float(np.tan(1.5 / 2))),
        ("diagonal_1p2446686", float(np.tan(1.2446686345053117 / 2)),
         float(np.tan(1.2446686345053117 / 2))),
        ("diagonal_2pi_over_3", float(np.sqrt(3.0)), float(np.sqrt(3.0))),
    )
    results = {}
    for label, s_c, s_d in samples:
        ranks = {}
        rank15_residuals = []
        lower_rank_patterns = 0
        for pattern in patterns:
            matrix, _cycles, _incident = build_phase_cycle_matrix(s_c, s_d, pattern)
            result = kernel_block_norms(matrix)
            rank_key = str(result["rank"])
            ranks[rank_key] = ranks.get(rank_key, 0) + 1
            if result["rank"] == 15:
                rank15_residuals.append(result["max_abs_compatibility_residual"])
            else:
                lower_rank_patterns += 1
        results[label] = {
            "rank_distribution": ranks,
            "rank15_patterns_evaluated": len(rank15_residuals),
            "rank_below_15_patterns_deferred": lower_rank_patterns,
            "rank15_max_residual_min": (
                float(np.min(rank15_residuals)) if rank15_residuals else None
            ),
            "rank15_max_residual_median": (
                float(np.median(rank15_residuals)) if rank15_residuals else None
            ),
            "rank15_max_residual_max": (
                float(np.max(rank15_residuals)) if rank15_residuals else None
            ),
            "interpretation": (
                "Residuals measure equality of the eight kernel-block norms; "
                "a zero residual is required for a rank-15 unit-phase solution. "
                "Nonzero sampled residuals do not exclude roots elsewhere."
            ),
        }
    return {
        "status": "PASS",
        "phase_matrix_shape": [15, 16],
        "chirality_patterns": len(patterns),
        "rank15_criterion": (
            "The eight squared 2-block norms of a nonzero kernel generator "
            "must be equal and nonzero; equality is encoded by seven residuals."
        ),
        "lower_rank_rule": (
            "For rank <= 14, do not use a single kernel vector: solve the "
            "intersection of ker(M) with all eight unit circles."
        ),
        "samples": results,
        "epistemic_status": (
            "NUMERICAL_KERNEL_BLOCK_NORM_SCREEN; EXACT_FEASIBILITY_AND_GLOBAL "
            "NONEXISTENCE_NOT_ESTABLISHED"
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = compatibility_screen()
    rendered = json.dumps(report, indent=2)
    print(rendered)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
