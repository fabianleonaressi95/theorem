"""Representative Q6 link x Lorentz-generator matrix for 2+2 vs Palatini.

Samples 24 canonical links: for each of the six coordinate directions, one
edge with base Hamming weights 0, 1, 2 and 5. For each link, all six real
sl(2,C) generators are tested. The comparison is restricted to the ten
4-cells incident to that edge; all other cells have zero directional
support for that link variation.
"""
from __future__ import annotations

import itertools
import json
import math

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_2_2_pairing as p22
from audits import rgs_q6_cubical_cartan_2_2_pullback_comparison as cmp


def representative_links():
    edges = q.q6_edges()
    result = []
    for direction in range(6):
        other = [b for b in range(6) if b != direction]
        for weight in (0, 1, 2, 5):
            bits = other[:weight]
            base = sum(1 << b for b in bits)
            key = next((u, v) for u, v, d in edges
                       if d == direction and u == base)
            result.append((key, weight))
    return tuple(result)


def incident_cells(key):
    u, v = key
    direction = (u ^ v).bit_length() - 1
    selected = []
    for axes, base in q.q6_four_cells():
        mask = sum(1 << b for b in axes)
        if direction in axes and (u & ~mask) == base and (v & ~mask) == base:
            selected.append((axes, base))
    return tuple(selected)


def required_upper_faces(cells):
    faces = set()
    for axes, base in cells:
        for I in itertools.combinations(axes, 2):
            J = tuple(b for b in axes if b not in I)
            upper_base = base | sum(1 << b for b in I)
            faces.add((upper_base, J[0], J[1]))
    return tuple(sorted(faces))


def run_matrix():
    basis = q.lorentz_sl2_basis()
    records = []
    for key, weight in representative_links():
        cells = incident_cells(key)
        faces = required_upper_faces(cells)
        if len(cells) != 10:
            raise AssertionError(f"{key}: expected 10 incident 4-cells, got {len(cells)}")
        for generator_index, X in enumerate(basis):
            result = cmp.compare_2_2_to_curvature_sector(
                varied_link=key, X=X, cells=cells, faces=faces)
            records.append({
                "link": key,
                "base_hamming_weight": weight,
                "generator": generator_index,
                "incident_cells": len(cells),
                "upper_faces_evaluated": len(faces),
                **{name: result[name] for name in (
                    "pairing_2_2_holonomy_only",
                    "palatini_curvature_sector",
                    "curvature_sector_gap",
                    "palatini_coframe_transport_sector",
                    "palatini_total_link_derivative",
                )},
            })
    pairings = [abs(r["pairing_2_2_holonomy_only"]) for r in records]
    gaps = [abs(r["curvature_sector_gap"]) for r in records]
    curv = [abs(r["palatini_curvature_sector"]) for r in records]
    return {
        "cases": len(records),
        "links": len(representative_links()),
        "generators_per_link": len(basis),
        "link_base_hamming_weights": [0, 1, 2, 5],
        "pairing_nonzero_cases": sum(x > 1e-12 for x in pairings),
        "gap_nonzero_cases": sum(x > 1e-12 for x in gaps),
        "max_abs_pairing": max(pairings, default=0.0),
        "max_abs_curvature_sector": max(curv, default=0.0),
        "max_abs_gap": max(gaps, default=0.0),
        "records": records,
        "scope": (
            "representative 24-link x 6-generator matrix; each derivative "
            "is restricted to the ten incident 4-cells and exact for the "
            "implemented 80-term logarithm polynomial up to floating point"
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_matrix(), indent=2))
