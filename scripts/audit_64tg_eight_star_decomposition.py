#!/usr/bin/env python3
"""Exact incidence audit of the eight corner-centred stellated-octahedron blocks.

The coordinate model is regenerated from the FCC/D3 lattice in
scripts.audit_64tg_fcc_coordinates. No floating-point geometry is used.
The eight corner-centred octahedra are tested as candidate star centres:
each of their eight triangular faces must be incident to exactly one of the
64 regular tetrahedra, and the eight resulting star blocks must partition
all 64 tetrahedra exactly once.

This verifies the 8 x 8 combinatorial/geometric decomposition of the
committed coordinate model. It does not derive the separate source-textual
40 + 24 construction.
"""
from __future__ import annotations

from collections import Counter
from itertools import product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from audit_64tg_fcc_coordinates import build_model


def _octahedron_faces(center):
    """Eight triangular faces of the octahedron c +/- e_i."""
    faces = []
    for signs in product((-1, 1), repeat=3):
        face = []
        for axis, sign in enumerate(signs):
            vertex = list(center)
            vertex[axis] += sign
            face.append(tuple(vertex))
        faces.append(tuple(sorted(face)))
    return sorted(faces)


def _tetrahedra_around_octahedron(model, octahedron):
    tetrahedra = [tuple(tuple(p) for p in tet) for tet in model["tetrahedra"]]
    face_to_tets = {}
    for face in _octahedron_faces(tuple(octahedron["center_n"])):
        incident = [
            i for i, tet in enumerate(tetrahedra)
            if all(v in tet for v in face)
        ]
        face_to_tets[face] = incident
    return face_to_tets


def audit():
    model = build_model()
    tetrahedra = [tuple(tuple(p) for p in tet) for tet in model["tetrahedra"]]
    inside = {tuple(tuple(p) for p in tet) for tet in model["inside_tetrahedra"]}
    outside = {tuple(tuple(p) for p in tet) for tet in model["outside_tetrahedra"]}

    corner_octahedra = [
        octa for octa in model["octahedra"]
        if all(abs(x) == 1 for x in octa["center_n"])
    ]
    axial_octahedra = [
        octa for octa in model["octahedra"]
        if sorted(abs(x) for x in octa["center_n"]) == [0, 0, 1]
    ]
    assert len(corner_octahedra) == 8
    assert len(axial_octahedra) == 6

    star_records = []
    star_membership = Counter()
    for octa in corner_octahedra:
        face_to_tets = _tetrahedra_around_octahedron(model, octa)
        assert len(face_to_tets) == 8
        assert all(len(indices) == 1 for indices in face_to_tets.values())
        indices = sorted({indices[0] for indices in face_to_tets.values()})
        assert len(indices) == 8
        for index in indices:
            star_membership[index] += 1
        members = [tetrahedra[i] for i in indices]
        assert sum(tet in inside for tet in members) == 7
        assert sum(tet in outside for tet in members) == 1
        star_records.append({
            "center_n": list(octa["center_n"]),
            "tetrahedron_indices": indices,
            "tetrahedra": len(indices),
            "inside_cuboctahedron": 7,
            "outside_cuboctahedron": 1,
            "octahedron_triangular_faces": 8,
            "each_octahedron_face_has_one_tetrahedron": True,
        })

    assert set(star_membership) == set(range(64))
    assert set(star_membership.values()) == {1}
    assert len(star_records) == 8
    assert sum(record["tetrahedra"] for record in star_records) == 64

    axial_records = []
    axial_membership = Counter()
    for octa in axial_octahedra:
        face_to_tets = _tetrahedra_around_octahedron(model, octa)
        assert len(face_to_tets) == 8
        assert all(len(indices) == 1 for indices in face_to_tets.values())
        indices = sorted({indices[0] for indices in face_to_tets.values()})
        assert len(indices) == 8
        axial_membership.update(indices)
        axial_records.append({
            "center_n": list(octa["center_n"]),
            "tetrahedron_indices": indices,
            "tetrahedra_incident": len(indices),
        })

    multiplicity_counts = Counter(
        axial_membership.get(i, 0) for i in range(64)
    )
    assert multiplicity_counts == Counter({0: 32, 1: 24, 3: 8})

    return {
        "audit": "64TG_EIGHT_CORNER_STAR_EXACT_DECOMPOSITION",
        "coordinate_model": {
            "vertices": len(model["points"]),
            "edges": len(model["edges"]),
            "regular_tetrahedra": len(tetrahedra),
            "edge_squared_distance_n": 2,
            "physical_edge_length": "a/2",
        },
        "octahedral_cavity_split": {
            "corner_centred_octahedra": len(corner_octahedra),
            "axial_centred_octahedra": len(axial_octahedra),
            "total_octahedra": len(model["octahedra"]),
        },
        "eight_star_partition": {
            "star_count": len(star_records),
            "tetrahedra_per_star": [r["tetrahedra"] for r in star_records],
            "unique_tetrahedra_covered": len(star_membership),
            "partition_multiplicity": dict(Counter(star_membership.values())),
            "inside_outside_per_star": [
                [r["inside_cuboctahedron"], r["outside_cuboctahedron"]]
                for r in star_records
            ],
            "stars": star_records,
        },
        "six_axial_cavity_incidence": {
            "tetrahedra_per_cavity": [
                r["tetrahedra_incident"] for r in axial_records
            ],
            "tetrahedron_multiplicity_distribution": {
                str(k): multiplicity_counts[k] for k in (0, 1, 2, 3)
                if multiplicity_counts[k]
            },
            "cavities": axial_records,
        },
        "source_40_plus_24_correspondence": {
            "status": "NOT_IDENTIFIED",
            "reason": (
                "The exact FCC model supplies an 8 x 8 corner-star partition "
                "and a separate 56 + 8 inside/outside split. Neither uniquely "
                "specifies the source-textual 40 + 24 construction."
            ),
        },
        "epistemic_status": {
            "63_vertices_240_edges_64_regular_tetrahedra": "EXACT_FROM_INTEGER_COORDINATES",
            "eight_corner_stars_partition_all_64_tetrahedra": "EXACT_FROM_INTEGER_INCIDENCE",
            "six_axial_octahedra_are_additional_overlapping_cavities": "EXACT_FROM_INTEGER_INCIDENCE",
            "40_plus_24_source_decomposition": "NOT_RECONSTRUCTED",
            "identity_with_every_historical_source_description": "NOT_ESTABLISHED",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
