#!/usr/bin/env python3
"""T345: exact integral D12-equivariant l.s.o.p. for the 4x3 torus.

Constructs a rank-three integer coefficient matrix whose row space is
preserved by every simplicial automorphism of the triangulation.  Every
facet minor is exactly +/-2, so the Kind--Kleinschmidt criterion certifies
an l.s.o.p. over Q (indeed the coefficients are integral).

Requires sympy and networkx.
"""
from __future__ import annotations

from itertools import combinations
import networkx as nx
from sympy import Matrix

from adiprasito_torus_c4_degree3_pairing import FACES, VERTICES


A = Matrix([[0, -1], [1, -1]])       # A^3 = I
B = Matrix([[1, -1], [0, -1]])       # B^2 = I, BAB = A^{-1}


def simplicial_automorphisms():
    graph = nx.Graph()
    graph.add_nodes_from(range(len(VERTICES)))
    for face in FACES:
        for i, j in combinations(face, 2):
            graph.add_edge(i, j)
    face_set = {frozenset(face) for face in FACES}
    graph_autos = []
    simplicial_autos = []
    for mapping in nx.algorithms.isomorphism.GraphMatcher(graph, graph).isomorphisms_iter():
        p = tuple(mapping[i] for i in range(len(VERTICES)))
        graph_autos.append(p)
        if {frozenset(p[i] for i in face) for face in FACES} == face_set:
            simplicial_autos.append(p)
    return graph_autos, simplicial_autos


def orbit_and_matrix(rotation):
    orbit = []
    v = 0
    for _ in range(12):
        orbit.append(v)
        v = rotation[v]
    if len(set(orbit)) != 12 or v != 0:
        raise AssertionError("chosen order-12 automorphism is not a 12-cycle")
    C = Matrix.zeros(3, 12)
    for k, vertex in enumerate(orbit):
        w = A**k * Matrix([1, 0])
        C[:, vertex] = Matrix([w[0], w[1], (-1)**k])
    return orbit, C


def dihedral_parameters(p, orbit):
    index = {vertex: k for k, vertex in enumerate(orbit)}
    image = [index[p[vertex]] for vertex in orbit]
    for epsilon in (1, -1):
        for c in range(12):
            if all(image[k] == (epsilon*k + c) % 12 for k in range(12)):
                return epsilon, c
    return None


def action_matrix(epsilon, c):
    top = A**c if epsilon == 1 else A**c * B
    M = Matrix.zeros(3, 3)
    M[:2, :2] = top
    M[2, 2] = (-1)**c
    return M


def audit():
    graph_autos, autos = simplicial_automorphisms()
    order12 = [p for p in autos if len({p[i] for i in range(12)}) == 12
               and next((lambda cyc: cyc)(p), None) is not None]
    # A permutation is a 12-cycle iff its orbit from vertex 0 has length 12.
    order12 = []
    for p in autos:
        orbit_test = []
        v = 0
        for _ in range(12):
            orbit_test.append(v)
            v = p[v]
        if len(set(orbit_test)) == 12 and v == 0:
            order12.append(p)
    if not order12:
        raise AssertionError("no 12-cycle found in the simplicial automorphism group")
    rotation = min(order12)
    orbit, C = orbit_and_matrix(rotation)

    facet_determinants = [int(C[:, list(face)].det()) for face in FACES]
    if not all(abs(det) == 2 for det in facet_determinants):
        raise AssertionError(f"facet minors are not all +/-2: {facet_determinants}")

    action_data = []
    for p in autos:
        params = dihedral_parameters(p, orbit)
        if params is None:
            raise AssertionError(f"automorphism is not dihedral in the chosen orbit: {p}")
        epsilon, c = params
        M = action_matrix(epsilon, c)
        Cp = Matrix.hstack(*(C[:, p[i]] for i in range(12)))
        if M.det() not in (1, -1) or M*C != Cp:
            raise AssertionError(f"integral equivariance failed for {params}")
        action_data.append((epsilon, c, int(M.det())))

    assert len(graph_autos) == 24
    assert len(autos) == 24
    assert len(set(orbit)) == 12
    assert C.rank() == 3
    assert set(facet_determinants) == {-2, 2}
    assert len(set(action_data)) == 24

    return {
        "graph_automorphism_order": len(graph_autos),
        "simplicial_automorphism_order": len(autos),
        "automorphism_group_identification": "D_12 (dihedral order 24)",
        "orbit_length": len(orbit),
        "coefficient_matrix_rank": C.rank(),
        "coefficient_matrix_integral": True,
        "all_24_actions_preserve_rowspace": True,
        "all_induced_matrices_in_GL3Z": True,
        "facet_count": len(FACES),
        "facet_minor_values": sorted(set(facet_determinants)),
        "kind_kleinschmidt_l sop": "CERTIFIED",
        "old_T341_pairing_transfers_unchanged": False,
        "next_step": "recompute T341/T343 over this equivariant l.s.o.p.",
    }, C, orbit


def main():
    result, C, orbit = audit()
    print("T345 EXACT INTEGRAL EQUIVARIANT L.S.O.P. AUDIT")
    for key, value in result.items():
        print(f"{key}={value}")
    print("orbit=" + ",".join(map(str, orbit)))
    print("coefficient_matrix=")
    print(C)
    print("PASS")


if __name__ == "__main__":
    main()
