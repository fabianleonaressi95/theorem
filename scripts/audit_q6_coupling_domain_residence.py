#!/usr/bin/env python3
"""Expanded-domain, boundary-residence and equal-cardinality partition audit.

NUMERIC synthetic-model experiment only. Imports the existing #1401 model
functions unchanged; it does not edit analyze(), lhs(), boot(), or parameters
on the parent branch.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_q6_coupling_stability import (  # noqa: E402
    PARAMS, EDGES, DT, lhs, simulate, observables, boot, anova_energy,
)

SEEDS = (20261215, 20261216, 20261217)
DOMAIN_FACTORS = (1.0, 1.25, 1.5, 2.0)
N_TRAJ = 100
EDGE_TOL_RAD = 0.01
MEDIATION_BOOTSTRAPS = 1000
OUT = Path(__file__).resolve().parent.parent / "audits" / "Q6_COUPLING_DOMAIN_RESIDENCE.json"


def expanded_params(factor: float) -> dict[str, tuple[float, float]]:
    """Expand each original interval about its midpoint, preserving positivity."""
    if factor < 1.0:
        raise ValueError("domain factor must be >= 1")
    out = {}
    for name, (lo, hi) in PARAMS.items():
        mid = (lo + hi) / 2.0
        half = (hi - lo) * factor / 2.0
        new_lo, new_hi = mid - half, mid + half
        if name in {"z0", "vx0", "vz0", "eye_sep", "eye_height"}:
            new_lo = max(new_lo, 1e-4)
        out[name] = (float(new_lo), float(new_hi))
    return out


def zone_labels(h: np.ndarray, v: np.ndarray, partition: str) -> np.ndarray:
    """Map one eye's tangent-angle samples to exactly eight states."""
    if partition == "canonical":
        z = np.searchsorted(EDGES, np.abs(h), side="left") * 2 + (v >= 0)
    elif partition == "axis_swapped":
        z = np.searchsorted(EDGES, np.abs(v), side="left") * 2 + (h >= 0)
    elif partition == "polar_octants":
        angle = np.arctan2(v, h)
        z = np.floor((angle + np.pi) / (np.pi / 4.0)).astype(int)
        z = np.clip(z, 0, 7)
    else:
        raise ValueError(f"unknown partition: {partition}")
    z = np.asarray(z, dtype=np.int64)
    if np.any((z < 0) | (z > 7)):
        raise AssertionError("partition must have exactly eight labels")
    return z


def partition_metrics(h: np.ndarray, v: np.ndarray, partition: str) -> dict:
    z = np.column_stack([
        zone_labels(h[:, eye], v[:, eye], partition) for eye in range(2)
    ])
    delta_l = z[1:, 0] ^ z[:-1, 0]
    delta_r = z[1:, 1] ^ z[:-1, 1]
    left_changed, right_changed = delta_l != 0, delta_r != 0
    # Preserve the full 8 x 8 XOR displacement state, as in #1401/#1404.
    hist = np.bincount(delta_l * 8 + delta_r, minlength=64)
    energy = anova_energy(hist)
    return {
        "single_eye_rate": float(np.mean(left_changed ^ right_changed)),
        "left_only_rate": float(np.mean(left_changed & ~right_changed)),
        "right_only_rate": float(np.mean(~left_changed & right_changed)),
        "both_eye_rate": float(np.mean(left_changed & right_changed)),
        "nonzero_transition_steps": int(np.sum(left_changed | right_changed)),
        "anova_full_histogram": energy,
        "pair_state_count": 64,
        "states_per_eye": 8,
    }


def trajectory_record(params: dict) -> dict:
    states = simulate(params)
    h, v = observables(states, params)
    # Recompute union occupancy across eyes at each sampled instant.
    near = []
    for eye in range(2):
        dh = np.min(np.abs(np.abs(h[:, eye, None]) - EDGES[None, :]), axis=1)
        near.append((dh <= EDGE_TOL_RAD) | (np.abs(v[:, eye]) <= EDGE_TOL_RAD))
    residence = {
        "left_fraction": float(np.mean(near[0])),
        "right_fraction": float(np.mean(near[1])),
        "union_fraction": float(np.mean(near[0] | near[1])),
        "tolerance_rad": EDGE_TOL_RAD,
    }
    partitions = {
        name: partition_metrics(h, v, name)
        for name in ("canonical", "axis_swapped", "polar_octants")
    }
    return {
        "vz0": float(params["vz0"]),
        "n_steps": int(len(states) - 1),
        "residence": residence,
        "partitions": partitions,
    }


def _standardize(x: np.ndarray) -> np.ndarray:
    sd = float(np.std(x))
    return (x - np.mean(x)) / sd if sd > 1e-15 else np.zeros_like(x)


def _mediation_estimates(vz: np.ndarray, dwell: np.ndarray,
                         outcome: np.ndarray) -> dict:
    """Descriptive linear path decomposition; not a causal mediation claim."""
    x, m, y = map(_standardize, (vz, dwell, outcome))
    design_a = np.column_stack([np.ones(len(x)), x])
    a = float(np.linalg.lstsq(design_a, m, rcond=None)[0][1])
    design_total = np.column_stack([np.ones(len(x)), x])
    total = float(np.linalg.lstsq(design_total, y, rcond=None)[0][1])
    design_b = np.column_stack([np.ones(len(x)), x, m])
    beta = np.linalg.lstsq(design_b, y, rcond=None)[0]
    direct, b = float(beta[1]), float(beta[2])
    return {
        "a_vz0_to_dwell": a,
        "b_dwell_to_outcome_adjusted_for_vz0": b,
        "total_vz0_to_outcome": total,
        "direct_vz0_to_outcome_adjusted_for_dwell": direct,
        "indirect_product_a_times_b": a * b,
        "direct_attenuation_fraction": (
            float(1.0 - abs(direct / total)) if abs(total) > 1e-12 else None
        ),
    }


def mediation_bootstrap(rows: list[dict], seed: int) -> dict:
    vz = np.asarray([r["vz0"] for r in rows], dtype=float)
    dwell = np.asarray([r["residence"]["union_fraction"] for r in rows])
    outcome = np.asarray([
        r["partitions"]["canonical"]["single_eye_rate"] for r in rows
    ])
    point = _mediation_estimates(vz, dwell, outcome)
    rng = np.random.default_rng(seed)
    draws = {key: [] for key in point}
    for _ in range(MEDIATION_BOOTSTRAPS):
        ix = rng.integers(0, len(rows), len(rows))
        est = _mediation_estimates(vz[ix], dwell[ix], outcome[ix])
        for key, value in est.items():
            if value is not None and np.isfinite(value):
                draws[key].append(value)
    intervals = {
        key: ([float(np.quantile(values, .025)), float(np.quantile(values, .975))]
              if values else None)
        for key, values in draws.items()
    }
    return {"point_estimates_standardized": point,
            "bootstrap_ci95": intervals,
            "interpretation": "descriptive linear path diagnostic; not causal mediation"}


def summarize_partitions(rows: list[dict], seed: int) -> dict:
    result = {}
    for name in ("canonical", "axis_swapped", "polar_octants"):
        metrics = {}
        for metric in ("single_eye_rate", "left_only_rate", "right_only_rate",
                       "both_eye_rate", "nonzero_transition_steps"):
            vals = [r["partitions"][name][metric] for r in rows]
            metrics[metric] = boot(vals, seed)
        # Report mean ANOVA component energies on the same 64-state product.
        for component in ("V0", "VL", "VR", "VM"):
            vals = [
                r["partitions"][name]["anova_full_histogram"][component]
                for r in rows
                if r["partitions"][name]["anova_full_histogram"] is not None
            ]
            metrics[f"anova_{component}"] = boot(vals, seed + 17)
        result[name] = metrics
    return result


def run(factors: tuple[float, ...] = DOMAIN_FACTORS) -> dict:
    result = {
        "metadata": {
            "title": "Q6 coupling expanded-domain, boundary-residence and partition audit",
            "status": "NUMERIC synthetic model only; not physiological validation",
            "parent": "PR #1404 devin/q6-coupling-seed-ablation",
            "model_functions": "imports existing simulate/observables/EDGES/boot unchanged",
            "seeds": list(SEEDS),
            "trajectories_per_seed_per_domain": N_TRAJ,
            "domain_factors": list(factors),
            "boundary_tolerance_rad": EDGE_TOL_RAD,
            "partitions": {
                "canonical": "four absolute-horizontal bands crossed with vertical sign",
                "axis_swapped": "four absolute-vertical bands crossed with horizontal sign",
                "polar_octants": "eight equal angular sectors in tangent (h,v) plane",
            },
            "limitations": [
                "all observations are generated by the existing synthetic point-mass/pinhole model",
                "domain expansion scales all parameter intervals jointly and does not establish behavior outside tested factors",
                "boundary residence uses a fixed 0.01-rad tolerance and the canonical boundaries",
                "linear path estimates are descriptive and cannot identify causal mediation",
                "alternative partitions are equal-cardinality but not equal-area in the underlying observation distribution",
            ],
        },
        "domains": {},
    }
    for factor in factors:
        bounds = expanded_params(factor)
        domain_key = f"x{factor:g}"
        domain = {
            "parameter_ranges": {k: list(v) for k, v in bounds.items()},
            "per_seed": {},
        }
        all_rows = []
        for seed in SEEDS:
            lhs_seed = seed if factor == 1.0 else seed + int(factor * 1000)
            u = lhs(N_TRAJ, len(bounds), lhs_seed)
            names = list(bounds)
            rows = []
            for i in range(N_TRAJ):
                params = {
                    name: bounds[name][0] + u[i, j] *
                    (bounds[name][1] - bounds[name][0])
                    for j, name in enumerate(names)
                }
                rows.append(trajectory_record(params))
            all_rows.extend(rows)
            dwell = [r["residence"]["union_fraction"] for r in rows]
            domain["per_seed"][str(seed)] = {
                "n": len(rows),
                "boundary_residence_union": boot(dwell, seed + 41),
                "canonical_single_eye_rate": boot([
                    r["partitions"]["canonical"]["single_eye_rate"] for r in rows
                ], seed + 42),
                "median_steps": float(np.median([r["n_steps"] for r in rows])),
            }
        domain["pooled_seed_summary"] = {
            "n_trajectories": len(all_rows),
            "boundary_residence_union": boot([
                r["residence"]["union_fraction"] for r in all_rows
            ], int(factor * 10000) + 1),
            "canonical_single_eye_rate": boot([
                r["partitions"]["canonical"]["single_eye_rate"] for r in all_rows
            ], int(factor * 10000) + 2),
            "vz0_dwell_outcome_path": mediation_bootstrap(
                all_rows, int(factor * 10000) + 3
            ),
            "partition_comparison": summarize_partitions(
                all_rows, int(factor * 10000) + 4
            ),
        }
        domain["domain_expansion_vs_baseline"] = (
            "baseline" if factor == 1.0 else
            "compare estimates and intervals with x1.0; overlapping CIs are descriptive, not an equivalence test"
        )
        result["domains"][domain_key] = domain
        print(domain_key, "n", len(all_rows),
              "canonical single-eye",
              domain["pooled_seed_summary"]["canonical_single_eye_rate"]["mean"],
              "dwell",
              domain["pooled_seed_summary"]["boundary_residence_union"]["mean"],
              flush=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    output_path = (
        OUT.with_name(f"Q6_COUPLING_DOMAIN_RESIDENCE_x{factors[0]:g}.json")
        if len(factors) == 1 else OUT
    )
    output_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n",
                           encoding="utf-8")
    print("wrote", output_path)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--factor", type=float, choices=DOMAIN_FACTORS,
                        help="run one expansion factor (used by the CI matrix)")
    args = parser.parse_args()
    run((args.factor,) if args.factor is not None else DOMAIN_FACTORS)
