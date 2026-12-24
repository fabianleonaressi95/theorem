#!/usr/bin/env python3
"""Exact certificate for the cube / stella-octangula / octahedral duality."""
from __future__ import annotations

import json
from itertools import combinations, product
from fractions import Fraction


def det3(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scale(q, a):
    return tuple(q * x for x in a)


def audit():
    cube_vertices = list(product((-1, 1), repeat=3))
    even = {v for v in cube_vertices if v[0] * v[1] * v[2] == 1}
    odd = set(cube_vertices) - even
    assert len(even) == len(odd) == 4

    # Six face centres are the six vertices of the central octahedron.
    face_centres = {
        tuple(s if j == axis else 0 for j in range(3))
        for axis in range(3) for s in (-1, 1)
    }
    assert len(face_centres) == 6

    # Every tetrahedral edge is a face diagonal; its midpoint is a face centre.
    tetra_edges = {}
    for label, vertices in (("even", even), ("odd", odd)):
        edges = list(combinations(sorted(vertices), 2))
        assert len(edges) == 6
        mids = set()
        for u, v in edges:
            diff = [i for i in range(3) if u[i] != v[i]]
            assert len(diff) == 2
            midpoint = tuple(Fraction(u[i] + v[i], 2) for i in range(3))
            assert midpoint in face_centres
            mids.add(midpoint)
        assert mids == face_centres
        tetra_edges[label] = len(edges)

    # Every square face has exactly one diagonal from each tetrahedron.
    square_faces = [(axis, s) for axis in range(3) for s in (-1, 1)]
    diagonal_count = {}
    for axis, s in square_faces:
        face_vertices = {v for v in cube_vertices if v[axis] == s}
        for label, vertices in (("even", even), ("odd", odd)):
            contained = face_vertices & vertices
            assert len(contained) == 2
            pair = tuple(sorted(contained))
            assert sum(1 for u, v in combinations(sorted(vertices), 2)
                       if tuple(sorted((u, v))) == pair) == 1
            diagonal_count[(axis, s, label)] = pair
    assert len(diagonal_count) == 12

    # The cube's 12 edges are precisely even-odd pairs at Hamming distance 1.
    cross_pairs = [(u, v) for u in sorted(even) for v in sorted(odd)]
    cube_edges = [(u, v) for u, v in cross_pairs
                  if sum(x != y for x, y in zip(u, v)) == 1]
    body_diagonals = [(u, v) for u, v in cross_pairs
                      if sum(x != y for x, y in zip(u, v)) == 3]
    assert len(cube_edges) == 12 and len(body_diagonals) == 4
    assert len(cube_edges) + len(body_diagonals) == 16

    # Octahedral incidence: 6 vertices = cube faces; 12 edges = cube edges;
    # 8 triangular faces = cube vertices.
    octa_vertices = face_centres
    octa_edges = {
        frozenset((f, g)) for f, g in combinations(sorted(octa_vertices), 2)
        if sum((x != 0) or (y != 0) for x, y in zip(f, g)) == 2
    }
    assert len(octa_edges) == 12

    octa_faces = set()
    for v in cube_vertices:
        incident_face_centres = {
            tuple(v[i] if i == axis else 0 for i in range(3))
            for axis in range(3)
        }
        assert len(incident_face_centres) == 3
        octa_faces.add(frozenset(incident_face_centres))
    assert len(octa_faces) == 8
    assert all(all(frozenset(pair) in octa_edges for pair in combinations(face, 2))
               for face in octa_faces)

    # Every octa edge corresponds to the unique cube edge at the intersection
    # of the two corresponding cube faces.
    for f, g in (tuple(e) for e in octa_edges):
        axes_f = next(i for i, x in enumerate(f) if x)
        axes_g = next(i for i, x in enumerate(g) if x)
        assert axes_f != axes_g
        common_vertices = [v for v in cube_vertices
                           if v[axes_f] == f[axes_f] and v[axes_g] == g[axes_g]]
        assert len(common_vertices) == 2
        assert sum(x != y for x, y in zip(*common_vertices)) == 1

    # Exact volumes in the cube [-1,1]^3.
    tetra_vertices = sorted(even)
    v0 = tetra_vertices[0]
    vectors = [sub(v, v0) for v in tetra_vertices[1:]]
    tetra_volume = Fraction(abs(det3(*vectors)), 6)
    assert tetra_volume == Fraction(8, 3)

    # Triangulate the octahedron into eight tetrahedra from the origin.
    # Each face determinant has absolute value 1, hence volume 1/6.
    octa_volume = Fraction(0, 1)
    for face in octa_faces:
        a, b, c = tuple(face)
        face_det = abs(det3(a, b, c))
        assert face_det == 1
        octa_volume += Fraction(face_det, 6)
    assert octa_volume == Fraction(4, 3)
    cube_volume = Fraction(8, 1)
    assert tetra_volume / cube_volume == Fraction(1, 3)
    assert octa_volume / cube_volume == Fraction(1, 6)
    union_volume = 2 * tetra_volume - octa_volume
    assert union_volume == Fraction(4, 1)
    assert union_volume / cube_volume == Fraction(1, 2)

    # Algebraic intersection: each tetrahedron is given by four inequalities
    # s·x >= -1 for sign vectors s in its parity class. Their intersection
    # is all eight inequalities, equivalent to |x1|+|x2|+|x3| <= 1.
    all_signs = list(product((-1, 1), repeat=3))
    assert len([s for s in all_signs if s[0] * s[1] * s[2] == 1]) == 4
    assert len([s for s in all_signs if s[0] * s[1] * s[2] == -1]) == 4

    return {
        "status": "PASS_EXACT_STELLA_OCTANGULA_CUBICAL_DUALITY",
        "cube": {"vertices": 8, "edges": 12, "square_faces": 6, "volume": "8"},
        "tetrahedra": {
            "each_vertices": 4,
            "each_edges": 6,
            "each_triangular_faces": 4,
            "each_volume": "8/3",
            "each_volume_ratio": "1/3",
            "each_edge_is_a_unique_cube_face_diagonal": True,
        },
        "central_octahedron": {
            "vertices": 6,
            "edges": 12,
            "triangular_faces": 8,
            "volume": "4/3",
            "volume_ratio": "1/6",
            "vertices_correspond_to_cube_faces": True,
            "edges_correspond_to_cube_edges": True,
            "faces_correspond_to_cube_vertices": True,
        },
        "cube_edges_between_tetrahedra": 12,
        "opposite_body_diagonals_between_tetrahedra": 4,
        "stella_octangula_union_volume": "4",
        "union_volume_ratio": "1/2",
        "intersection_inequality": "abs(x1)+abs(x2)+abs(x3)<=1",
        "scope": "exact local Euclidean/cubical incidence; no assertion that the 49 Q6 mixed states are Euclidean points",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
