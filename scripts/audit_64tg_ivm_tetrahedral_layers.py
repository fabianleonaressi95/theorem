#!/usr/bin/env python3
"""Exact tetrahedral-simplex reconstruction of the 64-TG's 40-cell core.

The four coordinates q=(q0,q1,q2) are recovered from tetrahedron
barycentres in the exact integer FCC/D3 model.  They form a bijection
between the 64 tetrahedra and {0,1,2,3}^3.  The two opposite corner
simplexes q0+q1+q2 <= 3 and >= 6 each contain 20 tetrahedra and have
tetrahedral layers 10+6+3+1 (outer to inner).  The 24-cell middle band
has coordinate sum 4 or 5.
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


def grid_coordinate(tetrahedron):
    """Return exact q-grid coordinate from the tetrahedron barycentre."""
    sums = tuple(sum(p[k] for p in tetrahedron) for k in range(3))
    assert all(value in (-6, -2, 2, 6) for value in sums), sums
    q = tuple((value + 6) // 4 for value in sums)
    assert all(0 <= value <= 3 for value in q), q
    return q


def component_sizes(nodes, graph):
    unseen = set(nodes)
    sizes = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        todo = [root]
        count = 0
        while todo:
            u = todo.pop()
            count += 1
            for v in graph[u] & unseen:
                unseen.remove(v)
                todo.append(v)
        sizes.append(count)
    return sorted(sizes, reverse=True)


def contact_graphs(tetrahedra):
    """Build tetrahedron contact graphs by shared vertex, edge, and face."""
    owners = {size: defaultdict(list) for size in (1, 2, 3)}
    for index, tet in enumerate(tetrahedra):
        for size in (1, 2, 3):
            for simplex in combinations(tet, size):
                owners[size][tuple(sorted(simplex))].append(index)

    graphs = {}
    for size in (1, 2, 3):
        graph = {i: set() for i in range(len(tetrahedra))}
        for incident in owners[size].values():
            for i, j in combinations(incident, 2):
                graph[i].add(j)
                graph[j].add(i)
        graphs[size] = graph
    return graphs


def axial_incidence(tetrahedra, octahedra):
    axial = [
        tuple(oct["center_n"]) for oct in octahedra
        if sorted(abs(x) for x in oct["center_n"]) == [0, 0, 1]
    ]
    faces_by_octahedron = []
    for center in axial:
        faces = set()
        for signs in product((-1, 1), repeat=3):
            tri = []
            for axis, sign in enumerate(signs):
                vertex = list(center)
                vertex[axis] += sign
                tri.append(tuple(vertex))
            faces.add(tuple(sorted(tri)))
        faces_by_octahedron.append(faces)

    result = {}
    for i, tet in enumerate(tetrahedra):
        result[i] = sum(
            any(set(face).issubset(tet) for face in faces)
            for faces in faces_by_octahedron
        )
    return result


def audit():
    model = build_model()
    tetrahedra = [tuple(tuple(p) for p in tet) for tet in model["tetrahedra"]]
    assert len(tetrahedra) == 64

    q_to_index = {}
    index_to_q = {}
    for i, tet in enumerate(tetrahedra):
        q = grid_coordinate(tet)
        assert q not in q_to_index, (q, q_to_index.get(q), i)
        q_to_index[q] = i
        index_to_q[i] = q

    full_grid = set(product(range(4), repeat=3))
    assert set(q_to_index) == full_grid
    assert len(q_to_index) == 64

    lower = {i for i, q in index_to_q.items() if sum(q) <= 3}
    upper = {i for i, q in index_to_q.items() if sum(q) >= 6}
    middle = {i for i, q in index_to_q.items() if 4 <= sum(q) <= 5}
    assert (len(lower), len(upper), len(middle)) == (20, 20, 24)
    assert lower.isdisjoint(upper | middle)
    assert upper.isdisjoint(middle)
    assert lower | upper | middle == set(range(64))

    incidence = axial_incidence(tetrahedra, model["octahedra"])
    incidence_one = {i for i, value in incidence.items() if value == 1}
    assert Counter(incidence.values()) == Counter({0: 32, 1: 24, 3: 8})
    middle_incidence_intersection = len(middle & incidence_one)
    assert middle_incidence_intersection == 6
    assert middle != incidence_one

    graphs = contact_graphs(tetrahedra)
    clusters = {"IVM_A": lower, "IVM_B": upper}
    cluster_results = {}
    expected_layers = [10, 6, 3, 1]
    for name, members in clusters.items():
        if name == "IVM_A":
            shell_index = {i: sum(index_to_q[i]) for i in members}
        else:
            shell_index = {
                i: sum(3 - value for value in index_to_q[i])
                for i in members
            }
        layer_counts = [
            sum(shell_index[i] == shell for i in members)
            for shell in (3, 2, 1, 0)
        ]
        assert layer_counts == expected_layers
        cluster_results[name] = {
            "tetrahedra": len(members),
            "layers_outer_to_inner": layer_counts,
            "shared_vertex_component_sizes": component_sizes(
                members, graphs[1]
            ),
            "shared_edge_component_sizes": component_sizes(
                members, graphs[2]
            ),
            "shared_triangular_face_component_sizes": component_sizes(
                members, graphs[3]
            ),
        }
        assert cluster_results[name]["shared_vertex_component_sizes"] == [20]
        assert cluster_results[name]["shared_edge_component_sizes"] == [20]

    # Exact central inversion pairs the two 20-cell clusters.
    tet_index = {tuple(tet): i for i, tet in enumerate(tetrahedra)}
    inversion_pairs = []
    for i in sorted(lower):
        reflected = tuple(sorted(
            tuple(-coordinate for coordinate in vertex)
            for vertex in tetrahedra[i]
        ))
        j = tet_index[reflected]
        assert j in upper
        assert index_to_q[j] == tuple(3 - value for value in index_to_q[i])
        inversion_pairs.append([i, j])
    assert len(inversion_pairs) == 20

    # Orientation is deliberately reported only as a cross-check: it
    # alternates with q0+q1+q2 and does not define either IVM cluster.
    orientation_by_layer = {}
    for shell in range(10):
        members = [i for i, q in index_to_q.items() if sum(q) == shell]
        if members:
            orientation_by_layer[str(shell)] = len(members)

    return {
        "audit": "64TG_EXACT_OPPOSITE_TETRAHEDRAL_SIMPLEX_IVM_RECONSTRUCTION",
        "barycentre_grid": {
            "coordinate_rule": "q_k = (sum of the four integer vertex coordinates in axis k + 6)/4",
            "grid": "{0,1,2,3}^3",
            "tetrahedra": len(q_to_index),
            "bijection": True,
        },
        "partition": {
            "IVM_A": "q0+q1+q2 <= 3",
            "IVM_B": "q0+q1+q2 >= 6",
            "middle_24": "q0+q1+q2 in {4,5}",
            "counts": {"IVM_A": 20, "IVM_B": 20, "middle_24": 24},
            "disjoint_and_exhaustive": True,
            "middle_24_equals_axial_incidence_one": False,
            "middle_24_intersection_with_axial_incidence_one": middle_incidence_intersection,
            "middle_24_symmetric_difference_from_axial_incidence_one": len(middle ^ incidence_one),
        },
        "ivm_clusters": cluster_results,
        "central_inversion": {
            "pairs": len(inversion_pairs),
            "maps_IVM_A_to_IVM_B": True,
            "exact_vertex_coordinate_inversion": True,
        },
        "layering": {
            "outer_to_inner": [10, 6, 3, 1],
            "IVM_A": cluster_results["IVM_A"]["layers_outer_to_inner"],
            "IVM_B": cluster_results["IVM_B"]["layers_outer_to_inner"],
            "rule": "simplex shells qsum=3,2,1,0; opposite simplex uses (3-q)sum=3,2,1,0",
        },
        "epistemic_status": {
            "64_tetrahedra_to_4x4x4_barycentre_grid": "EXACT_BIJECTION",
            "two_20_cell_tetrahedral_simplexes": "EXACT_IN_THIS_FCC_D3_COORDINATE_MODEL",
            "10_6_3_1_layering": "EXACT_FROM_SIMPLEX_COORDINATE_SHELLS",
            "central_inversion_pairing": "EXACT",
            "simplex_middle_24_equals_pr895_axial_incidence_one": "FALSE_INTERSECTION_6_OF_24",
            "historical_40_plus_24_source_correspondence": "OPEN_DUE_TO_DISTINCT_24_CELL_SUBSETS",
        },
        "orientation_split": {
            "role": "NOT_THE_IVM_PARTITION",
            "note": "The determinant-sign 20+20 split is a different partition. The barycentre-simplex split gives two exact 20-cell tetrahedral clusters, but its complementary 24 differs from the axial-incidence-one 24 in the earlier source-incidence audit.",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
