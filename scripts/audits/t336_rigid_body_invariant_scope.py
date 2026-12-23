#!/usr/bin/env python3
"""T336: audit whether the frozen T335 witness is a rigid-body distance invariant.

A distance between two marked points is automatically preserved by rigid
body motion only when both points are fixed in the same rigid body.  T336
checks this necessary incidence condition for the two T335 hinge points and
enumerates all pairs of hinge incidences sharing a body.  It deliberately
does not infer global non-invariance from failure of this sufficient test:
other closed-loop constraints could still fix the distance.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data

LABEL_A = (("panel", (-1, -1, -1)), ("dap", 3))
LABEL_B = (("panel", (1, -1, -1)), ("dap", 5))


def body_set(record):
    return {tuple(record["panel_id"]), tuple(record["dap_id"])}


def find_label(records, label):
    panel, dap = label
    hits = [
        i for i, record in enumerate(records)
        if tuple(record["panel_id"]) == tuple(panel)
        and tuple(record["dap_id"]) == tuple(dap)
    ]
    if len(hits) != 1:
        raise AssertionError(f"expected one incidence for {label}, got {hits}")
    return hits[0]


def common_body_distance(a, b, common_body):
    if common_body[0] == "panel":
        pa, pb = a["panel_point"], b["panel_point"]
    else:
        pa, pb = a["dap_point"], b["dap_point"]
    return float(math.dist(pa, pb))


def audit():
    body_ids, records = body_local_joint_data(0.5)
    if len(body_ids) != 20 or len(records) != 24:
        raise AssertionError("T323 body/joint cardinalities changed")

    ia, ib = find_label(records, LABEL_A), find_label(records, LABEL_B)
    common = sorted(body_set(records[ia]) & body_set(records[ib]))
    if common:
        raise AssertionError(
            "T335 witness unexpectedly shares a rigid body; revise this audit"
        )

    shared_body_pairs = []
    for i in range(len(records)):
        for j in range(i + 1, len(records)):
            common_bodies = sorted(body_set(records[i]) & body_set(records[j]))
            for body in common_bodies:
                shared_body_pairs.append({
                    "incidence_indices": [i, j],
                    "shared_body": list(body),
                    "body_local_point_distance": common_body_distance(
                        records[i], records[j], body
                    ),
                })

    result = {
        "status": "PASS",
        "body_count": len(body_ids),
        "revolute_incidence_count": len(records),
        "frozen_T335_labels": [LABEL_A, LABEL_B],
        "resolved_incidence_indices": [ia, ib],
        "label_A_bodies": [list(x) for x in sorted(body_set(records[ia]))],
        "label_B_bodies": [list(x) for x in sorted(body_set(records[ib]))],
        "common_rigid_bodies_for_T335_pair": common,
        "T335_pair_is_single_body_rigidity_invariant": bool(common),
        "shared_body_incidence_pair_count": len(shared_body_pairs),
        "shared_body_pair_examples": shared_body_pairs[:12],
        "logical_conclusion": (
            "The T335 scalar is not directly certified by the elementary "
            "same-rigid-body distance invariant: its two hinge points belong "
            "to disjoint pairs of bodies. This does not prove that the scalar "
            "varies on the full constraint variety; closed-loop constraints "
            "may impose additional relations. A full-variety obstruction "
            "still requires an identity on all F^{-1}(0), or a certified "
            "continuation/component argument."
        ),
        "epistemic_status": (
            "EXACT_FINITE_INCIDENCE_CHECK; NO_GLOBAL_NONINVARIANCE_CLAIM; "
            "FULL_CONFIGURATION_VARIETY_OBSTRUCTION_OPEN"
        ),
    }
    return result


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T336 rigid-body invariant scope audit failed")
