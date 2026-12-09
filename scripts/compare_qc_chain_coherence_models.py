#!/usr/bin/env python3
"""Compare exponential and rational QC-Chain coherence laws.

The rational coefficient is calibrated so both laws cross C_min at the
same reference energy E_c. This avoids comparing differently calibrated
thresholds. A second, optional fixed-gamma column is reported separately.
"""
from __future__ import annotations

import argparse
import csv
import math
import sys
from pathlib import Path


def compare_coherence(energy: float, beta: float, gamma: float) -> tuple[float, float]:
    if not math.isfinite(energy) or energy < 0:
        raise ValueError("energy must be finite and non-negative")
    if not math.isfinite(beta) or beta <= 0:
        raise ValueError("beta must be finite and positive")
    if not math.isfinite(gamma) or gamma <= 0:
        raise ValueError("gamma must be finite and positive")
    return math.exp(-beta * energy), 1.0 / (1.0 + gamma * energy)


def run_comparison(beta: float = 0.1, c_min: float = 0.4,
                   energy_offset: float = 8.05, quadratic_scale: float = 8.0,
                   gamma_fixed: float | None = None,
                   samples: int = 101) -> dict:
    """Return aligned-threshold and fixed-gamma comparisons over delta."""
    if not math.isfinite(beta) or beta <= 0:
        raise ValueError("beta must be finite and positive")
    if not (0.0 < c_min < 1.0):
        raise ValueError("c_min must lie strictly between zero and one")
    if not math.isfinite(energy_offset) or energy_offset < 0:
        raise ValueError("energy_offset must be finite and non-negative")
    if not math.isfinite(quadratic_scale) or quadratic_scale <= 0:
        raise ValueError("quadratic_scale must be finite and positive")
    if samples < 2:
        raise ValueError("samples must be at least two")

    e_crit = -math.log(c_min) / beta
    gamma_aligned = (1.0 / c_min - 1.0) / e_crit
    delta_crit = (math.sqrt((e_crit - energy_offset) / quadratic_scale)
                  if e_crit >= energy_offset else None)
    if gamma_fixed is None:
        gamma_fixed = beta

    rows = []
    for i in range(samples):
        delta = i / (samples - 1)
        energy = energy_offset + quadratic_scale * delta * delta
        c_exp, c_rat_aligned = compare_coherence(energy, beta, gamma_aligned)
        _, c_rat_fixed = compare_coherence(energy, beta, gamma_fixed)
        rows.append({
            "delta": delta,
            "energy": energy,
            "C_exp": c_exp,
            "C_rat_aligned": c_rat_aligned,
            "difference_aligned": c_exp - c_rat_aligned,
            "C_rat_fixed_gamma": c_rat_fixed,
            "difference_fixed_gamma": c_exp - c_rat_fixed,
        })

    threshold = None
    if delta_crit is not None:
        e_at = energy_offset + quadratic_scale * delta_crit**2
        c_exp, c_rat = compare_coherence(e_at, beta, gamma_aligned)
        _, c_rat_fixed = compare_coherence(e_at, beta, gamma_fixed)
        threshold = {
            "delta_critical": delta_crit,
            "energy_critical": e_at,
            "C_exp": c_exp,
            "C_rat_aligned": c_rat,
            "difference_aligned": c_exp - c_rat,
            "C_rat_fixed_gamma": c_rat_fixed,
            "difference_fixed_gamma": c_exp - c_rat_fixed,
        }
    return {
        "beta": beta,
        "C_min": c_min,
        "E_critical": e_crit,
        "gamma_aligned": gamma_aligned,
        "gamma_fixed": gamma_fixed,
        "threshold": threshold,
        "rows": rows,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--beta", type=float, default=0.1)
    parser.add_argument("--c-min", type=float, default=0.4)
    parser.add_argument("--energy-offset", type=float, default=8.05)
    parser.add_argument("--quadratic-scale", type=float, default=8.0)
    parser.add_argument("--gamma-fixed", type=float, default=None)
    parser.add_argument("--samples", type=int, default=11)
    parser.add_argument("--csv", type=Path, default=None,
                        help="optional path for the sampled comparison table")
    args = parser.parse_args(argv)

    result = run_comparison(args.beta, args.c_min, args.energy_offset,
                            args.quadratic_scale, args.gamma_fixed, args.samples)
    print(f"E_critical={result['E_critical']:.12g}")
    print(f"gamma_aligned={result['gamma_aligned']:.12g}")
    print(f"gamma_fixed={result['gamma_fixed']:.12g}")
    if result["threshold"] is None:
        print("delta_critical=undefined (E_critical < energy_offset)")
    else:
        for key, value in result["threshold"].items():
            print(f"{key}={value:.12g}")
    print("\ndelta,energy,C_exp,C_rat_aligned,difference_aligned,"
          "C_rat_fixed_gamma,difference_fixed_gamma")
    for row in result["rows"]:
        print(",".join(f"{row[k]:.12g}" for k in (
            "delta", "energy", "C_exp", "C_rat_aligned",
            "difference_aligned", "C_rat_fixed_gamma",
            "difference_fixed_gamma")))
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(result["rows"][0]))
            writer.writeheader()
            writer.writerows(result["rows"])
        print(f"\nCSV written: {args.csv}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
