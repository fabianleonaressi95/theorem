#!/usr/bin/env python3
"""Extract RC -> snub-cube incidence maps and audit their edge metrics.

This extends T156: it does not simulate a motion. It enumerates the
vertex bijections induced by incidence-graph isomorphisms for the two
alternating diagonal patterns, then compares the intrinsic edge-length
multisets of the fixed-vertex split and the unit-edge snub cube.
"""
from collections import Counter
from itertools import combinations
from math import sqrt

import networkx as nx

try:
    from scripts.audit_t154_in2infinity_geometry import (
        vertices_rhombic_cuboctahedron,
        vertices_snub_cube,
        hull_faces,
        norm,
        sub,
    )
    from scripts.audit_t156_jitterbug_incidence import (
        incidence_graph,
        cyclic_square,
        split_faces,
    )
except ModuleNotFoundError:
    from audit_t154_in2infinity_geometry import (
        vertices_rhombic_cuboctahedron,
        vertices_snub_cube,
        hull_faces,
        norm,
        sub,
    )
    from audit_t156_jitterbug_incidence import (
        incidence_graph,
        cyclic_square,
        split_faces,
    )


PATTERNS = ("010101010101", "101010101010")


def unit_edge_coordinates(vertices):
    """Normalize a coordinate model by its shortest pair distance."""
    edge = min(norm(sub(a, b)) for a, b in combinations(vertices, 2))
    return [tuple(x / edge for x in point) for point in vertices]


def edges_from_face_incidence(faces):
    """Recover surface edges as vertex pairs belonging to two faces.

    For a convex polyhedral surface, two distinct faces meet in an edge
    exactly when their vertex sets share the two endpoints. Opposite
    vertices of a quadrilateral belong to only one common face.
    """
    shared = Counter(
        tuple(sorted(pair))
        for face in faces
        for pair in combinations(face, 2)
    )
    return {pair for pair, count in shared.items() if count == 2}


def length_histogram(vertices, edges, digits=9):
    return dict(sorted(Counter(
        round(norm(sub(vertices[i], vertices[j])), digits)
        for i, j in edges
    ).items()))


def build_models():
    rc = unit_edge_coordinates(vertices_rhombic_cuboctahedron())
    snub = unit_edge_coordinates(vertices_snub_cube())
    rc_faces = list(hull_faces(rc).keys())
    snub_faces = list(hull_faces(snub).keys())
    return rc, rc_faces, snub, snub_faces


def enumerate_maps_for_pattern(rc, rc_faces, snub, snub_faces, pattern):
    bits = tuple(int(bit) for bit in pattern)
    split = split_faces(rc, rc_faces, bits)
    source_graph = incidence_graph(len(rc), split)
    target_graph = incidence_graph(len(snub), snub_faces)
    node_match = nx.algorithms.isomorphism.categorical_node_match(
        ("kind", "size"), (None, None)
    )
    matcher = nx.algorithms.isomorphism.GraphMatcher(
        source_graph, target_graph, node_match=node_match
    )

    maps = []
    for graph_map in matcher.isomorphisms_iter():
        vertex_map = tuple(
            graph_map[("v", i)][1] for i in range(len(rc))
        )
        if len(set(vertex_map)) != len(snub):
            raise AssertionError("incidence isomorphism did not induce a vertex bijection")
        maps.append(vertex_map)

    return split, maps


def run_audit():
    rc, rc_faces, snub, snub_faces = build_models()
    rc_edges = edges_from_face_incidence(rc_faces)
    snub_edges = edges_from_face_incidence(snub_faces)
    if len(rc) != 24 or len(snub) != 24:
        raise AssertionError("both endpoint models must have 24 vertices")
    if len(rc_edges) != 48 or len(snub_edges) != 60:
        raise AssertionError("unexpected endpoint edge counts")

    target_histogram = length_histogram(snub, snub_edges)
    if target_histogram != {1.0: 60}:
        raise AssertionError(f"snub-cube endpoint is not unit-edge: {target_histogram}")

    pattern_results = []
    for pattern in PATTERNS:
        split_faces_list, maps = enumerate_maps_for_pattern(
            rc, rc_faces, snub, snub_faces, pattern
        )
        split_edges = edges_from_face_incidence(split_faces_list)
        source_histogram = length_histogram(rc, split_edges)
        if len(split_faces_list) != 38 or len(split_edges) != 60:
            raise AssertionError("split surface does not have the expected (F,E)=(38,60)")
        if source_histogram != {1.0: 48, round(sqrt(2), 9): 12}:
            raise AssertionError(f"unexpected fixed-vertex edge spectrum: {source_histogram}")
        if not maps:
            raise AssertionError(f"no incidence isomorphism found for pattern {pattern}")

        pattern_results.append({
            "pattern": pattern,
            "incidence_isomorphisms": len(maps),
            "representative_rc_to_snub_vertex_map": list(maps[0]),
            "vertex_map_is_bijection": len(set(maps[0])) == 24,
            "split_edge_length_histogram": source_histogram,
            "snub_edge_length_histogram": target_histogram,
            "similarity_obstruction": True,
        })

    return {
        "status": "FINITE_INCIDENCE_ENUMERATION_PLUS_EXACT_CONDITIONAL_METRIC_OBSTRUCTION",
        "assignments_in_T156": 4096,
        "T156_matching_patterns": list(PATTERNS),
        "patterns_audited": pattern_results,
        "conclusion": (
            "Each alternating pattern admits incidence isomorphisms, but "
            "no induced vertex map can be a Euclidean similarity from the "
            "fixed-vertex split to the regular unit-edge snub cube: the "
            "source surface has 48 unit edges and 12 sqrt(2) edges, whereas "
            "the target has 60 unit edges."
        ),
        "metric_obstruction_basis": "EXACT_CONDITIONAL_ON_UNIT_EDGE_RCO_AND_REGULAR_UNIT_EDGE_SNUB_CUBE",
        "coordinate_histograms": "FLOATING_POINT_REGRESSION_CHECK",
        "continuous_kinematic_path": "OPEN_NOT_TESTED",
        "chirality_of_representative_maps": "OPEN_NOT_CLASSIFIED",
    }


if __name__ == "__main__":
    import json
    report = run_audit()
    print(json.dumps(report, indent=2, sort_keys=True))
    print("T161 RC-to-snub vertex-map/metric audit: PASS")
