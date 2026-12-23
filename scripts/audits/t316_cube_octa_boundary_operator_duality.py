#!/usr/bin/env python3
"""Exact incidence duality between the boundary of a cube and its dual octahedron.

This certifies unsigned incidence matrices (not an oriented chain isomorphism).
Only Python's standard library is used.
"""
from itertools import combinations, product
import json


def run_audit():
    vertices = sorted(product((-1,  1), repeat=3))
    edges = sorted(tuple(sorted((u, v))) for u, v in combinations(vertices, 2)
                   if sum(a != b for a, b in zip(u, v)) == 1)
    faces = [(axis, sign) for axis in range(3) for sign in (-1, 1)]

    def edge_in_face(edge, face):
        axis, sign = face
        return all(v[axis] == sign for v in edge)

    v_edge = [[int(v in e) for e in edges] for v in vertices]
    e_face = [[int(edge_in_face(e, f)) for f in faces] for e in edges]

    # The octahedron's six vertices are the six cube faces.
    oct_vertices = faces
    oct_edges = sorted(tuple(sorted((f, g))) for f, g in combinations(oct_vertices, 2)
                       if f[0] != g[0])
    # Its eight triangular faces are indexed by cube vertices.
    oct_faces = {
        v: tuple((axis, v[axis]) for axis in range(3)) for v in vertices
    }
    face_edge = [[int(e[0] in oct_faces[v] and e[1] in oct_faces[v])
                  for e in oct_edges] for v in vertices]
    edge_vertex = [[int(f in e) for f in oct_edges] for f in oct_vertices]

    # Reindexing by the natural labels gives the two dual incidence identities.
    cube_edge_index = {e: i for i, e in enumerate(edges)}
    oct_edge_index = {e: i for i, e in enumerate(oct_edges)}
    assert len(vertices) == 8 and len(edges) == 12 and len(faces) == 6
    assert len(oct_vertices) == 6 and len(oct_edges) == 12 and len(oct_faces) == 8

    # Face of octahedron (cube vertex) -- edge of octahedron (cube edge).
    for vi, v in enumerate(vertices):
        for oe_i, oe in enumerate(oct_edges):
            ce = tuple(sorted((tuple(1 if k == oe[0][0] else oe[0][1] for k in range(3)),
                               tuple(1 if k == oe[1][0] else oe[1][1] for k in range(3))))
            # Each octahedral edge joins two signed coordinate directions;
            # its dual cube edge is the intersection of the corresponding faces.
            fixed = {oe[0][0]: oe[0][1], oe[1][0]: oe[1][1]}
            endpoints = [w for w in vertices if all(w[a] == s for a, s in fixed.items())]
            dual_cube_edge = tuple(sorted(endpoints))
            assert face_edge[vi][oe_i] == v_edge[vi][cube_edge_index[dual_cube_edge]]

    # Edge of octahedron -- vertex of octahedron incidence is dual to
    # cube edge -- face incidence, with edge/face labels reversed.
    for oe_i, oe in enumerate(oct_edges):
        fixed = {oe[0][0]: oe[0][1], oe[1][0]: oe[1][1]}
        endpoints = [w for w in vertices if all(w[a] == s for a, s in fixed.items())]
        dual_cube_edge = tuple(sorted(endpoints))
        cei = cube_edge_index[dual_cube_edge]
        for ov_i, ov in enumerate(oct_vertices):
            assert edge_vertex[oe_i][ov_i] == e_face[cei][faces.index(ov)]

    # Degree sequences and incidence totals are invariant under duality.
    cube_vertex_degrees = [sum(row) for row in v_edge]
    cube_face_edge_degrees = [sum(row) for row in e_face]
    oct_face_edge_degrees = [sum(row) for row in face_edge]
    oct_edge_vertex_degrees = [sum(row) for row in edge_vertex]
    assert set(cube_vertex_degrees) == {3}
    assert set(cube_face_edge_degrees) == {2}
    assert set(oct_face_edge_degrees) == {3}
    assert set(oct_edge_vertex_degrees) == {2}
    assert sum(map(sum, v_edge)) == 24
    assert sum(map(sum, e_face)) == 24
    assert sum(map(sum, face_edge)) == 24
    assert sum(map(sum, edge_vertex)) == 24

    return {
        "status": "EXACT_CERTIFICATE",
        "cube_f_vector_boundary": [8, 12, 6],
        "octahedron_f_vector_boundary": [6, 12, 8],
        "incidence_totals": {"cube_vertex_edge": 24, "cube_edge_face": 24,
                             "octa_face_edge": 24, "octa_edge_vertex": 24},
        "dual_incidence_identities": 2,
        "signed_orientation_claim": False,
        "q6_scope": "local 3-cube factor only; no global Q6 chain equivalence asserted",
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), sort_keys=True, indent=2))
