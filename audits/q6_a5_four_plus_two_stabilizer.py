#!/usr/bin/env python3
"""Exact A5 stabilizer audit for a coordinate 4+2 split of the six Q6 axes.

The signed-axis action is imported from T121 and reconstructed exactly over
Q(sqrt(5)). The audit asks whether a chosen pair of coordinate axes (equiv.
its complementary four-plane) is A5-invariant.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

from t121_q6_a5_three_plus_three_prime import build_audit


def coordinate_permutations():
    data = build_audit()
    actions = data["signed_actions"]
    permutations = set()
    for matrix in actions:
        # Matrix convention: column j is the signed image of axis j.
        perm = []
        for j in range(6):
            rows = [i for i in range(6) if matrix[i][j] != 0]
            if len(rows) != 1:
                raise ArithmeticError("T121 action is not a signed permutation")
            perm.append(rows[0])
        permutations.add(tuple(perm))
    if len(permutations) != 60:
        raise ArithmeticError(f"expected 60 induced coordinate actions, got {len(permutations)}")
    return tuple(sorted(permutations))


def permutation_order(p):
    identity = tuple(range(6))
    current = identity
    for order in range(1, 61):
        current = tuple(p[current[i]] for i in range(6))
        if current == identity:
            return order
    raise ArithmeticError("permutation order exceeded group order")


def run_audit():
    group = coordinate_permutations()
    pairs = tuple(itertools.combinations(range(6), 2))

    def image(pair, permutation):
        return tuple(sorted(permutation[i] for i in pair))

    unseen = set(pairs)
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {image(seed, p) for p in group}
        orbits.append(tuple(sorted(orbit)))
        unseen -= orbit

    stabilizers = {
        pair: tuple(p for p in group if image(pair, p) == pair)
        for pair in pairs
    }
    sizes = {len(stab) for stab in stabilizers.values()}
    order_profiles = {
        pair: tuple(sorted(permutation_order(p) for p in stabilizers[pair]))
        for pair in pairs
    }
    checks = {
        "A5_action_order_60": len(group) == 60,
        "all_15_two_axis_subsets_covered": sum(map(len, orbits)) == 15,
        "transitive_on_two_axis_subsets": len(orbits) == 1 and len(orbits[0]) == 15,
        "every_pair_stabilizer_order_4": sizes == {4},
        "each_pair_stabilizer_is_V4": all(
            order_profiles[pair] == (1, 2, 2, 2) for pair in pairs
        ),
        "no_A5_invariant_coordinate_4_plus_2_split": all(
            len(stabilizers[pair]) < len(group) for pair in pairs
        ),
    }
    return {
        "classification": "EXACT_FINITE_A5_ORBIT_STABILIZER_RESULT",
        "source": "T121 exact signed-axis A5 action on the six icosahedral axes",
        "group_order": len(group),
        "two_axis_subsets": 15,
        "orbit_sizes": [len(orbit) for orbit in orbits],
        "stabilizer_order_by_pair": sorted(sizes),
        "stabilizer_element_orders": sorted(set(order_profiles.values())),
        "interpretation": [
            "The A5 action is transitive on the 15 choices of two coordinate axes.",
            "A chosen 4+2 coordinate split has setwise stabilizer V4 of order 4.",
            "No coordinate 4+2 split is invariant under the full A5 action.",
            "T121's inequivalent invariant 3+3 decomposition is the symmetry-adapted split.",
            "This is a finite representation result, not a Lorentzian or dynamical reduction."
        ],
        "checks": checks,
        "pass": all(checks.values()),
    }


def main():
    result = run_audit()
    output = Path("audits/Q6_A5_4PLUS2_SPLIT_STABILIZER.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if not result["pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
