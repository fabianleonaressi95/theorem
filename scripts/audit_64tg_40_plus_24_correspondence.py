#!/usr/bin/env python3
"""Exact incidence reconstruction of the source-textual 40 + 24 split.

The 64-TG candidate is regenerated from the exact FCC/D3 coordinate model.
A tetrahedron's axial-octahedron incidence is the number of the six
axis-centred octahedral cavities for which one of its triangular faces is
an octahedron face.

The source description says that 24 tetrahedra are added as three at each
of the eight corner-star vertices, leaving a 40-tetrahedron star structure
formed from two 20-tetrahedron IVMs. This audit tests the 24 = 8 x 3 part
against exact integer incidence. It does NOT yet identify the two 20-cell
IVMs or prove the 10+6+3+1 layering.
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


def octahedron_faces(center):
    faces = []
    for signs in product((-1, 1), repeat=3):
        face = []
        for axis, sign in enumerate(signs):
            vertex = list(center)
            vertex[axis] += sign
            face.append(tuple(vertex))
        faces.append(tuple(sorted(face)))
    return sorted(faces)


def signed_six_volume(tetrahedron):
    """Signed 6-volume using the canonical lexicographic vertex order."""
    p0, p1, p2, p3 = tetrahedron
    u = tuple(p1[i] - p0[i] for i in range(3))
    v = tuple(p2[i] - p0[i] for i in range(3))
    w = tuple(p3[i] - p0[i] for i in range(3))
    return (
        u[0] * (v[1] * w[2] - v[2] * w[1])
        - u[1] * (v[0] * w[2] - v[2] * w[0])
        + u[2] * (v[0] * w[1] - v[1] * w[0])
    )


def audit():
    model = build_model()
    tetrahedra = [tuple(tuple(p) for p in tet) for tet in model["tetrahedra"]]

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

    # Count each axial cavity at most once per tetrahedron, even if future
    # models contain more than one common triangular face.
    axial_membership = {i: [] for i in range(len(tetrahedra))}
    for octa in axial_octahedra:
        faces = set(octahedron_faces(tuple(octa["center_n"])))
        for i, tet in enumerate(tetrahedra):
            if any(set(face).issubset(tet) for face in faces):
                axial_membership[i].append(tuple(octa["center_n"]))

    multiplicity = {
        i: len(centres) for i, centres in axial_membership.items()
    }
    assert Counter(multiplicity.values()) == Counter({0: 32, 1: 24, 3: 8})

    # The eight corner stars are independently defined by their eight
    # triangular octahedron faces. They partition the 64 cells (PR #884).
    corner_star_members = {}
    membership_count = Counter()
    for octa in corner_octahedra:
        center = tuple(octa["center_n"])
        faces = set(octahedron_faces(center))
        indices = [
            i for i, tet in enumerate(tetrahedra)
            if any(set(face).issubset(tet) for face in faces)
        ]
        assert len(indices) == 8
        corner_star_members[center] = indices
        membership_count.update(indices)
    assert set(membership_count) == set(range(64))
    assert set(membership_count.values()) == {1}

    per_star = []
    added_24 = set()
    base_40 = set()
    for center, indices in sorted(corner_star_members.items()):
        counts = Counter(multiplicity[i] for i in indices)
        assert counts == Counter({0: 4, 1: 3, 3: 1})
        added = sorted(i for i in indices if multiplicity[i] == 1)
        base = sorted(i for i in indices if multiplicity[i] != 1)
        assert len(added) == 3
        assert len(base) == 5
        added_24.update(added)
        base_40.update(base)
        per_star.append({
            "corner_octahedron_center_n": list(center),
            "star_size": len(indices),
            "axial_incidence_histogram": {
                str(k): counts[k] for k in (0, 1, 3)
            },
            "source_added_three_indices": added,
            "source_base_five_indices": base,
        })

    assert len(added_24) == 24
    assert len(base_40) == 40
    assert added_24.isdisjoint(base_40)
    assert added_24 | base_40 == set(range(64))
    assert Counter(multiplicity[i] for i in added_24) == Counter({1: 24})
    assert Counter(multiplicity[i] for i in base_40) == Counter({0: 32, 3: 8})

    # A canonical coordinate orientation splits the 40-cell complement
    # into 20 positive and 20 negative tetrahedra. This is a candidate
    # correspondence to the two 20-cell IVMs, not yet a geometric proof:
    # the 10+6+3+1 layer structure must still be reconstructed.
    orientation = {
        i: ("positive" if signed_six_volume(tet) > 0 else "negative")
        for i, tet in enumerate(tetrahedra)
    }
    base_orientation = Counter(orientation[i] for i in base_40)
    added_orientation = Counter(orientation[i] for i in added_24)
    assert base_orientation == Counter({"positive": 20, "negative": 20})
    assert added_orientation == Counter({"positive": 12, "negative": 12})

    return {
        "audit": "64TG_SOURCE_40_PLUS_24_AXIAL_INCIDENCE_RECONSTRUCTION",
        "coordinate_model": {
            "vertices": len(model["points"]),
            "edges": len(model["edges"]),
            "regular_tetrahedra": len(tetrahedra),
            "tetrahedron_edge_length": "a/2",
        },
        "six_axial_octahedra": 6,
        "axial_incidence_histogram": {
            str(k): Counter(multiplicity.values())[k] for k in (0, 1, 2, 3)
            if Counter(multiplicity.values())[k]
        },
        "source_40_plus_24_partition": {
            "base_40_indices": sorted(base_40),
            "added_24_indices": sorted(added_24),
            "base_40_axial_incidence": {"0": 32, "3": 8},
            "added_24_axial_incidence": {"1": 24},
            "partition_is_disjoint_and_exhaustive": True,
        },
        "eight_corner_stars": {
            "count": len(per_star),
            "per_star_counts": [[4, 3, 1] for _ in per_star],
            "added_cells_per_star": [3] * 8,
            "base_cells_per_star": [5] * 8,
            "records": per_star,
        },
        "candidate_two_ivm_orientation_split": {
            "canonical_orientation": "signed determinant under lexicographic vertex ordering",
            "base_40": {
                "positive": base_orientation["positive"],
                "negative": base_orientation["negative"],
            },
            "added_24": {
                "positive": added_orientation["positive"],
                "negative": added_orientation["negative"],
            },
            "interpretation": (
                "The 40-cell complement has an exact 20/20 signed-orientation "
                "split, a candidate for the two source IVMs; orientation count "
                "alone does not establish their internal geometry."
            ),
            "status": "EXACT_COUNT_CANDIDATE_GEOMETRY_OPEN",
        },
        "remaining_ivm_question": {
            "two_20_cell_ivms_identified": False,
            "10_6_3_1_layering_verified": False,
            "status": "OPEN",
            "reason": (
                "The exact incidence split identifies the source's 24 "
                "corner-associated cells and the complementary 40, but "
                "does not yet supply a source-faithful geometric rule "
                "partitioning those 40 into two IVMs with 10+6+3+1 layers."
            ),
        },
        "epistemic_status": {
            "24_added_cells_equal_eight_times_three": "EXACT_FROM_INTEGER_INCIDENCE",
            "complementary_40_cells": "EXACT_FROM_INTEGER_INCIDENCE",
            "two_20_cell_ivm_geometry": "CANDIDATE_20_PLUS_20_ORIENTATION_SPLIT_ONLY",
            "10_6_3_1_layering": "NOT_RECONSTRUCTED",
            "historical_identity_with_gin_haramein_diagram": "NOT_ESTABLISHED",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
