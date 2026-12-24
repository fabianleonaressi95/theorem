#!/usr/bin/env python3
"""Evaluate the 31 zero-degree face integrals for the A5 Gaussian gap cone.

Dimensions 1, 2, and 3 have closed arcsine formulas; the full five-face
integral is fixed by normalization. Only the five dimension-four proper faces
are estimated by independently scrambled Sobol integration of their
four-variate Gaussian orthant probabilities.
The latter are NUMERIC estimates, never interval certificates.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
from pathlib import Path
from typing import Any

import numpy as np
from scipy.stats import norm, qmc

N = 5


def precision_matrix() -> np.ndarray:
    return np.array([
        [min(i, j) - i * j / 6.0 for j in range(1, 6)]
        for i in range(1, 6)
    ], dtype=float)


def face_subsets() -> list[tuple[int, ...]]:
    return [
        subset
        for size in range(1, N + 1)
        for subset in itertools.combinations(range(N), size)
    ]


def exact_face_integral(subset: tuple[int, ...]) -> float | None:
    """Closed form where available; None means numerical orthant probability."""
    c = precision_matrix()[np.ix_(subset, subset)]
    k = len(subset)
    if k == 1:
        return math.sqrt(math.pi / (2.0 * c[0, 0]))
    if k == 2:
        covariance = np.linalg.inv(c)
        rho = covariance[0, 1] / math.sqrt(covariance[0, 0] * covariance[1, 1])
        orthant_probability = 0.25 + math.asin(float(rho)) / (2.0 * math.pi)
        return (2.0 * math.pi) / math.sqrt(float(np.linalg.det(c))) * orthant_probability
    if k == 3:
        covariance = np.linalg.inv(c)
        correlations = [
            covariance[i, j] / math.sqrt(covariance[i, i] * covariance[j, j])
            for i, j in ((0, 1), (0, 2), (1, 2))
        ]
        orthant_probability = 0.125 + sum(
            math.asin(float(rho)) for rho in correlations
        ) / (4.0 * math.pi)
        return ((2.0 * math.pi) ** 1.5
                / math.sqrt(float(np.linalg.det(c))) * orthant_probability)
    if k == 5:
        return math.pi ** 2.5 / (30.0 * math.sqrt(3.0))
    return None


def _orthant_probability_estimate(
    covariance: np.ndarray, m: int, scrambles: int, seed: int
) -> tuple[float, float]:
    k = covariance.shape[0]
    factor = np.linalg.cholesky(covariance)
    estimates = []
    for r in range(scrambles):
        sampler = qmc.Sobol(d=k, scramble=True, seed=seed + r)
        u = sampler.random_base2(m)
        z = norm.ppf(np.clip(u, 1e-15, 1.0 - 1e-15))
        x = z @ factor.T
        estimates.append(float(np.mean(np.all(x > 0.0, axis=1))))
    values = np.asarray(estimates)
    return float(values.mean()), float(values.std(ddof=1) / math.sqrt(scrambles))


def compute_face_bases(
    m: int = 18, scrambles: int = 8, seed: int = 20261210
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    if m < 8 or scrambles < 2:
        raise ValueError("require m >= 8 and at least two scrambles")
    c_full = precision_matrix()
    rows: list[dict[str, Any]] = []
    for subset in face_subsets():
        c = c_full[np.ix_(subset, subset)]
        exact = exact_face_integral(subset)
        k = len(subset)
        if exact is not None:
            rows.append({
                "subset_1_based": ",".join(str(i + 1) for i in subset),
                "dimension": k,
                "integral": exact,
                "standard_error": 0.0,
                "status": "EXACT_FORMULA",
                "orthant_probability": None,
                "orthant_probability_se": None,
            })
            continue
        covariance = np.linalg.inv(c)
        probability, probability_se = _orthant_probability_estimate(
            covariance, m, scrambles, seed + sum((i + 1) * 101 ** p for p, i in enumerate(subset))
        )
        prefactor = (2.0 * math.pi) ** (k / 2.0) / math.sqrt(float(np.linalg.det(c)))
        rows.append({
            "subset_1_based": ",".join(str(i + 1) for i in subset),
            "dimension": k,
            "integral": prefactor * probability,
            "standard_error": prefactor * probability_se,
            "status": "NUMERIC_QMC",
            "orthant_probability": probability,
            "orthant_probability_se": probability_se,
        })
    summary = {
        "status": "MIXED_EXACT_AND_NUMERIC",
        "face_integrals_total_including_full_face": len(rows),
        "proper_nonempty_face_integrals": len(rows) - 1,
        "exact_formula_count": sum(r["status"] == "EXACT_FORMULA" for r in rows),
        "numeric_qmc_count": sum(r["status"] == "NUMERIC_QMC" for r in rows),
        "qmc_exponent": m,
        "samples_per_scramble": 1 << m,
        "scrambles": scrambles,
        "seed": seed,
        "interval_certified": False,
        "riesz_coefficients_computed": False,
    }
    if len(rows) != 31 or summary["proper_nonempty_face_integrals"] != 30:
        raise AssertionError("the Boolean face lattice must contain 31 nonempty faces")
    return rows, summary


def write_outputs(rows: list[dict[str, Any]], summary: dict[str, Any],
                  csv_path: Path, json_path: Path) -> None:
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    payload = {"summary": summary, "faces": rows}
    json_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n",
                         encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--m", type=int, default=18)
    parser.add_argument("--scrambles", type=int, default=8)
    parser.add_argument("--seed", type=int, default=20261210)
    parser.add_argument("--csv", type=Path, default=Path("data/q6_ahk_d5_face_base_integrals.csv"))
    parser.add_argument("--json", type=Path, default=Path("data/q6_ahk_d5_face_base_integrals.json"))
    args = parser.parse_args()
    rows, summary = compute_face_bases(args.m, args.scrambles, args.seed)
    args.csv.parent.mkdir(parents=True, exist_ok=True)
    args.json.parent.mkdir(parents=True, exist_ok=True)
    write_outputs(rows, summary, args.csv, args.json)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
