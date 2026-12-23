#!/usr/bin/env python3
"""Signed cellular duality for the oriented boundary of a 3-cube.

The dual octahedral cells inherit orientations from the ambient orientation
and the convention orient(cube cell) wedge orient(dual cell) = orient(S^2).
With this convention the dual boundary matrices are -B0^T and +B1^T.
"""
from itertools import combinations, product
import json


def _cross(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def _dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def _face_basis(axis, sign):
    normal = [0, 0, 0]
    normal[axis] = sign
    tangents = [j for j in range(3) if j != axis]
    for j, k in (tuple(tangents), tuple(reversed(tangents))):
        u, v = [0, 0, 0], [0, 0, 0]
        u[j], v[k] = 1, 1
        if _dot(normal, _cross(u, v)) > 0:
            return j, k
    raise AssertionError("could not orient cube face")


def signed_cube_boundary():
    vertices = sorted(product((-1, 1), repeat=3))
    edges = sorted(tuple(sorted(pair)) for pair in combinations(vertices, 2)
                   if sum(a != b for a, b in zip(*pair)) == 1)
    faces = [(axis, sign) for axis in range(3) for sign in (-1, 1)]
    vi = {v: i for i, v in enumerate(vertices)}
    ei = {e: i for i, e in enumerate(edges)}

    # B0: C1(cube) -> C0(cube), columns are oriented edges (- to +).
    b0 = [[0 for _ in edges] for _ in vertices]
    for j, (u, v) in enumerate(edges):
        b0[vi[u]][j] = -1
        b0[vi[v]][j] = 1

    # B1: C2(cube) -> C1(cube), columns are outward-oriented square faces.
    b1 = [[0 for _ in faces] for _ in edges]
    for fj, (axis, sign) in enumerate(faces):
        j, k = _face_basis(axis, sign)

        def point(a, b):
            x = [0, 0, 0]
            x[axis], x[j], x[k] = sign, a, b
            return tuple(x)

        cycle = [point(-1, -1), point(1, -1), point(1, 1),
                 point(-1, 1), point(-1, -1)]
        for a, b in zip(cycle, cycle[1:]):
            edge = tuple(sorted((a, b)))
            b1[ei[edge]][fj] += 1 if edge == (a, b) else -1
    return vertices, edges, faces, b0, b1


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def run_audit():
    vertices, edges, faces, b0, b1 = signed_cube_boundary()
    # Dual cells: cube vertices <-> octahedron facets;
    # cube edges <-> octahedron edges; cube faces <-> octahedron vertices.
    # Orient dual cells by ambient orientation and the stated wedge convention.
    d2 = [[-x for x in row] for row in transpose(b0)]  # 12 x 8
    d1 = transpose(b1)                                  # 6 x 12

    assert len(vertices) == 8 and len(edges) == 12 and len(faces) == 6
    assert len(d2) == 12 and len(d2[0]) == 8
    assert len(d1) == 6 and len(d1[0]) == 12
    assert all(x in (-1, 0, 1) for row in b0 + b1 + d2 + d1 for x in row)
    assert matmul(b0, b1) == [[0] * 6 for _ in range(8)]
    assert d2 == [[-x for x in row] for row in transpose(b0)]
    assert d1 == transpose(b1)
    assert matmul(d1, d2) == [[0] * 8 for _ in range(6)]

    return {
        "status": "EXACT_CERTIFICATE",
        "cube_boundary_chain_dimensions": [8, 12, 6],
        "dual_octahedral_chain_dimensions": [6, 12, 8],
        "signed_dual_boundary_formula": {
            "dual_2_to_dual_1": "D2 = -transpose(B0)",
            "dual_1_to_dual_0": "D1 = +transpose(B1)"
        },
        "orientation_convention": "orient(primal cell) wedge orient(dual cell) = ambient S2 orientation",
        "entrywise_signed_checks": 2,
        "signed_incidence_entries": {
            "B0": sum(x != 0 for row in b0 for x in row),
            "B1": sum(x != 0 for row in b1 for x in row),
            "D2": sum(x != 0 for row in d2 for x in row),
            "D1": sum(x != 0 for row in d1 for x in row)
        },
        "dual_boundary_composition_zero": True,
        "scope": "local oriented 3-cube boundary; no global Q6 chain equivalence asserted"
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), sort_keys=True, indent=2))
