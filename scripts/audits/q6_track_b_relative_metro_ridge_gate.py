#!/usr/bin/env python3
"""Necessary codimension-one pseudomanifold gate for every relative-metro prefix.

For N_r, retain a relative 6-simplex iff its parent birth rank is < r.
A PL 6-manifold with boundary must have every 5-face incident to one or
two retained 6-simplices. This audit detects incidence >2 exactly; it does
not certify vertex links are PL balls/spheres and does not prove an SDR.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import q6_track_b_relative_metro_staircase as metro


def audit_ridge_incidence(six_facets: np.ndarray,
                          six_birth_rank: np.ndarray,
                          prefix_count: int = 305) -> dict:
    """Check all 5-face incidences for N_r, r=0,...,prefix_count-1.

    A top simplex is active at prefix r exactly when birth < r. For each
    ridge, the third-smallest incident birth is therefore the first stage
    at which its incidence exceeds two.
    """
    facets = np.asarray(six_facets, dtype=np.int32)
    births = np.asarray(six_birth_rank, dtype=np.int32)
    if facets.ndim != 2 or facets.shape[1] != 7:
        raise ValueError("six_facets must have shape (n, 7)")
    if births.shape != (len(facets),):
        raise ValueError("six_birth_rank must have one entry per top simplex")
    if prefix_count < 1:
        raise ValueError("prefix_count must be positive")

    ridge_blocks = [np.delete(facets, i, axis=1) for i in range(7)]
    ridges = np.concatenate(ridge_blocks, axis=0)
    ridge_births = np.tile(births, 7)
    order = np.lexsort((ridge_births, ridges[:, 5], ridges[:, 4],
                        ridges[:, 3], ridges[:, 2], ridges[:, 1],
                        ridges[:, 0]))
    ridges = ridges[order]
    ridge_births = ridge_births[order]
    starts_mask = np.ones(len(ridges), dtype=bool)
    starts_mask[1:] = np.any(ridges[1:] != ridges[:-1], axis=1)
    starts = np.flatnonzero(starts_mask)
    ends = np.r_[starts[1:], len(ridges)]
    multiplicities = ends - starts

    offending = np.flatnonzero(multiplicities >= 3)
    earliest = None
    worst = 0
    offending_ridges = 0
    for group_index in offending:
        start, end = int(starts[group_index]), int(ends[group_index])
        # Within each ridge group, rows are ordered by birth.
        third_birth = int(ridge_births[start + 2])
        first_bad_prefix = third_birth + 1
        if first_bad_prefix < prefix_count:
            offending_ridges += 1
            worst = max(worst, int(multiplicities[group_index]))
            candidate = {
                "prefix_r": first_bad_prefix,
                "ridge": [int(x) for x in ridges[start]],
                "active_incidence": 3,
                "total_incidence_in_T_U": int(multiplicities[group_index]),
                "third_incident_birth_rank": third_birth,
            }
            if earliest is None or candidate["prefix_r"] < earliest["prefix_r"]:
                earliest = candidate

    return {
        "status": "EXACT_NO_OVERINCIDENCE" if earliest is None
                  else "EXACT_PSEUDOMANIFOLD_OBSTRUCTION",
        "prefixes_checked": prefix_count,
        "distinct_ridges_in_T_U": int(len(starts)),
        "ridges_with_total_incidence_at_least_3": int(len(offending)),
        "ridges_violating_some_prefix": offending_ridges,
        "maximum_total_ridge_incidence": int(multiplicities.max(initial=0)),
        "first_obstruction": earliest,
        "interpretation": (
            "Necessary codimension-one gate only; passing does not prove "
            "PL manifoldness, since vertex-link PL ball/sphere recognition "
            "and all lower-codimension link conditions remain open."
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = metro.build_relative_metro()
    report = audit_ridge_incidence(data["six_facets"], data["six_birth_rank"])
    payload = json.dumps(report, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n")
    print(payload)


if __name__ == "__main__":
    main()
