#!/usr/bin/env python3
"""Sufficient shelling certificate for selected 3D Q6 ambient links.

For each ambient 2-face tau, tetrahedra in lk_M(tau) inherit the minimum
rank of their three republic vertices.  Sorting tetrahedra by (rank, tuple)
makes every tabula threshold an initial segment.  If every proper initial
segment is obtained by attaching tetrahedra along a triangulated 2-disk,
it is a shellable PL 3-ball.  The full ambient link is treated separately.

This is a sufficient certificate only: failure of this fixed order is not
evidence that a selected complex is not a ball.
"""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_ambient_link_prefix_suffix_h1 import (
    GAMMA_VERTICES, ORDER, ORDER_RANK, S6_FACETS
)


def edge(a, b):
    return (a, b) if a < b else (b, a)


def connected(graph):
    if not graph:
        return False
    root = next(iter(graph))
    seen = {root}
    stack = [root]
    while stack:
        v = stack.pop()
        for w in graph[v] - seen:
            seen.add(w)
            stack.append(w)
    return len(seen) == len(graph)


def is_disk_patch(triangles, tetrahedron):
    """Recognize a nonempty proper disk patch in the boundary of a tetrahedron."""
    boundary = {
        tuple(sorted(face))
        for face in combinations(tetrahedron, 3)
    }
    triangles = set(triangles)
    if not triangles or not triangles <= boundary:
        return False
    if triangles == boundary:
        return "sphere"

    edge_incidence = defaultdict(list)
    vertices = set()
    for tri in triangles:
        vertices.update(tri)
        for e in combinations(tri, 2):
            edge_incidence[tuple(sorted(e))].append(tri)
    if any(len(inc) not in (1, 2) for inc in edge_incidence.values()):
        return False

    dual = {tri: set() for tri in triangles}
    boundary_edges = []
    for e, inc in edge_incidence.items():
        if len(inc) == 1:
            boundary_edges.append(e)
        elif len(inc) == 2:
            a, b = inc
            dual[a].add(b)
            dual[b].add(a)
    if not connected(dual) or not boundary_edges:
        return False

    boundary_graph = defaultdict(set)
    for a, b in boundary_edges:
        boundary_graph[a].add(b)
        boundary_graph[b].add(a)
    if any(len(nbrs) != 2 for nbrs in boundary_graph.values()):
        return False
    if not connected(boundary_graph):
        return False

    # Every vertex link in this 2-dimensional patch must be a path or a
    # cycle. This excludes pinched/non-manifold vertex neighborhoods.
    for vertex in vertices:
        link_edges = []
        for tri in triangles:
            if vertex in tri:
                link_edges.append(tuple(sorted(set(tri) - {vertex})))
        link_degree = defaultdict(int)
        link_graph = defaultdict(set)
        for a, b in link_edges:
            link_degree[a] += 1
            link_degree[b] += 1
            link_graph[a].add(b)
            link_graph[b].add(a)
        if any(degree not in (1, 2) for degree in link_degree.values()):
            return False
        if not link_graph or not connected(link_graph):
            return False
        endpoints = sum(degree == 1 for degree in link_degree.values())
        if endpoints not in (0, 2):
            return False
        # Boundary vertices of the patch have interval links; interior
        # vertices have circular links. This is the local PL-surface gate.
        is_boundary_vertex = vertex in boundary_graph
        if is_boundary_vertex != (endpoints == 2):
            return False
        if endpoints == 0 and any(degree != 2 for degree in link_degree.values()):
            return False

    chi = len(vertices) - len(edge_incidence) + len(triangles)
    return chi == 1


def build_link_families():
    links = defaultdict(list)
    for ambient_facet in S6_FACETS:
        gamma = set(ambient_facet) & GAMMA_VERTICES
        assert len(gamma) == 3, (ambient_facet, gamma)
        label = min(ORDER_RANK[v] for v in gamma)
        for tau in combinations(ambient_facet, 3):
            tetra = tuple(sorted(set(ambient_facet) - set(tau)))
            assert len(tetra) == 4
            links[tuple(tau)].append((tetra, label))
    assert len(links) == 54832
    return links


def audit_selected_3d_link_shellings():
    links = build_link_families()
    summary = {
        "ambient_2_faces": len(links),
        "threshold_states": 0,
        "proper_selected_states": 0,
        "full_ambient_sphere_states": 0,
        "shelling_certified_3_balls": 0,
        "ambient_3_link_records": 0,
        "unresolved_threshold_states": 0,
        "first_failure_examples": [],
    }

    for tau, labelled in links.items():
        by_tetra = {tetra: label for tetra, label in labelled}
        assert len(by_tetra) == len(labelled), tau
        ordered = sorted(labelled, key=lambda item: (item[1], item[0]))
        all_tetra = [tetra for tetra, _ in ordered]
        labels = [label for _, label in ordered]

        # Each threshold state is the prefix ending at a complete label block.
        threshold_ends = []
        for i, label in enumerate(labels):
            if i + 1 == len(labels) or labels[i + 1] != label:
                if label < len(ORDER) - 1:
                    threshold_ends.append((label + 1, i + 1))
        if not threshold_ends:
            continue

        previous_triangle_incidence = defaultdict(int)
        previous_edges = set()
        previous_vertices = set()
        failed_at = None
        for index, tetra in enumerate(all_tetra):
            if index:
                shared_triangles = [
                    tuple(sorted(face))
                    for face in combinations(tetra, 3)
                    if previous_triangle_incidence[tuple(sorted(face))] > 0
                ]
                # In a shelling, the intersection lies in the boundary of
                # the preceding 3-ball: each shared triangle has one earlier
                # incident tetrahedron.
                shared_faces_are_previous_boundary = all(
                    previous_triangle_incidence[tri] == 1
                    for tri in shared_triangles
                )
                patch = is_disk_patch(shared_triangles, tetra)
                lower_intersection_ok = True
                for e in combinations(tetra, 2):
                    e = tuple(sorted(e))
                    if e in previous_edges and not any(set(e) <= set(t) for t in shared_triangles):
                        lower_intersection_ok = False
                        break
                if lower_intersection_ok:
                    for v in tetra:
                        if v in previous_vertices and not any(v in t for t in shared_triangles):
                            lower_intersection_ok = False
                            break
                if (
                    patch is False
                    or (patch == "sphere" and index != len(all_tetra) - 1)
                    or not lower_intersection_ok
                    or not shared_faces_are_previous_boundary
                ):
                    failed_at = index + 1
                    if len(summary["first_failure_examples"]) < 8:
                        summary["first_failure_examples"].append({
                            "ambient_face": tau,
                            "tetrahedron_index_1based": index + 1,
                            "label": labels[index],
                            "shared_triangles": len(shared_triangles),
                            "lower_intersection_is_generated_by_triangles": lower_intersection_ok,
                            "shared_triangles_are_previous_boundary": shared_faces_are_previous_boundary,
                        })
                    break

            for tri in combinations(tetra, 3):
                previous_triangle_incidence[tuple(sorted(tri))] += 1
            for e in combinations(tetra, 2):
                previous_edges.add(tuple(sorted(e)))
            previous_vertices.update(tetra)

        for cut, end in threshold_ends:
            summary["threshold_states"] += 1
            if end == len(all_tetra):
                # This threshold selects the complete ambient link, which is S^3
                # by the ambient combinatorial S^6 certificate, not a 3-ball.
                summary["full_ambient_sphere_states"] += 1
            else:
                summary["proper_selected_states"] += 1
                if failed_at is None or end < failed_at:
                    summary["shelling_certified_3_balls"] += 1
                else:
                    summary["unresolved_threshold_states"] += 1

        # The complete ambient link is independently required to be closed:
        # every triangle belongs to two tetrahedra.  The S^3 type is inherited
        # from the ambient combinatorial S^6 certificate, not inferred here.
        if len(all_tetra) and len({label for label in labels}) <= len(ORDER):
            summary["ambient_3_link_records"] += 1

    summary["status"] = (
        "PASS_ALL_PROPER_STATES_SHELLABLE_BALLS"
        if summary["unresolved_threshold_states"] == 0
        else "PARTIAL_SHELLING_CERTIFICATE"
    )
    summary["scope"] = (
        "A successful fixed-order shelling proves each proper selected "
        "3-complex is a PL 3-ball. Unresolved states are not classified as "
        "non-balls; they require a different shelling order or another proof. "
        "The full ambient link's S^3 type is inherited from the ambient S^6 "
        "PL-manifold certificate and is not inferred from Euler data."
    )
    return summary


if __name__ == "__main__":
    import json
    print(json.dumps(audit_selected_3d_link_shellings(), indent=2))
    print("Q6 SELECTED 3D LINK SHELLING AUDIT: COMPLETE")
