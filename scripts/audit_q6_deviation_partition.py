#!/usr/bin/env python3
"""Audit: partition of Q6 = T x T (8x8=64) by deviation from reference.

Q6 = T_L (x) T_R, each factor has 8 states with a distinguished reference.
Decomposition by deviation pattern (d_L, d_R) in {0,1}^2:
  (0,0): 1 state   (both at reference)
  (1,0): 7 states  (left deviates, right at ref)
  (0,1): 7 states  (right deviates, left at ref)
  (1,1): 49 states (both deviate)
Total 64 = 1 + 7 + 7 + 49  -- EXACT as a set partition.

This does NOT require T = 1 (+) V as a group representation: the
partition is combinatorial. The group-theoretic reading additionally
needs an action on 8 points with orbit structure {1,7}.
"""
import json
from itertools import product
from pathlib import Path


def audit():
    T = list(range(8))
    REF = 0  # distinguished reference state per factor
    states = list(product(T, T))
    assert len(states) == 64

    def deviates(s):
        return s != REF

    blocks = {}
    for s in states:
        key = (deviates(s[0]), deviates(s[1]))
        blocks.setdefault(key, []).append(s)

    sizes = {str(k): len(v) for k, v in sorted(blocks.items())}
    # map to labels
    label = {(False, False): "1_ref", (True, False): "7_L",
             (False, True): "7_R", (True, True): "49_mixed"}
    partition = {label[k]: sorted(v) for k, v in blocks.items()}

    # symmetry check: swap (t,s)->(s,t) must preserve block sizes
    swap_ok = all(
        len([s for s in states if (s[1], s[0]) in set(partition[label[k]])])
        == len(partition[label[k]])
        for k in blocks
    )

    # group-rep reading: does an order-8 action give T = 1 (+) V (dim 7)?
    # Regular rep of Z2^3 -> eight 1-dim irreps, NOT 1+7.
    # Candidate: permutation rep of a group acting on 8 pts with orbits {1,7}.
    # For orbit of 7 with 2-transitive action: perm rep = 1 + 6-dim irrep
    # -> total decomposition 1 + (1+6) = 1+7 as vector spaces but the "7"
    # is not irreducible. Flag honestly.
    group_reading = {
        "regular_Z2_3": "eight 1-dim irreps -- NOT 1+7",
        "orbit_1_plus_7_2transitive": "1 + (1+6): the 7 is reducible",
        "verdict": "1+7+7+49 is EXACT as partition; as irrep "
                   "decomposition it needs a different T",
    }

    return {
        "partition_sizes": sizes,
        "sum": sum(sizes.values()),
        "identity": "64 = 1 + 7 + 7 + 49",
        "swap_symmetric": swap_ok,
        "group_reading": group_reading,
        "status": "EXACT (combinatorial partition); CONDITIONAL (irrep reading)",
    }


if __name__ == "__main__":
    result = audit()
    out = Path(__file__).resolve().parents[1] / "audits" / "q6_deviation_partition.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in
                      ("partition_sizes", "sum", "identity",
                       "swap_symmetric", "status")}, indent=2))
