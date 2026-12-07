#!/usr/bin/env python3
"""Run a reproducible finite Q6 constrained Z2 plaquette-Ising pilot."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.q6_z2_constrained_ising import run_q6_z2_ising


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sweeps", type=int, default=500)
    parser.add_argument("--burn-in", type=int, default=100)
    parser.add_argument("--beta", type=float, default=0.5)
    parser.add_argument("--coupling", type=float, default=1.0)
    parser.add_argument("--field", type=float, default=0.0)
    parser.add_argument("--seed", type=int, default=20261207)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    result = run_q6_z2_ising(
        sweeps=args.sweeps,
        burn_in=args.burn_in,
        beta=args.beta,
        coupling=args.coupling,
        field=args.field,
        seed=args.seed,
    )
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    obs = result["observables_after_burn_in"]
    summary = {
        "parameters": result["parameters"],
        "topology": result["topology"],
        "counting": result["counting"],
        "observables_after_burn_in": obs,
        "diagnostics": result["diagnostics"],
    }
    print(json.dumps(summary, indent=2))

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as handle:
            handle.write(
                "| J | beta | mean energy | mean |m| | acceptance | "
                "energy lag-1 | magnetization lag-1 |\n"
            )
            handle.write("|---:|---:|---:|---:|---:|---:|---:|\n")
            handle.write(
                f"| {args.coupling:g} | {args.beta:g} | "
                f"{obs['mean_energy']:.6g} | "
                f"{obs['mean_absolute_magnetization']:.6g} | "
                f"{obs['mean_acceptance_per_sweep']:.6g} | "
                f"{obs['energy_lag1_autocorrelation']:.6g} | "
                f"{obs['magnetization_lag1_autocorrelation']:.6g} |\n"
            )


if __name__ == "__main__":
    main()
