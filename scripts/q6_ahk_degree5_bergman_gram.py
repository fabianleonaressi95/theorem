#!/usr/bin/env python3
"""Numerical Bergman-spherical Gram matrix for the Q6/AHK degree-five basis.

The exact cone-moment formula is documented in
Q6_AHK_D5_BERGMAN_GRAM.md. This script estimates its entries with independently
scrambled Sobol points. It does not claim exact Gram entries or certified Riesz
coefficients.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any

# Make the repository root importable both when executed as a script and
# when imported by unittest from the repository root.
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
from scipy.stats import norm, qmc

from scripts.q6_ahk_degree5_chow_vector import orbit_records

N = 6
DIM = 5
BERGMAN_RADIUS_SCALE = 10.0 ** -5


def gap_exponent_basis() -> tuple[list[dict[str, Any]], np.ndarray]:
    """Convert the 126 orbit sums into degree-five gap monomials.

    On a chamber x_pi1 > ... > x_pi6, the orbit sum indexed by (a,b)
    restricts to prod_r gap_(b1+...+br)^a_r. These are all degree-five
    monomials in the five positive gaps, in the same canonical row order as
    the exact Chow vector.
    """
    records = orbit_records()
    exponents = np.zeros((len(records), DIM), dtype=np.int8)
    for row_index, row in enumerate(records):
        cumulative = 0
        for exponent, block_size in zip(row["exponents"], row["block_sizes"][:-1]):
            cumulative += int(block_size)
            exponents[row_index, cumulative - 1] = int(exponent)
    if exponents.shape != (126, 5):
        raise AssertionError(f"expected a 126 x 5 basis, got {exponents.shape}")
    if not np.all(exponents.sum(axis=1) == 5):
        raise AssertionError("gap monomials must all have degree five")
    if len({tuple(row) for row in exponents.tolist()}) != 126:
        raise AssertionError("gap exponent vectors are not unique")
    return records, exponents


def distinct_degree_ten_moments() -> list[tuple[int, ...]]:
    """Return the 1,001 distinct exponent vectors used by Gram entries."""
    _, exponents = gap_exponent_basis()
    moments = {
        tuple((exponents[i] + exponents[j]).tolist())
        for i in range(len(exponents))
        for j in range(i, len(exponents))
    }
    result = sorted(moments)
    if len(result) != math.comb(14, 4):
        raise AssertionError(f"expected 1,001 moments, got {len(result)}")
    return result


def gap_precision_matrix() -> np.ndarray:
    """Precision matrix C_ij=min(i,j)-ij/6 for ordered Gaussian gaps."""
    return np.array([
        [min(i, j) - (i * j) / 6.0 for j in range(1, 6)]
        for i in range(1, 6)
    ], dtype=np.float64)


def radial_tenth_moment() -> int:
    """E[R^10] for R the norm of a standard Gaussian in R^5."""
    return 45045


def gaussian_gap_density_constant() -> float:
    """Density constant 30*sqrt(3)/pi^(5/2) on the positive gap cone."""
    return 30.0 * math.sqrt(3.0) / math.pi ** 2.5


def _one_scramble(
    exponent_matrix: np.ndarray,
    m: int,
    seed: int,
    chunk_size: int = 8192,
) -> np.ndarray:
    sampler = qmc.Sobol(d=6, scramble=True, seed=seed)
    total = 1 << m
    gram = np.zeros((126, 126), dtype=np.float64)
    completed = 0
    while completed < total:
        size = min(chunk_size, total - completed)
        uniforms = sampler.random(size)
        gaussian = norm.ppf(np.clip(uniforms, 1e-15, 1.0 - 1e-15))
        # Orthogonal projection to V={sum x_i=0}, followed by radial
        # normalization, gives the uniform distribution on the unit S^4.
        gaussian -= gaussian.mean(axis=1, keepdims=True)
        gaussian /= np.linalg.norm(gaussian, axis=1, keepdims=True)
        gaussian.sort(axis=1)
        gaps = (gaussian[:, 1:] - gaussian[:, :-1])[:, ::-1]
        features = np.prod(
            np.power(gaps[:, None, :], exponent_matrix[None, :, :]),
            axis=2,
        )
        gram += features.T @ features
        completed += size
    # The Bergman metric at the origin is 10 times the standard real metric.
    # Degree-five functions squared therefore acquire radius factor 10^-5.
    return BERGMAN_RADIUS_SCALE * gram / total


def compute_gram(
    m: int = 17,
    scrambles: int = 4,
    seed: int = 20261210,
) -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:
    """Return mean Gram estimate, scramble standard error, and diagnostics."""
    if m < 8:
        raise ValueError("m must be at least 8")
    if scrambles < 2:
        raise ValueError("at least two independent scrambles are required")
    _, exponents = gap_exponent_basis()
    estimates = np.stack([
        _one_scramble(exponents, m, seed + index)
        for index in range(scrambles)
    ])
    mean = estimates.mean(axis=0)
    standard_error = estimates.std(axis=0, ddof=1) / math.sqrt(scrambles)
    eigenvalues = np.linalg.eigvalsh(mean)
    relative_error = standard_error / np.maximum(np.abs(mean), 1e-300)
    diagnostics = {
        "status": "NUMERIC",
        "basis_dimension": 126,
        "distinct_degree_ten_gap_moments": len(distinct_degree_ten_moments()),
        "samples_per_scramble": 1 << m,
        "scrambles": scrambles,
        "seed": seed,
        "bergman_radius_squared": 0.1,
        "degree_ten_metric_scale": BERGMAN_RADIUS_SCALE,
        "radial_tenth_moment": radial_tenth_moment(),
        "gram_condition_number": float(np.linalg.cond(mean)),
        "smallest_eigenvalue": float(eigenvalues[0]),
        "largest_eigenvalue": float(eigenvalues[-1]),
        "max_relative_scramble_standard_error": float(relative_error.max()),
        "median_relative_scramble_standard_error": float(np.median(relative_error)),
        "relative_frobenius_symmetry_defect": float(
            np.linalg.norm(mean - mean.T) / np.linalg.norm(mean)
        ),
        "riesz_coefficients_computed": False,
        "reason_coefficients_not_reported": (
            "scramble-to-scramble uncertainty is amplified by the ill-conditioned "
            "126-dimensional solve; no coefficient vector is certified"
        ),
    }
    return mean, standard_error, diagnostics


def write_matrix(path: str | Path, matrix: np.ndarray) -> None:
    """Write a labelled 126 x 126 CSV matrix."""
    records, _ = gap_exponent_basis()
    labels = [
        f"{':'.join(map(str, row['exponents']))}|"
        f"{':'.join(map(str, row['block_sizes']))}"
        for row in records
    ]
    with Path(path).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["basis_label", *labels])
        for label, values in zip(labels, matrix):
            writer.writerow([label, *[format(float(value), ".17g") for value in values]])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--m", type=int, default=17,
                        help="Sobol exponent; samples per scramble = 2**m")
    parser.add_argument("--scrambles", type=int, default=4)
    parser.add_argument("--seed", type=int, default=20261210)
    parser.add_argument("--output", type=Path,
                        help="optional CSV destination for the 126 x 126 estimate")
    args = parser.parse_args()
    gram, error, diagnostics = compute_gram(args.m, args.scrambles, args.seed)
    if args.output:
        write_matrix(args.output, gram)
        diagnostics["matrix_csv"] = str(args.output)
    diagnostics["standard_error_frobenius"] = float(np.linalg.norm(error))
    print(json.dumps(diagnostics, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
