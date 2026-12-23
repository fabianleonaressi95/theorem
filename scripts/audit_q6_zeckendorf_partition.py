#!/usr/bin/env python3
"""Audit the candidate Fibonacci/non-Fibonacci classification of Q6.

The candidate index map is n(a)=a+1 after fixation-relative relabelling.
This is an explicit coding convention, not a physiological derivation.
The script reuses the seed-31 synthetic scene and angular quantizer from
the Q6 sampling audits, then records class frequencies and octant
contingencies. It does not infer a one-to-one octant/Q6 map.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

B, D = 1.0, 4.0
EL = np.array([-B / 2, 0.0, 0.0])
ER = np.array([B / 2, 0.0, 0.0])
C = (EL + ER) / 2
F = np.array([0.0, 0.0, D])
FIBONACCI_1_13 = {1, 2, 3, 5, 8, 13}


def unit(v):
    n = np.linalg.norm(v)
    if n == 0:
        raise ValueError("zero vector")
    return v / n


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
    return (band * 2 + sign + (1 if v >= 0 else 0)) % 8


def ocular_zone(P, E):
    u, uf = ray(E, P), ray(E, F)
    ap, af = np.arctan2(u[0], u[2]), np.arctan2(uf[0], uf[2])
    vp = np.arctan2(u[1], np.hypot(u[0], u[2]))
    vf = np.arctan2(uf[1], np.hypot(uf[0], uf[2]))
    return zone(ap - af, vp - vf)


def octant(P):
    x, y, z = np.dot(P - F, EX), np.dot(P - F, EY), np.dot(P - F, ERAD)
    return (4 if x >= 0 else 0) + (2 if y >= 0 else 0) + (1 if z >= 0 else 0)


def index_class(a):
    n = a + 1
    return "F" if n in FIBONACCI_1_13 else "N"


def main():
    fixation_raw = (ocular_zone(F, EL), ocular_zone(F, ER))
    rng = np.random.default_rng(31)
    scene = [
        np.array([rng.uniform(-3, 3), rng.uniform(-1.5, 1.5),
                  rng.uniform(0.8, 8)])
        for _ in range(20000)
    ]

    class_counts = Counter()
    octant_class = defaultdict(Counter)
    q6_states = set()
    for P in scene:
        raw = (ocular_zone(P, EL), ocular_zone(P, ER))
        a = (raw[0] - fixation_raw[0]) % 8
        b = (raw[1] - fixation_raw[1]) % 8
        pair_class = index_class(a) + index_class(b)
        class_counts[pair_class] += 1
        octant_class[octant(P)][pair_class] += 1
        q6_states.add((a, b))

    result = {
        "candidate_index_map": "n(a)=a+1 after fixation-relative relabelling",
        "fibonacci_indices_1_to_13": sorted(FIBONACCI_1_13),
        "non_fibonacci_indices_1_to_13": sorted(set(range(1, 14)) - FIBONACCI_1_13),
        "fixation_raw_labels": list(fixation_raw),
        "fixation_relative_labels": [0, 0],
        "single_eye_classes_on_8_labels": {
            "Fibonacci": [a for a in range(8) if index_class(a) == "F"],
            "non_Fibonacci": [a for a in range(8) if index_class(a) == "N"],
        },
        "theoretical_q6_class_cardinalities": {
            "FF": 25, "FN": 15, "NF": 15, "NN": 9
        },
        "sample": {
            "seed": 31,
            "points": len(scene),
            "q6_states_reached": len(q6_states),
            "q6_states_possible": 64,
            "missing_states": sorted(
                [a, b] for a in range(8) for b in range(8)
                if (a, b) not in q6_states
            ),
            "class_counts": {k: class_counts[k] for k in ("FF", "FN", "NF", "NN")},
            "class_frequencies": {
                k: class_counts[k] / len(scene) for k in ("FF", "FN", "NF", "NN")
            },
            "octant_by_class": {
                str(o): {k: octant_class[o][k] for k in ("FF", "FN", "NF", "NN")}
                for o in range(8)
            },
        },
        "verdict": {
            "combinatorial_partition": "EXACT conditional on n(a)=a+1",
            "sample_frequencies": "NUMERIC for this seed and synthetic scene",
            "octant_to_unique_class": "NOT ESTABLISHED; multiple classes occur in each octant",
            "physiological_canonicality": "OPEN",
        },
    }
    out = Path(__file__).resolve().parents[1] / "audits" / "Q6_ZECKENDORF_PARTITION.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
