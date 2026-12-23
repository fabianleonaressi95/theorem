#!/usr/bin/env python3
"""T326: exhaustive S4-orbit classification of the 64 T325 endpoint choices.

A bit on a tetrahedron edge records whether that edge uses the interior
continuation matching (0) or the alternative matching (1). S4 acts by
permuting the four tetrahedron vertices, hence the six unordered edges.
This is a coarse combinatorial quotient only: it does not assert that every
assignment is a realizable endpoint mechanism or that branch labels transform
geometrically without additional orientation data.
"""
from __future__ import annotations

import collections
import itertools
import json

VERTICES = tuple(range(4))
EDGES = tuple(itertools.combinations(VERTICES, 2))
PERMUTATIONS = tuple(itertools.permutations(VERTICES))
EDGE_INDEX = {edge: i for i, edge in enumerate(EDGES)}
GROUP_ORDER = len(PERMUTATIONS)


def act(mask: int, permutation: tuple[int, ...]) -> int:
    """Transport a binary edge assignment by a vertex permutation."""
    image = 0
    for index, (a, b) in enumerate(EDGES):
        if (mask >> index) & 1:
            edge_image = tuple(sorted((permutation[a], permutation[b])))
            image |= 1 << EDGE_INDEX[edge_image]
    return image


def orbit(mask: int) -> frozenset[int]:
    return frozenset(act(mask, p) for p in PERMUTATIONS)


def classify() -> dict:
    unseen = set(range(1 << len(EDGES)))
    representatives = []
    orbit_records = []

    while unseen:
        representative = min(unseen)
        members = orbit(representative)
        if not members <= unseen:
            raise AssertionError("S4 orbits must partition the 64 assignments")
        unseen.difference_update(members)

        stabilizer_order = sum(
            act(representative, p) == representative for p in PERMUTATIONS
        )
        orbit_size = len(members)
        if stabilizer_order * orbit_size != GROUP_ORDER:
            raise AssertionError("orbit-stabilizer identity failed")

        selected_edges = [
            list(EDGES[i]) for i in range(len(EDGES))
            if (representative >> i) & 1
        ]
        orbit_records.append({
            "representative_mask": representative,
            "selected_alternative_edges": selected_edges,
            "selected_edge_count": len(selected_edges),
            "orbit_size": orbit_size,
            "stabilizer_order": stabilizer_order,
            "orbit_masks": sorted(members),
        })
        representatives.append(representative)

    orbit_records.sort(key=lambda item: (
        item["selected_edge_count"], item["representative_mask"]
    ))
    orbit_size_histogram = dict(sorted(collections.Counter(
        item["orbit_size"] for item in orbit_records
    ).items()))

    total_covered = sum(item["orbit_size"] for item in orbit_records)
    result = {
        "status": "PASS" if (
            len(orbit_records) == 11
            and total_covered == 64
            and all(item["orbit_size"] * item["stabilizer_order"] == 24
                    for item in orbit_records)
        ) else "FAIL",
        "epistemic_status": "EXACT_COMBINATORIAL",
        "group": "S4 acting on the six unordered edges of K4",
        "group_order": GROUP_ORDER,
        "binary_assignments": 1 << len(EDGES),
        "orbit_count": len(orbit_records),
        "covered_assignments": total_covered,
        "orbit_size_histogram": orbit_size_histogram,
        "orbits": orbit_records,
        "interpretation": (
            "The 64 endpoint pairing bitstrings fall into 11 S4-orbits. "
            "This is the same unlabeled-graph classification on four vertices. "
            "It is only a quotient of the edge-choice data; it does not establish "
            "physical realizability, endpoint Jacobian rank, nonlinear "
            "integrability, or a finite M_T-to-M_O path."
        ),
        "scope": (
            "The action permutes tetrahedron vertices and transports edge bits. "
            "It does not yet encode any additional branch-label changes induced "
            "by oriented face-cycle conventions."
        ),
    }
    return result


if __name__ == "__main__":
    report = classify()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T326 S4 endpoint-orbit audit failed")
