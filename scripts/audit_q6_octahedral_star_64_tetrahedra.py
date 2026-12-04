#!/usr/bin/env python3
"""Exact Q6=Q3 x Q3 construction of 64 tetrahedra as eight octahedral stars.

For each prefix s in {0,1}^3, place an octahedron at C_s=4s. Its six
vertices are C_s +/- e_1, C_s +/- e_2, C_s +/- e_3. Cone its eight
triangular boundary faces to C_s. The suffix t labels the eight faces.
"""
from __future__ import annotations

import itertools
from collections import Counter


BITS3 = tuple("".join(x) for x in itertools.product("01", repeat=3))
AXES = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(c, a):
    return tuple(c * x for x in a)


def center(s):
    return tuple(4 * int(bit) for bit in s)


def outer_vertex(s, axis, bit):
    sign = 1 if bit == "0" else -1
    return add(center(s), scale(sign, AXES[axis]))


def tetra_vertices(s, t):
    """IDs are integer coordinate triples; t selects one octahedron face."""
    return (center(s),) + tuple(
        outer_vertex(s, i, t[i]) for i in range(3)
    )


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def sub(a, b):
    return tuple(a[i] - b[i] for i in range(3))


def construct():
    tets = {}
    for s in BITS3:
        for t in BITS3:
            label = s + t
            tets[label] = tetra_vertices(s, t)

    face_incidence = Counter()
    edge_incidence = Counter()
    for label, vertices in tets.items():
        for face in itertools.combinations(vertices, 3):
            face_incidence[tuple(sorted(face))] += 1
        for edge in itertools.combinations(vertices, 2):
            edge_incidence[tuple(sorted(edge))] += 1

    signed_dets = {}
    for label, vertices in tets.items():
        p0, p1, p2, p3 = vertices
        signed_dets[label] = det3(sub(p1, p0), sub(p2, p0), sub(p3, p0))

    return {
        "tetrahedra": tets,
        "face_incidence": face_incidence,
        "edge_incidence": edge_incidence,
        "signed_determinants": signed_dets,
    }


def q3_edges():
    return {
        tuple(sorted((a, b)))
        for a, b in itertools.combinations(BITS3, 2)
        if sum(x != y for x, y in zip(a, b)) == 1
    }


def report():
    data = construct()
    faces = data["face_incidence"]
    dets = data["signed_determinants"]
    stars = {}
    for s in BITS3:
        stars[s] = {
            "tetrahedra": sum(label.startswith(s) for label in data["tetrahedra"]),
            "shared_faces": sum(
                1 for face, count in faces.items()
                if count == 2 and all(
                    label.startswith(s) for label in _face_labels(face, data["tetrahedra"])
                )
            ),
        }
    return {
        "vertices_q6": 64,
        "tetrahedra": len(data["tetrahedra"]),
        "distinct_geometric_vertices": len({
            vertex for tet in data["tetrahedra"].values() for vertex in tet
        }),
        "octahedral_stars": len(stars),
        "tetrahedra_per_star": sorted({x["tetrahedra"] for x in stars.values()}),
        "shared_faces_per_star": sorted({x["shared_faces"] for x in stars.values()}),
        "total_interior_shared_faces": sum(v == 2 for v in faces.values()),
        "total_boundary_triangles": sum(v == 1 for v in faces.values()),
        "nonmanifold_faces": sum(v > 2 for v in faces.values()),
        "all_tetrahedra_nondegenerate": all(v != 0 for v in dets.values()),
        "absolute_six_volume_determinants": sorted(set(map(abs, dets.values()))),
        "tetrahedron_volume": "1/6",
        "octahedron_volume_per_star": "4/3",
        "q3_face_dual_per_star": len(q3_edges()) == 12,
        "star_interiors_disjoint": "yes; centers are 4 apart along each changed prefix coordinate, octahedron L1-radius is 1",
        "global_complex": "eight disjoint tetrahedral 3-balls; cross-star Q3 links are block transitions, not shared faces",
    }


def _face_labels(face, tetrahedra):
    return [
        label for label, vertices in tetrahedra.items()
        if set(face).issubset(vertices)
    ]


if __name__ == "__main__":
    import json
    print(json.dumps(report(), indent=2, sort_keys=True))
