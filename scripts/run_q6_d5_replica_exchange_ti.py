"""Run a reproducible low-budget Q6-D5 replica-exchange/TI pilot."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.rgs_q6_d5_wilson_fiber_torus import smith_torus_parameterization
from src.rgs_q6_d5_integer_fiber_quotient import build_q6_d5_rational_integer_quotient
from src.rgs_q6_d5_saturated_kernel_bounds import build_q6_d5_saturated_integer_kernel
from src.rgs_q6_d5_replica_exchange import replica_exchange_ti


def build_q6_edge_map():
    quotient = build_q6_d5_rational_integer_quotient()
    saturated = build_q6_d5_saturated_integer_kernel()
    cycles = quotient["cycles"]
    lattice = saturated["kernel_basis"] * __import__("sympy").Matrix(cycles.tolist())
    snf = smith_torus_parameterization(lattice)
    if snf["invariants"] != [1] * 124 or snf["torus_dimension"] != 68:
        raise ArithmeticError("unexpected Q6-D5 annihilator Smith structure")
    v = snf["right_transform"]
    edge_map = np.asarray(v[:, 124:192].tolist(), dtype=np.int64)
    if edge_map.shape != (192, 68) or np.linalg.matrix_rank(edge_map) != 68:
        raise ArithmeticError("invalid 192x68 Q6 torus edge map")
    return edge_map


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--beta-max", type=float, default=2.0)
    parser.add_argument("--replicas", type=int, default=5)
    parser.add_argument("--chains", type=int, default=2)
    parser.add_argument("--sweeps", type=int, default=80)
    parser.add_argument("--burnin", type=int, default=20)
    parser.add_argument("--step-size", type=float, default=0.04)
    parser.add_argument("--leapfrog-steps", type=int, default=5)
    parser.add_argument("--seed", type=int, default=20261204)
    parser.add_argument("--ladder-power", type=float, default=0.7)
    parser.add_argument("--bound-tolerance", type=float, default=1e-8)
    parser.add_argument("--output", type=Path, default=Path("reports/q6_d5_replica_exchange_ti_pilot.json"))
    args = parser.parse_args()
    edge_map = build_q6_edge_map()
    report = replica_exchange_ti(
        edge_map, args.beta_max, replicas=args.replicas, chains=args.chains,
        sweeps=args.sweeps, burnin=args.burnin, step_size=args.step_size,
        leapfrog_steps=args.leapfrog_steps, seed=args.seed,
        ladder_power=args.ladder_power,
    )
    lower = report["exact_vacuum_lower_bound"]["log_value"]
    estimate = report["log_scaled_integral_trapezoid"]
    report["scientific_gate"] = {
        "name": "exact_vacuum_lower_bound",
        "decision": "PASS" if estimate >= lower - args.bound_tolerance else "REJECT",
        "estimate_log_value": estimate,
        "lower_bound_log_value": lower,
        "margin_above_lower_bound": estimate - lower,
        "tolerance": args.bound_tolerance,
        "reason": (
            "estimate respects the exact vacuum lower bound"
            if estimate >= lower - args.bound_tolerance
            else "TI estimate lies below an exact lower bound and is scientifically inadmissible"
        ),
    }
    report["geometry"] = {
        "edge_map_shape": list(edge_map.shape),
        "torus_dimension": int(edge_map.shape[1]),
        "edge_count": int(edge_map.shape[0]),
        "edge_map_max_abs_entry": int(np.max(np.abs(edge_map))),
        "smith_invariants": {"ones": 124, "torus_dimension": 68},
    }
    report["execution"]["output"] = str(args.output)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n"
    args.output.write_text(payload, encoding="utf-8")
    print(payload, end="")


if __name__ == "__main__":
    main()
