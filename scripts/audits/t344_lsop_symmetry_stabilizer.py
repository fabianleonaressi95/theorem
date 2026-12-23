#!/usr/bin/env python3
"""T344: exact symmetry-stabilizer audit for the T341/T343 l.s.o.p. model.

The underlying 12-vertex torus triangulation has a finite simplicial
automorphism group.  The Artinian quotient used by T341, however, also
depends on the chosen ordered 3-dimensional linear system of parameters
(l.s.o.p.).  A simplicial automorphism descends to that quotient only if
it preserves the row space of the coefficient matrix.

This audit enumerates graph automorphisms, filters simplicial automorphisms,
and checks row-space preservation exactly over Q.  It also records the
stabilizer of the marked vertex v_2.  It does NOT claim that triviality of
the chosen l.s.o.p. stabilizer rules out every possible intrinsic
geometric construction; it shows that the current coordinate quotient
does not retain a nontrivial simplicial symmetry with which to define an
equivariant section.
"""
from __future__ import annotations

import networkx as nx
from sympy import Matrix

from adiprasito_torus_c4_degree3_pairing import COLUMNS, FACES, VERTICES


def coefficient_matrix() -> Matrix:
    return Matrix([[COLUMNS[i][r] for i in range(len(VERTICES))]
                   for r in range(3)])


def simplicial_automorphisms():
    graph = nx.Graph()
    graph.add_nodes_from(range(len(VERTICES)))
    for face in FACES:
        for i in range(len(face)):
            for j in range(i + 1, len(face)):
                graph.add_edge(face[i], face[j])

    face_set = {frozenset(face) for face in FACES}
    matcher = nx.algorithms.isomorphism.GraphMatcher(graph, graph)
    graph_autos = []
    simplicial_autos = []
    for mapping in matcher.isomorphisms_iter():
        permutation = tuple(mapping[i] for i in range(len(VERTICES)))
        graph_autos.append(permutation)
        image_faces = {
            frozenset(permutation[i] for i in face) for face in FACES
        }
        if image_faces == face_set:
            simplicial_autos.append(permutation)
    return graph_autos, simplicial_autos


def preserves_lsop(permutation, C: Matrix) -> bool:
    """Check C[:, permutation] = M*C for some M in GL(3,Q)."""
    Cp = Matrix.hstack(*(C[:, permutation[i]] for i in range(C.cols)))
    independent = next(
        (cols for cols in __import__("itertools").combinations(range(C.cols), 3)
         if C[:, cols].det() != 0),
        None,
    )
    if independent is None:
        raise AssertionError("l.s.o.p. coefficient matrix has rank below three")
    M = Cp[:, independent] * C[:, independent].inv()
    return M.det() != 0 and M * C == Cp


def audit():
    graph_autos, simplicial_autos = simplicial_automorphisms()
    C = coefficient_matrix()
    lsop_stabilizer = [
        p for p in simplicial_autos if preserves_lsop(p, C)
    ]
    marked = VERTICES.index((2, 0))
    marked_stabilizer = [p for p in simplicial_autos if p[marked] == marked]

    assert len(graph_autos) == 24
    assert len(simplicial_autos) == 24
    assert len(lsop_stabilizer) == 1
    assert lsop_stabilizer[0] == tuple(range(len(VERTICES)))
    assert len(marked_stabilizer) == 2

    return {
        "vertex_count": len(VERTICES),
        "face_count": len(FACES),
        "graph_automorphism_order": len(graph_autos),
        "simplicial_automorphism_order": len(simplicial_autos),
        "marked_vertex": "v2",
        "marked_vertex_stabilizer_order": len(marked_stabilizer),
        "lsop_rowspace_stabilizer_order": len(lsop_stabilizer),
        "lsop_stabilizer_is_trivial": True,
        "nontrivial_symmetry_descends_to_current_artinian_quotient": False,
        "equivariant_T343_section_from_current_symmetry_data": "NOT_APPLICABLE",
        "intrinsic_geometric_canonicity": "OPEN",
    }


def main():
    result = audit()
    print("T344 EXACT L.S.O.P. SYMMETRY-STABILIZER AUDIT")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
