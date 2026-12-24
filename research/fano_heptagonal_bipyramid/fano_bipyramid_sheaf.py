"""Exact finite audit: Fano plane, heptagonal bipyramid, and scalar sheaf.

This module deliberately separates Fano incidence from the bipyramid
triangulation.  It does not claim that Fano lines are bipyramid faces or
that it reproduces the curvature formula of Example 5.3.
"""
from __future__ import annotations

from collections import Counter
from itertools import combinations

Point = int  # integers 1..7 encode nonzero vectors in F_2^3
Vertex = str
Edge = frozenset[Vertex]
Face = frozenset[Vertex]


def xor_point(a: Point, b: Point) -> Point:
    if a not in range(1, 8) or b not in range(1, 8):
        raise ValueError("Fano points must be encoded by integers 1..7")
    return a ^ b


def singer_step(p: Point) -> Point:
    """T(a,b,c)=(c,a+c,b), with bit order (a,b,c)."""
    if p not in range(1, 8):
        raise ValueError("Fano points must be encoded by integers 1..7")
    a, b, c = (p >> 2) & 1, (p >> 1) & 1, p & 1
    return (c << 2) | ((a ^ c) << 1) | b


def singer_cycle() -> tuple[Point, ...]:
    cycle = [1]
    while True:
        nxt = singer_step(cycle[-1])
        if nxt == cycle[0]:
            break
        if nxt in cycle:
            raise AssertionError("Singer orbit closed prematurely")
        cycle.append(nxt)
    return tuple(cycle)


def fano_lines() -> frozenset[frozenset[Point]]:
    """The seven lines {a,b,a+b}, each represented once."""
    lines = set()
    for a, b in combinations(range(1, 8), 2):
        lines.add(frozenset((a, b, xor_point(a, b))))
    return frozenset(lines)


def bipyramid() -> tuple[frozenset[Vertex], frozenset[Edge], frozenset[Face]]:
    """Return vertices, edges, faces for the combinatorial 7-bipyramid."""
    cycle = singer_cycle()
    ring = tuple(f"p{p}" for p in cycle)
    north, south = "N", "S"
    vertices = frozenset((north, south, *ring))
    edges: set[Edge] = set()
    faces: set[Face] = set()
    for i in range(7):
        u, v = ring[i], ring[(i + 1) % 7]
        edges.add(frozenset((u, v)))
        edges.add(frozenset((north, u)))
        edges.add(frozenset((south, u)))
        faces.add(frozenset((north, u, v)))
        faces.add(frozenset((south, u, v)))
    return vertices, frozenset(edges), frozenset(faces)


RING_WEIGHTS = (1, 6, 11, 8, 11, 6, 1)


def sheaf_weights() -> dict[Vertex, int]:
    cycle = singer_cycle()
    weights = {"N": 3, "S": 3}
    weights.update({f"p{p}": RING_WEIGHTS[i] for i, p in enumerate(cycle)})
    return weights


def restriction_vertex_edge(vertex: Vertex, edge: Edge,
                            weights: dict[Vertex, int]) -> int:
    if vertex not in edge or len(edge) != 2:
        raise ValueError("vertex must belong to a bipyramid edge")
    other = next(iter(edge - {vertex}))
    return weights[other]


def restriction_edge_face(edge: Edge, face: Face,
                          weights: dict[Vertex, int]) -> int:
    if not edge < face or len(edge) != 2 or len(face) != 3:
        raise ValueError("edge must be a codimension-one face of triangle")
    opposite = next(iter(face - edge))
    return weights[opposite]


def restriction_vertex_face(vertex: Vertex, face: Face,
                            weights: dict[Vertex, int]) -> int:
    if vertex not in face or len(face) != 3:
        raise ValueError("vertex must belong to a triangular face")
    return weights[next(iter(face - {vertex}))] * weights[
        next(iter(face - {vertex} - {next(iter(face - {vertex}))}))
    ]


def audit() -> dict[str, int | bool]:
    cycle = singer_cycle()
    lines = fano_lines()
    vertices, edges, faces = bipyramid()
    weights = sheaf_weights()

    # Each pair of distinct Fano points lies on exactly one line.
    pair_line_counts = Counter(
        frozenset(pair)
        for line in lines
        for pair in combinations(sorted(line), 2)
    )

    # Every bipyramid edge belongs to exactly two triangular faces.
    edge_face_counts = Counter(
        edge
        for face in faces
        for edge in combinations(sorted(face), 2)
    )
    edge_face_counts = Counter({frozenset(e): n for e, n in edge_face_counts.items()})

    # Verify the sheaf composition along both edge paths in each triangle.
    compositions_ok = True
    for face in faces:
        for vertex in face:
            other = sorted(face - {vertex})
            e1 = frozenset((vertex, other[0]))
            e2 = frozenset((vertex, other[1]))
            via_e1 = restriction_vertex_edge(vertex, e1, weights) * restriction_edge_face(e1, face, weights)
            via_e2 = restriction_vertex_edge(vertex, e2, weights) * restriction_edge_face(e2, face, weights)
            direct = restriction_vertex_face(vertex, face, weights)
            compositions_ok &= (via_e1 == via_e2 == direct)

    return {
        "fano_points": 7,
        "fano_lines": len(lines),
        "fano_each_pair_on_unique_line": len(pair_line_counts) == 21 and all(
            n == 1 for n in pair_line_counts.values()
        ),
        "singer_cycle_length": len(cycle),
        "singer_cycle_visits_all_nonzero_points": set(cycle) == set(range(1, 8)),
        "bipyramid_vertices": len(vertices),
        "bipyramid_edges": len(edges),
        "bipyramid_triangular_faces": len(faces),
        "euler_characteristic": len(vertices) - len(edges) + len(faces),
        "each_edge_in_two_faces": len(edge_face_counts) == 21 and all(
            n == 2 for n in edge_face_counts.values()
        ),
        "sheaf_all_restrictions_positive": all(w > 0 for w in weights.values()),
        "sheaf_composition_compatible": compositions_ok,
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")
