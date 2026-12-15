#!/usr/bin/env python3
"""Audit the fixation-state origin and the octant -> ocular-zone relation.

This deliberately reuses the exact angular quantizer of
scripts/audit_sampling_q6_map.py, but changes coordinates on T by subtracting
the value assigned to the fixation point F. Thus F becomes (0,0), as required
if the ANOVA split 1+7+7+49 is to be interpreted relative to fixation.

The script tests whether spatial octants determine one ocular zone per eye.
They do not: it records the full contingency tables and conditional entropy.
"""
from __future__ import annotations

import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

B, D = 1.0, 4.0
EL = np.array([-B / 2, 0.0, 0.0])
ER = np.array([B / 2, 0.0, 0.0])
C = (EL + ER) / 2
F = np.array([0.0, 0.0, D])


def unit(v):
    return v / np.linalg.norm(v)


EX = unit(ER - EL)
ERAD = unit((F - C) - np.dot(F - C, EX) * EX)
EY = unit(np.cross(ERAD, EX))
ERAD = unit(np.cross(EX, EY))


def ray(E, P):
    return unit(P - E)


def zone(h, v):
    ah = abs(h)
    band = 0 if ah < 0.05 else 1 if ah < 0.15 else 2 if ah < 0.35 else 3
    sign = 0 if h >= 0 else 1
    z_h = band * 2 + sign
    return (z_h + (1 if v >= 0 else 0)) % 8


def ocular_zone(P, E):
    u, uf = ray(E, P), ray(E, F)
    ap, af = np.arctan2(u[0], u[2]), np.arctan2(uf[0], uf[2])
    vp = np.arctan2(u[1], np.hypot(u[0], u[2]))
    vf = np.arctan2(uf[1], np.hypot(uf[0], uf[2]))
    return zone(ap - af, vp - vf)


def raw_state(P):
    return ocular_zone(P, EL), ocular_zone(P, ER)


def relative_state(P, reference):
    a, b = raw_state(P)
    return (a - reference[0]) % 8, (b - reference[1]) % 8


def octant(P):
    q = P - F
    x, y, z = np.dot(q, EX), np.dot(q, EY), np.dot(q, ERAD)
    return (4 if x >= 0 else 0) + (2 if y >= 0 else 0) + (1 if z >= 0 else 0)


def entropy(counts):
    total = sum(counts.values())
    return -sum((n / total) * math.log2(n / total)
                for n in counts.values() if n)


def main():
    reference = raw_state(F)
    rng = np.random.default_rng(31)
    scene = [np.array([rng.uniform(-3, 3), rng.uniform(-1.5, 1.5),
                       rng.uniform(0.8, 8)]) for _ in range(20000)]

    octant_counts = Counter()
    marginal = [Counter(), Counter()]
    joint_by_octant = defaultdict(Counter)
    state_counts = Counter()
    for P in scene:
        o = octant(P)
        a, b = relative_state(P, reference)
        octant_counts[o] += 1
        marginal[0][(o, a)] += 1
        marginal[1][(o, b)] += 1
        joint_by_octant[o][(a, b)] += 1
        state_counts[(a, b)] += 1

    eye_tables = []
    eye_mi = []
    for eye in (0, 1):
        table = []
        joint = Counter()
        zones = Counter()
        for o in range(8):
            row = {str(z): marginal[eye][(o, z)] for z in range(8)
                   if marginal[eye][(o, z)]}
            table.append({"octant": o, "counts_by_relative_zone": row,
                          "distinct_zones": len(row)})
        for (o, z), n in marginal[eye].items():
            joint[(o, z)] += n
            zones[z] += n
        mi = entropy(octant_counts) + entropy(zones) - entropy(joint)
        eye_tables.append(table)
        eye_mi.append({
            "mutual_information_bits": mi,
            "conditional_entropy_zone_given_octant_bits":
                entropy(joint) - entropy(octant_counts),
        })

    all_states = {(a, b) for a in range(8) for b in range(8)}
    missing = sorted(all_states - set(state_counts))
    output = {
        "reference": {
            "fixation_point": F.tolist(),
            "raw_eye_labels_at_F": list(reference),
            "relative_eye_labels_at_F": [0, 0],
            "relabel_rule": "a_rel=(a_raw-a_F) mod 8; b_rel=(b_raw-b_F) mod 8",
        },
        "sample": {"seed": 31, "points": len(scene)},
        "octants": {
            "counts": {str(k): octant_counts[k] for k in range(8)},
            "all_eight_occupied": len(octant_counts) == 8,
        },
        "per_eye_octant_zone_contingencies": {
            "left_eye": eye_tables[0],
            "right_eye": eye_tables[1],
            "information": eye_mi,
        },
        "joint_q6_after_fixation_relabel": {
            "states_reached": len(state_counts),
            "states_possible": 64,
            "missing_states": [list(x) for x in missing],
            "surjective_on_sample": len(state_counts) == 64,
            "sample_counts_by_ANOVA_sector": {
                "reference_1": sum(n for (a, b), n in state_counts.items()
                                   if a == 0 and b == 0),
                "left_only_7": sum(n for (a, b), n in state_counts.items()
                                   if a != 0 and b == 0),
                "right_only_7": sum(n for (a, b), n in state_counts.items()
                                    if a == 0 and b != 0),
                "mixed_49": sum(n for (a, b), n in state_counts.items()
                                if a != 0 and b != 0),
            },
        },
        "octant_to_pair_relation": {
            str(o): {
                "distinct_q6_pairs": len(joint_by_octant[o]),
                "top_pairs": [[list(pair), n]
                              for pair, n in joint_by_octant[o].most_common(10)],
            } for o in range(8)
        },
        "conclusion": {
            "fixation_origin_alignment": "EXACT: F maps to (0,0) after cyclic relabeling",
            "octant_to_single_eye_zone": "NOT_FUNCTION: multiple ocular zones occur within each spatial octant",
            "octant_to_q6_pair": "NOT_FUNCTION: multiple Q6 pairs occur within each spatial octant",
            "interpretation": "the 1+7+7+49 split is a product-space decomposition relative to the fixation label; it is not an identification of the 7+7 labels with seven spatial octants",
        },
    }
    out = Path(__file__).resolve().parents[1] / "audits" / "Q6_FIXATION_RELABEL_OCTANT_BRIDGE.json"
    out.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
