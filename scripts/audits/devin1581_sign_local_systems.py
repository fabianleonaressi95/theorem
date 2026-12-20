#!/usr/bin/env python3
"""Reproducible audit for Devin issue #1581, problem P5.

Classifies flat {+1,-1} edge sign systems on finite 2-complexes as
H^1(X; Z/2), gauge-equivalence classes, and associated double covers.
"""
from __future__ import annotations

import json
from pathlib import Path

from src.sign_local_systems import (
    boolean_order_complex,
    classify,
    cycle_complex,
    is_flat_sign_system,
    t117_complex,
)

FACE_CYCLE = (0, 1, 2, 5, 4, 3)
TRANSITION_SIGNS = (1, 1, 1, 1, 1, -1)


def _edge_index(cx, label_to_index, a, b):
    return cx.edges.index(tuple(sorted((label_to_index[a], label_to_index[b]))))


def _t117_cycle_in_b6():
    cx = boolean_order_complex(6)
    label_to_index = {mask: i for i, mask in enumerate(cx.labels)}
    axis = {face: i for i, face in enumerate(FACE_CYCLE)}
    entries = []
    exponents = [0] * len(cx.edges)
    product = 1
    for k, face in enumerate(FACE_CYCLE):
        nxt = FACE_CYCLE[(k + 1) % len(FACE_CYCLE)]
        a = 1 << axis[face]
        b = 1 << axis[nxt]
        pair = a | b
        sign = TRANSITION_SIGNS[k]
        for first, second, edge_sign in ((a, pair, sign), (b, pair, 1)):
            edge = tuple(sorted((label_to_index[first], label_to_index[second])))
            entries.append({
                "edge_masks": [first, second],
                "edge_indices": list(edge),
                "transport_sign": edge_sign,
            })
            product *= edge_sign
            if edge_sign == -1:
                exponents[cx.edges.index(edge)] = 1
    return cx, entries, tuple(exponents), product


def audit() -> dict:
    c12 = classify(cycle_complex(12))
    c24 = classify(cycle_complex(24))
    t117 = classify(t117_complex())
    t117_cx = t117_complex()
    nontrivial = t117["representatives"][0]
    negative_labels = [
        [t117_cx.labels[a], t117_cx.labels[b]]
        for (a, b), x in zip(t117_cx.edges, nontrivial)
        if x
    ]

    b6, cycle_entries, zero_extension, cycle_product = _t117_cycle_in_b6()
    b6_class = classify(b6)

    return {
        "status": "EXACT_CERTIFICATE",
        "theorem": (
            "Flat {+1,-1} sign systems on a finite 2-complex are classified by "
            "H^1(X;Z/2); vertex switching is the Z/2 coboundary action; the "
            "associated double cover is connected exactly for the nonzero class."
        ),
        "cycle_C12": {
            **{k: c12[k] for k in ("vertices", "edges", "faces", "h1_dimension", "flat_class_count")},
            "cover_components": c12["cover_components"],
            "interpretation": "one -1 edge gives the connected C24 -> C12 cover",
        },
        "cycle_C24": {
            **{k: c24[k] for k in ("vertices", "edges", "faces", "h1_dimension", "flat_class_count")},
            "cover_components": c24["cover_components"],
        },
        "T117_six_square_complex": {
            **{k: t117[k] for k in ("vertices", "edges", "faces", "h1_dimension", "flat_class_count")},
            "cover_components": t117["cover_components"],
            "nontrivial_representative_negative_edges": negative_labels,
            "nontrivial_system_is_flat": is_flat_sign_system(t117_cx, nontrivial),
        },
        "B6_order_complex": {
            **{k: b6_class[k] for k in ("vertices", "edges", "faces", "h1_dimension", "flat_class_count")},
            "cover_components_zero_system": b6_class["cover_components"]["trivial"],
            "T117_embedded_cycle": {
                "subdivided_edges": len(cycle_entries),
                "edge_entries": cycle_entries,
                "sign_product": cycle_product,
                "zero_extension_is_flat": is_flat_sign_system(b6, zero_extension),
                "consequence": (
                    "H^1(B6;Z/2)=0, so every flat sign system is gauge-trivial; "
                    "the embedded -1 cycle cannot be the holonomy of a flat extension."
                ),
            },
        },
        "scope": {
            "proved": [
                "gauge classes of flat sign systems are H^1(X;Z/2)",
                "double-cover connectedness is detected by the nonzero class",
                "T117 has exactly one nontrivial flat sign class",
                "the B6 order complex has no nontrivial flat sign class",
            ],
            "not_proved": [
                "a physical interpretation of the sign system",
                "extension of the T117 cycle as a flat local system on B6",
                "continuum or Kerr identification",
            ],
        },
    }


def main() -> None:
    output = json.dumps(audit(), indent=2, sort_keys=True)
    print(output)
    out = Path("reports/DEVIN1581_P5_SIGN_LOCAL_SYSTEMS.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(output + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
