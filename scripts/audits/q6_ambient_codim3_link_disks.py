#!/usr/bin/env python3
"""Codimension-three link disk/sphere audit for Q6 prefix star unions.

For each ambient 3-simplex rho in the explicit combinatorial S^6, its
link is a triangulated S^2. An ambient 6-simplex is selected at prefix cut r
iff the minimum tabula rank among its three republic vertices is < r.
The audit checks every distinct threshold state in every such link:
selected triangles must be either the whole S^2 or a single triangulated
PL disk. Codimension-two interval checks supply the local vertex-link gate.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from scripts.audits.q6_ambient_link_prefix_suffix_h1 import (
    GAMMA_VERTICES,
    ORDER_RANK,
    S6_FACETS,
)


def edge(a, b):
    return (a, b) if a < b else (b, a)


def build_codim3_links():
    """Map each ambient 3-face to its link triangles and facet labels."""
    links = defaultdict(list)
    for facet in S6_FACETS:
        gamma = set(facet) & GAMMA_VERTICES
        assert len(gamma) == 3, (facet, gamma)
        label = min(ORDER_RANK[v] for v in gamma)
        for rho in combinations(facet, 4):
            triangle = tuple(sorted(set(facet) - set(rho)))
            assert len(triangle) == 3
            links[tuple(rho)].append((triangle, label))
    assert len(links) == 153600
    return links


def is_connected(adjacency):
    if not adjacency:
        return False
    start = next(iter(adjacency))
    seen = {start}
    stack = [start]
    while stack:
        v = stack.pop()
        for w in adjacency[v] - seen:
            seen.add(w)
            stack.append(w)
    return len(seen) == len(adjacency)


def classify_selected_triangles(all_triangles, selected):
    """Return 'empty', 'sphere', or 'disk'; raise on any other topology."""
    if not selected:
        return "empty"
    if len(selected) == len(all_triangles):
        assert selected == all_triangles
        return "sphere"

    edge_incidence = defaultdict(list)
    vertices = set()
    for tri in selected:
        a, b, c = tri
        vertices.update(tri)
        for e in (edge(a, b), edge(a, c), edge(b, c)):
            edge_incidence[e].append(tri)
    assert all(len(incident) in (1, 2) for incident in edge_incidence.values())

    # The dual graph of selected triangles must be connected.
    dual = {tri: set() for tri in selected}
    boundary_edges = []
    for e, incident in edge_incidence.items():
        if len(incident) == 1:
            boundary_edges.append(e)
        else:
            a, b = incident
            dual[a].add(b)
            dual[b].add(a)
    assert is_connected(dual)

    # A proper disk has one connected boundary circle.
    assert boundary_edges
    boundary_adjacency = defaultdict(set)
    for a, b in boundary_edges:
        boundary_adjacency[a].add(b)
        boundary_adjacency[b].add(a)
    assert all(len(nbrs) == 2 for nbrs in boundary_adjacency.values())
    assert is_connected(boundary_adjacency)

    # Euler characteristic of a disk is one.
    chi = len(vertices) - len(edge_incidence) + len(selected)
    assert chi == 1, (len(vertices), len(edge_incidence), len(selected), chi)
    return "disk"


def audit_codim3_link_thresholds():
    links = build_codim3_links()
    state_histogram = Counter()
    total_states = 0
    full_spheres = 0
    disks = 0

    for rho, labelled_triangles in links.items():
        all_triangles = {tri for tri, _ in labelled_triangles}
        assert len(all_triangles) == len(labelled_triangles), rho
        # The link is a triangulated 2-sphere: each edge belongs to two
        # triangles, and its triangle dual graph is connected.
        full_edge_incidence = defaultdict(int)
        full_dual = {tri: set() for tri in all_triangles}
        for tri in all_triangles:
            a, b, c = tri
            for e in (edge(a, b), edge(a, c), edge(b, c)):
                full_edge_incidence[e] += 1
        assert all(n == 2 for n in full_edge_incidence.values()), rho

        by_edge = defaultdict(list)
        for tri in all_triangles:
            a, b, c = tri
            for e in (edge(a, b), edge(a, c), edge(b, c)):
                by_edge[e].append(tri)
        for incident in by_edge.values():
            a, b = incident
            full_dual[a].add(b)
            full_dual[b].add(a)
        assert is_connected(full_dual), rho

        labels = sorted({label for _, label in labelled_triangles})
        # The selected set changes only at cut = label + 1.
        cuts = [label + 1 for label in labels if label < 303]
        for cut in cuts:
            selected = {
                tri for tri, label in labelled_triangles if label < cut
            }
            kind = classify_selected_triangles(all_triangles, selected)
            state_histogram[kind] += 1
            total_states += 1
            if kind == "sphere":
                full_spheres += 1
            elif kind == "disk":
                disks += 1

    assert total_states == 359656, total_states
    assert full_spheres == 153600, full_spheres
    assert disks == 206056, disks
    return {
        "status": "PASS_Q6_AMBIENT_CODIM3_LINK_DISK_SPHERE",
        "ambient_codim3_faces": len(links),
        "distinct_threshold_states": total_states,
        "state_histogram": dict(sorted(state_histogram.items())),
        "full_sphere_states": full_spheres,
        "proper_disk_states": disks,
        "all_full_links_are_triangulated_spheres": True,
        "all_proper_selected_sets_are_connected_disks": True,
        "scope": (
            "Selected portions of links of ambient 3-faces are disks or "
            "full 2-spheres at every distinct prefix threshold. Together "
            "with the codimension-two interval audit this advances the "
            "local PL checks, but does not recognize all higher-codimension "
            "links or construct the codimension-zero metro U."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_codim3_link_thresholds(), indent=2))
    print("Q6 AMBIENT CODIMENSION-THREE LINK AUDIT: PASS")
