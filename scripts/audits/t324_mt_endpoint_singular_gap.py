#!/usr/bin/env python3
"""T324: one-sided singular-gap audit at the M_T octahedral endpoint.

This is deliberately a NUMERIC endpoint-limit audit. It reuses the full
120x120 20-body/24-revolute Jacobian and quotients global SE(3). It does not
replace the singular endpoint by an ordinary interior configuration.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_mt_revolute_jacobian import jacobian_at, skew


DELTAS = [1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8]


def quotient_spectrum(lam: float):
    J, poses, body_ids = jacobian_at(lam)
    G = np.zeros((120, 6), dtype=float)
    for i, body_id in enumerate(body_ids):
        origin = poses[body_id][0]
        G[6*i:6*i+3, 0:3] = np.eye(3)
        G[6*i:6*i+3, 3:6] = -skew(origin)
        G[6*i+3:6*i+6, 3:6] = np.eye(3)
    q, _ = np.linalg.qr(G, mode="complete")
    Z = q[:, 6:]
    Jq = J @ Z
    singular = np.linalg.svd(Jq, compute_uv=False)
    tolerance = max(Jq.shape) * np.finfo(float).eps * singular[0] * 100.0
    rank = int(np.sum(singular > tolerance))
    return {
        "lambda": lam,
        "delta_to_endpoint": 0.5-lam,
        "quotient_rank": rank,
        "quotient_nullity": int(Z.shape[1]-rank),
        "smallest_singular": float(singular[-1]),
        "collapsing_nonzero_gap": float(singular[-2]),
        "second_collapsing_gap": float(singular[-3]),
        "next_gap_after_collapsing_pair": float(singular[-4]),
        "pair_relative_split": float(abs(singular[-2]-singular[-3])/max(singular[-2], 1e-300)),
        "gap_over_delta": float(singular[-2]/(0.5-lam)),
        "rank_tolerance": float(tolerance),
    }


def audit():
    rows = [quotient_spectrum(0.5-d) for d in DELTAS]
    ratios = [x["gap_over_delta"] for x in rows[-4:]]
    mean_ratio = float(np.mean(ratios))
    relative_spread = float((max(ratios)-min(ratios))/mean_ratio)
    gaps = [x["collapsing_nonzero_gap"] for x in rows]
    second_gaps = [x["second_collapsing_gap"] for x in rows]
    next_gaps = [x["next_gap_after_collapsing_pair"] for x in rows]
    pair_splits = [x["pair_relative_split"] for x in rows]

    assert all(x["quotient_nullity"] == 1 for x in rows)
    assert all(gaps[i+1] < gaps[i] for i in range(len(gaps)-1))
    assert all(x > 0.0 for x in next_gaps)
    assert max(pair_splits) < 1e-6
    assert all(second_gaps[i+1] < second_gaps[i] for i in range(len(second_gaps)-1))
    assert relative_spread < 1e-3

    return {
        "status": "PASS",
        "epistemic_label": "NUMERIC",
        "model": "Stachel M_T, 20 rigid bodies, 24 revolute joints",
        "method": "one-sided SVD of the 120x114 Jacobian after quotient by global SE(3)",
        "samples": rows,
        "endpoint_asymptotic": {
            "observed_scaling": "two equal smallest nonzero quotient singular values collapse linearly in delta=1/2-lambda",
            "estimated_slope": mean_ratio,
            "relative_spread_last_four_ratios": relative_spread,
            "second_collapsing_slope": float(np.mean([x["second_collapsing_gap"] / x["delta_to_endpoint"] for x in rows[-4:]])),
            "maximum_relative_split_of_collapsing_pair": max(pair_splits),
            "next_singular_value_minimum_after_pair": min(next_gaps),
            "interior_internal_nullity": 1,
            "inferred_endpoint_internal_nullity": "at least 3 for the continuous labelled Jacobian limit (one branch tangent plus two collapsing modes), conditional on stable endpoint labelling",
        },
        "interpretation": (
            "The M_T endpoint is a higher-order singular limit: two nearly equal nonzero "
            "quotient singular values collapse linearly together as lambda tends to 1/2. "
            "This supports two extra infinitesimal directions in the limiting labelled "
            "Jacobian, in addition to the branch tangent, if the endpoint labelling "
            "extends continuously. It does not establish finite integrability or "
            "continuation onto M_O."
        ),
        "scope": (
            "Numerical asymptotic evidence only. Exact endpoint rank, the nonlinear "
            "integrability of the extra infinitesimal mode, and an M_T-to-M_O path "
            "preserving all 24 revolute incidences remain OPEN."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
