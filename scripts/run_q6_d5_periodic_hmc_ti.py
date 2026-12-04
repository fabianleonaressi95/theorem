"""Run a reproducible periodic-HMC/TI pilot on the Q6-D5 annihilator torus."""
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
from src.rgs_q6_d5_periodic_hmc import replica_exchange_thermodynamic_integration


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
    parser.add_argument("--grid-points", type=int, default=9)
    parser.add_argument("--chains", type=int, default=4)
    parser.add_argument("--replicas", type=int, default=9)
    parser.add_argument("--beta-ladder", type=str, default=None)
    parser.add_argument("--samples", type=int, default=400)
    parser.add_argument("--burnin", type=int, default=300)
    parser.add_argument("--step-size", type=float, default=0.04)
    parser.add_argument("--leapfrog-steps", type=int, default=10)
    parser.add_argument("--seed", type=int, default=20261204)
    parser.add_argument("--output", type=Path, default=Path("reports/q6_d5_periodic_hmc_ti_pilot.json"))
    args = parser.parse_args()
    edge_map = build_q6_edge_map()
    report = replica_exchange_thermodynamic_integration(
        edge_map, args.beta_max, replicas=args.replicas, chains=args.chains,
        samples=args.samples, burnin=args.burnin, step_size=args.step_size,
        leapfrog_steps=args.leapfrog_steps, seed=args.seed,
        beta_ladder=([float(x) for x in args.beta_ladder.split(",")] if args.beta_ladder else None),
    )
    report["execution"] = vars(args) | {"output": str(args.output)}
    report["geometry"] = {
        "edge_map_shape": list(edge_map.shape),
        "torus_dimension": int(edge_map.shape[1]),
        "edge_count": int(edge_map.shape[0]),
        "edge_map_max_abs_entry": int(np.max(np.abs(edge_map))),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n"
    args.output.write_text(payload, encoding="utf-8")
    print(payload, end="")


if __name__ == "__main__":
    main()
