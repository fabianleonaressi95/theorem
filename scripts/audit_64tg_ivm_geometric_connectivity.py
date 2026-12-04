#!/usr/bin/env python3
"""Geometric-connectivity audit of the candidate 20+20 split in the 64-TG.

This audit deliberately separates an exact orientation count from an IVM
geometric identification.  It tests whether each signed 20-cell class is
connected through shared tetrahedral vertices, edges, or triangular faces.
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from itertools import combinations, product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from audit_64tg_fcc_coordinates import build_model
from audit_64tg_40_plus_24_correspondence import signed_six_volume


def component_sizes(vertices, adjacency):
    unseen = set(vertices)
    sizes = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        queue = deque([root])
        size = 0
        while queue:
            u = queue.popleft()
            size += 1
            for v in adjacency[u] & unseen:
                unseen.remove(v)
                queue.append(v)
        sizes.append(size)
    return sorted(sizes, reverse=True)


def audit():
    model = build_model()
    tetrahedra = [tuple(tuple(p) for p in tet) for tet in model["tetrahedra"]]

    axial_centres = [
        tuple(oct["center_n"]) for oct in model["octahedra"]
        if sorted(abs(x) for x in oct["center_n"]) == [0, 0, 1]
    ]
    def octahedron_faces(center):
        result = set()
        for signs in product((-1, 1), repeat=3):
            tri = []
            for axis, sign in enumerate(signs):
                vertex = list(center)
                vertex[axis] += sign
                tri.append(tuple(vertex))
            result.add(tuple(sorted(tri)))
        return result

    axial_faces = [octahedron_faces(c) for c in axial_centres]
    incidence = {}
    for i, tet in enumerate(tetrahedra):
        incidence[i] = sum(
            any(set(face).issubset(tet) for face in faces)
            for faces in axial_faces
        )
    base40 = {i for i, count in incidence.items() if count != 1}
    assert len(base40) == 40

    signed = {
        i: ("positive" if signed_six_volume(tet) > 0 else "negative")
        for i, tet in enumerate(tetrahedra)
    }
    classes = {
        sign: {i for i in base40 if signed[i] == sign}
        for sign in ("positive", "negative")
    }
    assert {k: len(v) for k, v in classes.items()} == {
        "positive": 20, "negative": 20
    }

    owners = {
        1: defaultdict(list),
        2: defaultdict(list),
        3: defaultdict(list),
    }
    for i, tet in enumerate(tetrahedra):
        for size in (1, 2, 3):
            for face in combinations(tet, size):
                owners[size][tuple(sorted(face))].append(i)

    adjacency = {}
    for size in (1, 2, 3):
        graph = {i: set() for i in range(64)}
        for members in owners[size].values():
            for i, j in combinations(members, 2):
                graph[i].add(j)
                graph[j].add(i)
        adjacency[size] = graph

    result_classes = {}
    for sign, members in classes.items():
        result_classes[sign] = {
            "tetrahedra": len(members),
            "shared_vertex_component_sizes": component_sizes(
                members, adjacency[1]
            ),
            "shared_edge_component_sizes": component_sizes(
                members, adjacency[2]
            ),
            "shared_triangular_face_component_sizes": component_sizes(
                members, adjacency[3]
            ),
            "shared_vertex_degree_histogram": dict(sorted(Counter(
                len(adjacency[1][i] & members) for i in members
            ).items())),
        }

    return {
        "audit": "64TG_CANDIDATE_IVM_GEOMETRIC_CONNECTIVITY",
        "base40_count": len(base40),
        "orientation_split": {
            sign: len(members) for sign, members in classes.items()
        },
        "base40_shared_vertex_component_sizes": component_sizes(
            base40, adjacency[1]
        ),
        "orientation_classes": result_classes,
        "interpretation": {
            "orientation_split_is_a_geometric_two_ivm_partition": False,
            "reason": (
                "Each 20-cell signed class is disconnected under shared-vertex "
                "incidence (component sizes 16+1+1+1+1), and has no shared-edge "
                "or shared-triangular-face adjacency within the class. The "
                "20/20 determinant count is therefore not a geometric IVM "
                "decomposition under these natural contact relations."
            ),
            "10_6_3_1_layers_reconstructed": False,
            "status": "EXACT_NEGATIVE_AUDIT_OF_ORIENTATION_PARTITION; IVM_PARTITION_OPEN",
        },
        "epistemic_status": {
            "base40_partition": "EXACT_FROM_INTEGER_AXIAL_INCIDENCE",
            "20_plus_20_orientation_count": "EXACT_ARITHMETIC_COUNT_ONLY",
            "orientation_classes_as_ivms": "REJECTED_AS_CONTACT_CONNECTED_IVMS",
            "alternative_two_ivm_partition": "OPEN",
            "10_6_3_1_layering": "OPEN",
            "historical_identity": "NOT_ESTABLISHED",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
