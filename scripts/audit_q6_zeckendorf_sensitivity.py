#!/usr/bin/env python3
"""Sensitivity audit for the Q6 Fibonacci/non-Fibonacci coding.

Candidate convention: n(a)=a+1 after fixation-relative relabelling.
We sweep the three legacy angular thresholds by a common scale factor and
stratify the same seed-31 synthetic scene by (i) Euclidean radius from F
and (ii) signed coordinate along the fixation-radial axis.

This is a numerical robustness audit, not a physiological calibration.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

B, D, N = 1.0, 4.0, 20_000
EL = np.array([-B / 2, 0.0, 0.0])
ER = np.array([B / 2, 0.0, 0.0])
F = np.array([0.0, 0.0, D])
C = (EL + ER) / 2
FIBONACCI = {1, 2, 3, 5, 8, 13}
SCALES = [0.5, 0.75, 1.0, 1.25, 1.5, 2.0]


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


def zone(h, v, scale):
    ah = abs(h)
    band = (0 if ah < 0.05 * scale else
            1 if ah < 0.15 * scale else
            2 if ah < 0.35 * scale else 3)
    sign = 0 if h >= 0 else 1
    return (band * 2 + sign + (1 if v >= 0 else 0)) % 8


def ocular_zone(P, E, scale):
    u, uf = ray(E, P), ray(E, F)
    ap, af = np.arctan2(u[0], u[2]), np.arctan2(uf[0], uf[2])
    vp = np.arctan2(u[1], np.hypot(u[0], u[2]))
    vf = np.arctan2(uf[1], np.hypot(uf[0], uf[2]))
    return zone(ap - af, vp - vf, scale)


def octant(P):
    x, y, z = np.dot(P - F, EX), np.dot(P - F, EY), np.dot(P - F, ERAD)
    return ((4 if x >= 0 else 0) +
            (2 if y >= 0 else 0) +
            (1 if z >= 0 else 0))


def eye_class(a):
    return "F" if a + 1 in FIBONACCI else "N"


def main():
    rng = np.random.default_rng(31)
    scene = np.array([
        [rng.uniform(-3, 3), rng.uniform(-1.5, 1.5), rng.uniform(0.8, 8)]
        for _ in range(N)
    ])
    fixation_raw = (ocular_zone(F, EL, 1.0), ocular_zone(F, ER, 1.0))
    radius = np.linalg.norm(scene - F, axis=1)
    axial = (scene - F) @ ERAD
    radius_edges = np.quantile(radius, [0.25, 0.5, 0.75])
    axial_edges = np.quantile(axial, [0.25, 0.5, 0.75])

    report = {
        "metadata": {
            "seed": 31, "points": N,
            "thresholds_radians_base": [0.05, 0.15, 0.35],
            "scale_factors": SCALES,
            "fixation_raw_labels_at_base_thresholds": list(fixation_raw),
            "fixation_relative_labels": [0, 0],
            "radius_quartile_edges": radius_edges.tolist(),
            "signed_radial_axis_quartile_edges": axial_edges.tolist(),
            "candidate_index_map": "n(a)=a+1",
            "warning": "synthetic scene and legacy angular quantizer; not physiological validation"
        },
        "theoretical_class_sizes": {"FF": 25, "FN": 15, "NF": 15, "NN": 9},
        "sweeps": []
    }

    for scale in SCALES:
        counts = Counter()
        by_radius = defaultdict(Counter)
        by_axial = defaultdict(Counter)
        by_octant = defaultdict(Counter)
        states = set()

        for P, r, z in zip(scene, radius, axial):
            raw_l = ocular_zone(P, EL, scale)
            raw_r = ocular_zone(P, ER, scale)
            a = (raw_l - fixation_raw[0]) % 8
            b = (raw_r - fixation_raw[1]) % 8
            pair = (a, b)
            states.add(pair)
            label = eye_class(a) + eye_class(b)
            counts[label] += 1
            by_radius[int(np.searchsorted(radius_edges, r, side="right"))][label] += 1
            by_axial[int(np.searchsorted(axial_edges, z, side="right"))][label] += 1
            by_octant[octant(P)][label] += 1

        all_states = {(a, b) for a in range(8) for b in range(8)}
        missing = sorted(all_states - states)
        class_names = ["FF", "FN", "NF", "NN"]

        def normalized(counter, total):
            return {k: counter.get(k, 0) / total for k in class_names}

        def bins_table(table):
            return {
                str(i): {
                    "n": sum(table[i].values()),
                    "counts": {k: table[i].get(k, 0) for k in class_names},
                    "frequencies": normalized(table[i], sum(table[i].values()))
                }
                for i in range(4)
            }

        octant_classes = {
            str(i): {
                "n": sum(by_octant[i].values()),
                "class_count": sum(1 for k in class_names if by_octant[i].get(k, 0)),
                "counts": {k: by_octant[i].get(k, 0) for k in class_names}
            }
            for i in range(8)
        }

        report["sweeps"].append({
            "threshold_scale": scale,
            "thresholds_radians": [0.05 * scale, 0.15 * scale, 0.35 * scale],
            "class_counts": {k: counts.get(k, 0) for k in class_names},
            "class_frequencies": normalized(counts, N),
            "q6_states_reached": len(states),
            "q6_states_missing": [list(x) for x in missing],
            "radius_quartiles": bins_table(by_radius),
            "signed_radial_axis_quartiles": bins_table(by_axial),
            "octants": octant_classes,
            "all_octants_contain_all_four_classes": all(
                octant_classes[str(i)]["class_count"] == 4 for i in range(8)
            )
        })

    report["verdict"] = {
        "index_partition": "EXACT conditional on n(a)=a+1",
        "threshold_robustness": "NUMERIC; evaluate variation across sweep, not invariant",
        "radial_dependence": "NUMERIC; class frequencies stratified by radius and signed radial axis",
        "octant_relation": "NUMERIC; inspect class multiplicity per octant at each threshold scale",
        "physiological_canonicality": "OPEN"
    }

    out = Path(__file__).resolve().parents[1] / "audits" / "Q6_ZECKENDORF_SENSITIVITY.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
