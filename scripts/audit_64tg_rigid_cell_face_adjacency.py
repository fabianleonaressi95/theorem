#!/usr/bin/env python3
"""Exact face-adjacency and rigid-cell mobility audit for the 64-TG interior complex."""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from itertools import combinations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "64tg_fcc_coordinates.json"


def sqdist(a, b):
    return sum((a[i] - b[i]) ** 2 for i in range(3))


def face_key(vertices):
    return tuple(sorted(tuple(int(x) for x in v) for v in vertices))


def cross(u, v):
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def noncollinear_triangle(face):
    a, b, c = face
    ab = tuple(b[i] - a[i] for i in range(3))
    ac = tuple(c[i] - a[i] for i in range(3))
    n = cross(ab, ac)
    return any(n)


def build_cells(data):
    cells = []
    for i, tet in enumerate(data["inside_tetrahedra"]):
        faces = [face_key(f) for f in combinations(tet, 3)]
        cells.append({"id": f"T{i}", "kind": "tetrahedron", "faces": faces})

    for i, octa in enumerate(data["octahedra"]):
        c = octa["center_n"]
        faces = []
        for signs in product((-1, 1), repeat=3):
            tri = []
            for axis, sign in enumerate(signs):
                v = list(c)
                v[axis] += sign
                tri.append(tuple(v))
            faces.append(face_key(tri))
        cells.append({"id": f"O{i}", "kind": "octahedron", "faces": faces})

    for i, pyramid in enumerate(data["square_pyramids"]):
        base = pyramid["base_n"]
        apex = pyramid["apex_n"]
        faces = [face_key(base)]
        for u, v in combinations(base, 2):
            if sqdist(u, v) == 2:
                faces.append(face_key((u, v, apex)))
        if len(faces) != 5:
            raise ArithmeticError(f"square pyramid {i} has {len(faces)} faces, expected 5")
        cells.append({"id": f"P{i}", "kind": "square_pyramid", "faces": faces})
    return cells


def audit(data=None):
    if data is None:
        data = json.loads(DATA.read_text())
    cells = build_cells(data)
    if len(cells) != 94:
        raise ArithmeticError(f"expected 94 interior cells, got {len(cells)}")

    owners = defaultdict(list)
    for cell_index, cell in enumerate(cells):
        for face in cell["faces"]:
            owners[face].append(cell_index)

    adjacency = [set() for _ in cells]
    shared_triangles = 0
    boundary_triangles = 0
    boundary_squares = 0
    nonmanifold = []
    degenerate_shared = []
    for face, incident in owners.items():
        if len(face) == 3 and not noncollinear_triangle(face):
            degenerate_shared.append(face)
        if len(incident) == 2:
            if len(face) != 3:
                raise ArithmeticError("shared face is not triangular")
            shared_triangles += 1
            if not noncollinear_triangle(face):
                degenerate_shared.append(face)
            a, b = incident
            adjacency[a].add(b)
            adjacency[b].add(a)
        elif len(incident) == 1:
            if len(face) == 3:
                boundary_triangles += 1
            elif len(face) == 4:
                boundary_squares += 1
            else:
                raise ArithmeticError("unexpected boundary face arity")
        else:
            nonmanifold.append((face, incident))

    components = []
    remaining = set(range(len(cells)))
    while remaining:
        start = min(remaining)
        queue = deque([start])
        remaining.remove(start)
        component = []
        while queue:
            node = queue.popleft()
            component.append(node)
            for neighbour in adjacency[node]:
                if neighbour in remaining:
                    remaining.remove(neighbour)
                    queue.append(neighbour)
        components.append(component)

    kind_counts = dict(Counter(cell["kind"] for cell in cells))
    face_multiplicities = dict(sorted(Counter(len(v) for v in owners.values()).items()))
    checks = {
        "interior_cell_count_94": len(cells) == 94,
        "cell_types_56_14_24": kind_counts == {
            "tetrahedron": 56, "octahedron": 14, "square_pyramid": 24
        },
        "shared_triangular_faces_200": shared_triangles == 200,
        "boundary_triangles_32": boundary_triangles == 32,
        "boundary_squares_24": boundary_squares == 24,
        "no_nonmanifold_faces": not nonmanifold,
        "no_degenerate_shared_triangles": not degenerate_shared,
        "face_adjacency_connected": len(components) == 1 and len(components[0]) == 94,
        "face_multiplicities_1_or_2": all(k in (1, 2) for k in face_multiplicities),
    }
    return {
        "audit": "64TG_INTERIOR_RIGID_CELL_FACE_ADJACENCY",
        "cell_counts": kind_counts,
        "interior_cells": len(cells),
        "outside_tetrahedra_excluded": len(data["outside_tetrahedra"]),
        "unique_faces": len(owners),
        "shared_triangular_faces": shared_triangles,
        "boundary_triangles": boundary_triangles,
        "boundary_squares": boundary_squares,
        "nonmanifold_faces": len(nonmanifold),
        "degenerate_shared_triangles": len(degenerate_shared),
        "face_multiplicities": face_multiplicities,
        "face_adjacency_components": [len(c) for c in components],
        "cell_adjacency_degree_range": [
            min(map(len, adjacency)), max(map(len, adjacency))
        ],
        "checks": checks,
        "all_checks_passed": all(checks.values()),
        "rigidity_statement": (
            "If each of the 94 listed cells is treated as a rigid body and every "
            "shared triangular face is maintained pointwise, then each adjacent "
            "pair has the same proper Euclidean placement: a proper rigid motion "
            "fixing three non-collinear points is the identity. Since the face "
            "adjacency graph is connected, the entire interior assembly has only "
            "the six global SE(3) rigid-body modes and no internal flex."
        ),
        "scope": {
            "proved": [
                "exact face-incidence counts for the 94-cell interior complex",
                "connectedness of its cell adjacency graph",
                "conditional no-internal-flex theorem under rigid-cell and fixed-face assumptions",
            ],
            "not_claimed": [
                "rigidity if cell shapes are allowed to deform",
                "a hinge/point-joint mechanism obtained by changing the face constraints",
                "a dynamic map of all 63 FCC vertices into the 12 Jitterbug joints",
                "a full 64-TG to Jitterbug immersion",
            ],
        },
    }


def main():
    report = audit()
    print(json.dumps(report, indent=2, sort_keys=True))
    if not report["all_checks_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
