#!/usr/bin/env python3
"""Construct an explicit 64-tetrahedron candidate from the six-bit Q6 state set.

This is a reproducible geometric candidate, not a claimed reconstruction of
Haramein's coordinates and not a tetrahedral mesh: the audit reports its
incidence obstruction explicitly.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from pathlib import Path

# Integer vectors. The first four were selected so every sign choice gives
# a nonzero tetrahedron; n5,n6 make all 64 projected Q6 vertices distinct.
AXES = (
    (-1, -1, 1),
    (0, -1, -2),
    (-2, 0, 2),
    (0, -1, 1),
    (-6, 7, -7),
    (-1, -2, 6),
)


def q6_vertices():
    return list(itertools.product((0, 1), repeat=6))


def flip(b, i):
    return tuple(x ^ (i == j) for j, x in enumerate(b))


def point(b):
    return tuple(sum((1 if bit == 0 else -1) * AXES[i][k]
                     for i, bit in enumerate(b)) for k in range(3))


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def sub(a, b):
    return tuple(a[i] - b[i] for i in range(3))


def construct():
    states = q6_vertices()
    coords = {b: point(b) for b in states}
    tetrahedra = {
        b: tuple(flip(b, i) for i in range(4))
        for b in states
    }
    volumes6 = {}
    for b, vertices in tetrahedra.items():
        p = [coords[v] for v in vertices]
        volumes6[b] = det3(sub(p[1], p[0]), sub(p[2], p[0]),
                           sub(p[3], p[0]))
    face_incidence = Counter()
    edge_incidence = Counter()
    for vertices in tetrahedra.values():
        for face in itertools.combinations(vertices, 3):
            face_incidence[tuple(sorted(face))] += 1
        for edge in itertools.combinations(vertices, 2):
            edge_incidence[tuple(sorted(edge))] += 1
    face_pairs = sum(1 for n in face_incidence.values() if n == 2)
    shared_edges = sum(1 for n in edge_incidence.values() if n == 2)
    return {
        "states": states,
        "coordinates": coords,
        "tetrahedra": tetrahedra,
        "determinants6": volumes6,
        "face_pairs": face_pairs,
        "shared_edges": shared_edges,
    }


def report():
    data = construct()
    dets = list(data["determinants6"].values())
    coords = data["coordinates"]
    return {
        "construction": "tau_b = conv{X(b xor e_i): i=1,2,3,4}",
        "q6_states": len(data["states"]),
        "tetrahedra": len(data["tetrahedra"]),
        "distinct_projected_vertices": len(set(coords.values())),
        "all_tetrahedra_nondegenerate": all(d != 0 for d in dets),
        "absolute_six_volume_determinant_range": [min(map(abs, dets)),
                                                   max(map(abs, dets))],
        "absolute_six_volume_determinant_spectrum": {
            str(value): sum(abs(d) == value for d in dets)
            for value in sorted(set(map(abs, dets)))
        },
        "ordinary_shared_triangular_faces": data["face_pairs"],
        "pairs_sharing_an_edge": data["shared_edges"],
        "geometric_interior_overlap": "not tested",
        "domain_tiling": "not tested",
        "interpretation": (
            "explicit Q6-derived 64-tetrahedron point configuration; "
            "not a face-to-face tetrahedral mesh"
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    result = report()
    rendered = json.dumps(result, indent=2)
    if args.json:
        args.json.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
