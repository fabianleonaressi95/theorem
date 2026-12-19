#!/usr/bin/env python3
"""Global topology diagnostics for selected 3D ambient links in Q6.

For every ambient 2-face tau, construct the tetrahedra in lk_M(tau),
labelled by the least republic rank in the corresponding ambient 6-facet.
At every distinct prefix threshold, report:
* connected components of the selected tetrahedron dual graph;
* connected components of the selected boundary-triangle edge graph;
* the boundary f-vector and Euler characteristic.

These are global diagnostics for the selected 3-complexes. They are NOT
PL 3-ball/3-sphere recognition certificates: connectedness, boundary
Euler characteristic, and homology do not suffice for that conclusion.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_ambient_link_prefix_suffix_h1 import (
    GAMMA_VERTICES, ORDER_RANK, S6_FACETS,
)


def components(adjacency):
    unseen = set(adjacency)
    count = 0
    while unseen:
        count += 1
        root = unseen.pop()
        stack = [root]
        while stack:
            v = stack.pop()
            for w in adjacency[v] & unseen:
                unseen.remove(w)
                stack.append(w)
    return count


def build_selected_3links():
    links = defaultdict(list)
    for facet in S6_FACETS:
        gamma = set(facet) & GAMMA_VERTICES
        assert len(gamma) == 3, (facet, gamma)
        label = min(ORDER_RANK[v] for v in gamma)
        for tau in combinations(facet, 3):
            tetra = tuple(sorted(set(facet) - set(tau)))
            assert len(tetra) == 4
            links[tuple(tau)].append((tetra, label))
    # Every ambient 2-face of a closed combinatorial S6 occurs in its
    # expected number of incident facets; duplicates would invalidate links.
    assert links
    for tau, labelled in links.items():
        tetrahedra = [tetra for tetra, _ in labelled]
        assert len(tetrahedra) == len(set(tetrahedra)), tau
    return links


def boundary_data(selected):
    triangle_incidence = defaultdict(list)
    vertices = set()
    edges = set()
    for tetra in selected:
        vertices.update(tetra)
        for tri in combinations(tetra, 3):
            triangle_incidence[tuple(sorted(tri))].append(tetra)
        for edge in combinations(tetra, 2):
            edges.add(tuple(sorted(edge)))

    assert all(len(incident) in (1, 2) for incident in triangle_incidence.values())
    boundary = [tri for tri, incident in triangle_incidence.items()
                if len(incident) == 1]
    boundary_vertices = {v for tri in boundary for v in tri}
    boundary_edges = {e for tri in boundary for e in combinations(tri, 2)}

    edge_to_triangles = defaultdict(list)
    for tri in boundary:
        for edge in combinations(tri, 2):
            edge_to_triangles[tuple(sorted(edge))].append(tri)
    adjacency = {tri: set() for tri in boundary}
    for incident in edge_to_triangles.values():
        for a, b in combinations(incident, 2):
            adjacency[a].add(b)
            adjacency[b].add(a)

    return {
        "boundary_triangles": len(boundary),
        "boundary_f_vector": [
            len(boundary_vertices), len(boundary_edges), len(boundary)
        ],
        "boundary_euler_characteristic": (
            len(boundary_vertices) - len(boundary_edges) + len(boundary)
        ),
        "boundary_triangle_components": components(adjacency) if adjacency else 0,
    }


def audit_selected_3link_global_diagnostics():
    links = build_selected_3links()
    state_count = 0
    nonempty_states = 0
    dual_component_histogram = Counter()
    boundary_component_histogram = Counter()
    boundary_chi_histogram = Counter()
    per_link_state_histogram = Counter()
    maximum_selected_tetrahedra = 0

    for tau, labelled_tetrahedra in links.items():
        labels = sorted({label for _, label in labelled_tetrahedra})
        cuts = [label + 1 for label in labels if label < 303]
        for cut in cuts:
            state_count += 1
            selected = {
                tetra for tetra, label in labelled_tetrahedra if label < cut
            }
            if not selected:
                continue
            nonempty_states += 1
            maximum_selected_tetrahedra = max(
                maximum_selected_tetrahedra, len(selected)
            )
            face_to_tetrahedra = defaultdict(list)
            for tetra in selected:
                for tri in combinations(tetra, 3):
                    face_to_tetrahedra[tuple(sorted(tri))].append(tetra)
            assert all(len(incident) in (1, 2)
                       for incident in face_to_tetrahedra.values()), tau
            dual = {tetra: set() for tetra in selected}
            for incident in face_to_tetrahedra.values():
                if len(incident) == 2:
                    a, b = incident
                    dual[a].add(b)
                    dual[b].add(a)
            dual_components = components(dual)
            bdry = boundary_data(selected)
            dual_component_histogram[dual_components] += 1
            boundary_component_histogram[
                bdry["boundary_triangle_components"]
            ] += 1
            boundary_chi_histogram[
                bdry["boundary_euler_characteristic"]
            ] += 1
            per_link_state_histogram[len(selected)] += 1

    assert len(links) > 0
    return {
        "status": "PASS_Q6_SELECTED_3D_LINK_GLOBAL_DIAGNOSTIC",
        "ambient_2_faces": len(links),
        "distinct_threshold_states": state_count,
        "nonempty_selected_states": nonempty_states,
        "dual_component_histogram": dict(sorted(dual_component_histogram.items())),
        "boundary_triangle_component_histogram": dict(
            sorted(boundary_component_histogram.items())
        ),
        "boundary_euler_characteristic_histogram": dict(
            sorted(boundary_chi_histogram.items())
        ),
        "selected_tetrahedra_count_histogram": dict(
            sorted(per_link_state_histogram.items())
        ),
        "maximum_selected_tetrahedra_in_one_state": maximum_selected_tetrahedra,
        "all_selected_triangle_incidences_are_one_or_two": True,
        "scope": (
            "Reports global connectivity and boundary combinatorics of every "
            "nonempty selected 3D link state. It does not assert that a state "
            "is a 3-ball or 3-sphere, nor does it construct the codimension-zero "
            "metro or prove Theorem 9.2."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_selected_3link_global_diagnostics(), indent=2))
    print("Q6 SELECTED 3D LINK GLOBAL DIAGNOSTIC: PASS")
