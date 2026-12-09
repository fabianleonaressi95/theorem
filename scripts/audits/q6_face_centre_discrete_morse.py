#!/usr/bin/env python3
"""Exact discrete-Morse matching for the Q6 face-centre republic.

The 1-skeleton has a spanning tree with 303 edges. A deterministic greedy
acyclic matching pairs every remaining edge with a distinct incident triangle.
The resulting matching has one critical vertex, no critical edges, and 111
critical triangles. This is a combinatorial Morse certificate for Gamma
being homotopy equivalent to a wedge of 111 two-spheres.

This is an ingredient for, not a construction of, the codimension-zero
metro in Adiprasito's Theorem 9.2. It does not certify star-union PL
manifoldness or railway Conditions (1)-(3), (5')-(6').
"""
from collections import defaultdict
from itertools import combinations
import json


N = 6


def gray_order():
    return tuple(i ^ (i >> 1) for i in range(1 << N))


def square_faces():
    out = []
    for i, j in combinations(range(N), 2):
        other = [k for k in range(N) if k not in (i, j)]
        for bits in range(1 << len(other)):
            base = sum(((bits >> q) & 1) << k
                       for q, k in enumerate(other))
            out.append((
                base,
                base | (1 << i),
                base | (1 << i) | (1 << j),
                base | (1 << j),
            ))
    return tuple(out)


SQUARES = square_faces()


def build_republic():
    edges = set()
    triangles = set()
    for centre, square in enumerate(SQUARES, start=64):
        for a, b in zip(square, square[1:] + square[:1]):
            edges.add(tuple(sorted((a, b))))
            edges.add(tuple(sorted((centre, a))))
            triangles.add(tuple(sorted((centre, a, b))))
    assert len(edges) == 1152
    assert len(triangles) == 960
    return edges, triangles


def spanning_tree():
    gray = gray_order()
    tree = {
        tuple(sorted((a, b)))
        for a, b in zip(gray, gray[1:])
    }
    rank = {v: i for i, v in enumerate(gray)}
    for centre, square in enumerate(SQUARES, start=64):
        corner = min(square, key=rank.__getitem__)
        tree.add(tuple(sorted((centre, corner))))
    assert len(tree) == 303
    return tree


def greedy_acyclic_matching(edges, triangles, tree):
    edge_to_triangles = defaultdict(list)
    for triangle in triangles:
        for edge in combinations(triangle, 2):
            edge_to_triangles[tuple(sorted(edge))].append(triangle)

    processed_edges = set(tree)
    unused_triangles = set(triangles)
    matching = {}
    order = []

    while True:
        candidates = []
        for edge in sorted(edges - processed_edges):
            for triangle in edge_to_triangles[edge]:
                if triangle not in unused_triangles:
                    continue
                other_edges = tuple(
                    tuple(sorted(pair))
                    for pair in combinations(triangle, 2)
                    if tuple(sorted(pair)) != edge
                )
                if all(other in processed_edges for other in other_edges):
                    candidates.append((edge, triangle))
        if not candidates:
            break
        edge, triangle = min(candidates)
        matching[edge] = triangle
        processed_edges.add(edge)
        unused_triangles.remove(triangle)
        order.append((edge, triangle))

    return matching, tuple(order), processed_edges, unused_triangles


def verify():
    edges, triangles = build_republic()
    tree = spanning_tree()
    matching, order, processed, critical_triangles = (
        greedy_acyclic_matching(edges, triangles, tree)
    )

    assert len(tree) == 303
    assert len(matching) == 849
    assert len({t for t in matching.values()}) == 849
    assert len(critical_triangles) == 111
    assert processed == edges

    # Every matched edge is later than the other two edges of its matched
    # triangle. This gives a strict topological order, hence no closed
    # gradient path in dimension one.
    edge_rank = {edge: i for i, (edge, _) in enumerate(order)}
    for edge, triangle in matching.items():
        for other in combinations(triangle, 2):
            other = tuple(sorted(other))
            if other != edge and other not in tree:
                assert edge_rank[other] < edge_rank[edge]

    # The vertex-edge matching is the rooted Gray path plus one leaf edge
    # for each square-centre, hence is a forest with one root.
    return {
        "status": "PASS_Q6_FACE_CENTRE_DISCRETE_MORSE_MATCHING",
        "republic_f_vector": [304, 1152, 960],
        "spanning_tree_edges": len(tree),
        "matched_non_tree_edges": len(matching),
        "matched_triangles": len(set(matching.values())),
        "critical_vertices": 1,
        "critical_edges": 0,
        "critical_triangles": len(critical_triangles),
        "morse_vector": [1, 0, 111],
        "euler_characteristic": 304 - 1152 + 960,
        "homotopy_type": "wedge of 111 copies of S^2",
        "acyclicity_certificate": (
            "rooted spanning-tree matching in dimensions 0/1; strict "
            "edge-dependency order for all 849 edge/triangle pairs"
        ),
        "scope": (
            "This is a discrete-Morse certificate for Gamma. It does not "
            "construct the codimension-zero metro, prove star-union "
            "manifoldness, or certify Conditions (1)-(3), (5')-(6')."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
    print("Q6 FACE-CENTRE DISCRETE MORSE MATCHING: PASS")
