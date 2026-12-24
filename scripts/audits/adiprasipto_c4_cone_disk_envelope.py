#!/usr/bin/env python3
"""Exact certificate for the explicit disk envelope E = C4 * {a} in C4*C3.

The disk is a genuine 2-dimensional PL submanifold with boundary C4.
Its degree-two Artinian quotient is computed from its proper rational
coordinates in the 3D hyperplane w=0 of the ambient R^4 realization.
"""
from itertools import combinations
from sympy import Matrix, Rational

C4 = (0, 1, 2, 3)
APEX = 4
C3_OTHER = (5, 6)
C4_EDGES = ((0, 1), (1, 2), (2, 3), (0, 3))
DISK_TRIANGLES = tuple((a, b, APEX) for a, b in C4_EDGES)

# The disk lies in the w=0 hyperplane of the ambient R^4 free-sum realization.
# These first three coordinates give its proper realization in Q^3.
POINTS = {
    0: Matrix([1, 0, 0]),
    1: Matrix([0, 1, 0]),
    2: Matrix([-1, 0, 0]),
    3: Matrix([0, -1, 0]),
    4: Matrix([0, 0, 1]),
}
C4_POINTS = {v: POINTS[v][:2, :] for v in C4}

def faces_from_facets(facets):
    out = {frozenset()}
    for facet in facets:
        for r in range(1, len(facet) + 1):
            out.update(frozenset(s) for s in combinations(facet, r))
    return out

def link(faces, sigma):
    return {tau - sigma for tau in faces if sigma <= tau}

def f_vector(faces, maxdim=2):
    return tuple(sum(len(f) == i + 1 for f in faces) for i in range(maxdim + 1))

def connected(vertices, edges):
    if not vertices:
        return True
    seen = {next(iter(vertices))}
    while True:
        new = seen | {b for a, b in edges if a in seen} | {a for a, b in edges if b in seen}
        if new == seen:
            return seen == set(vertices)
        seen = new

def cycle_graph(faces):
    verts = {next(iter(s)) for s in faces if len(s) == 1}
    edges = [tuple(s) for s in faces if len(s) == 2]
    return (len(verts) == len(edges) and len(verts) >= 3
            and all(sum(v in e for e in edges) == 2 for v in verts)
            and connected(verts, edges))

def relation_matrix(vertices, points, edges):
    # Degree-two face monomials: all squares plus all 1-faces.
    monomials = [(v, v) for v in vertices] + [tuple(sorted(e)) for e in edges]
    index = {m: j for j, m in enumerate(monomials)}
    rows = []
    for p in vertices:
        for r in range(points[vertices[0]].rows):
            row = [0] * len(monomials)
            for q in vertices:
                m = tuple(sorted((p, q)))
                if m in index:
                    row[index[m]] += points[q][r]
            rows.append(row)
    return Matrix(rows), monomials

def exact_stress(R):
    basis = R.nullspace()
    assert len(basis) == 1
    return basis[0]

def main():
    facets = [frozenset(t) for t in DISK_TRIANGLES]
    faces = faces_from_facets(facets)
    fv = f_vector(faces)
    assert fv == (5, 8, 4)

    # Boundary is precisely C4; the four radial edges are interior.
    edge_incidence = {}
    for tri in facets:
        for e in combinations(tri, 2):
            key = frozenset(e)
            edge_incidence[key] = edge_incidence.get(key, 0) + 1
    boundary = {e for e, n in edge_incidence.items() if n == 1}
    assert boundary == {frozenset(e) for e in C4_EDGES}
    assert all(n in (1, 2) for n in edge_incidence.values())
    assert sum(n == 2 for n in edge_incidence.values()) == 4

    # Links certify a PL 2-manifold with boundary: apex link is C4,
    # each boundary vertex link is an interval, boundary-edge links are
    # a single vertex, and radial-edge links are two isolated vertices.
    assert cycle_graph(link(faces, frozenset((APEX,))))
    for v in C4:
        L = link(faces, frozenset((v,)))
        lv = {next(iter(s)) for s in L if len(s) == 1}
        le = [tuple(s) for s in L if len(s) == 2]
        assert len(lv) == 3 and len(le) == 2
        assert all(sum(x in e for e in le) <= 2 for x in lv)
        assert connected(lv, le)
        assert sum(sum(x in e for e in le) == 1 for x in lv) == 2
    for e in C4_EDGES:
        assert len(link(faces, frozenset(e))) == 2  # empty face + one vertex
    for v in C4:
        assert len(link(faces, frozenset((v, APEX)))) == 3  # empty face + two vertices
    assert len(faces) > 0

    # Every disk triangle is nondegenerate in Q^3.
    dets = []
    for tri in DISK_TRIANGLES:
        rank = Matrix.hstack(*(POINTS[v] for v in tri)).rank()
        assert rank == 3
        dets.append(rank)
    assert all(POINTS[v].rank() == 1 for v in POINTS)

    # Artinian degree-two quotient of E, over Q.
    E_edges = list(C4_EDGES) + [(v, APEX) for v in C4]
    RE, monE = relation_matrix(tuple(range(5)), POINTS, E_edges)
    assert RE.shape == (15, 13)
    assert RE.rank() == 12
    stressE = exact_stress(RE)
    assert len(monE) == 13

    # C4 reduction with the restricted rank-two LSOP.
    c4_edges = list(C4_EDGES)
    monC = [(v, v) for v in C4] + [tuple(sorted(e)) for e in c4_edges]
    idxC = {m: j for j, m in enumerate(monC)}
    rowsC = []
    for p in C4:
        for r in range(2):
            row = [0] * len(monC)
            for q in C4:
                m = tuple(sorted((p, q)))
                if m in idxC:
                    row[idxC[m]] += C4_POINTS[q][r]
            rowsC.append(row)
    RC = Matrix(rowsC)
    assert RC.shape == (8, 8) and RC.rank() == 7
    stressC = exact_stress(RC)

    # The unique disk stress is exactly the C4 stress extended by zero
    # on the four radial edges and all square monomials.
    expectedE = Matrix([0] * 5 + [1, 1, 1, 1] + [0] * 4)
    assert stressE == expectedE
    assert stressC == Matrix([0] * 4 + [1, 1, 1, 1])
    restriction = Matrix([[stressE[5 + i] for i in range(4)]])
    assert restriction == Matrix([[1, 1, 1, 1]])
    assert stressE[:5, :] == Matrix.zeros(5, 1)
    assert stressE[9:, :] == Matrix.zeros(4, 1)

    # Exact relative Artinian module for Cone Lemma II.
    # st^o_a(E) = (E, E-a) = (E, C4), so its relative face module
    # is I_C4/I_E and is generated in degree one by x_a.
    # In degree one, A^1(E) has monomial basis x_0,...,x_4.
    A1_relations = Matrix([
        [POINTS[v][r] for v in range(5)] for r in range(3)
    ])
    assert A1_relations.shape == (3, 5)
    assert A1_relations.rank() == 3
    assert A1_relations.rref()[1] == (0, 1, 4)
    A1_basis = [2, 3]  # quotient basis [x_2], [x_3]

    # Degree-two relative monomials are exactly x_a^2 and x_a*x_v.
    relative_monomials = [(APEX, APEX)] + [
        tuple(sorted((APEX, v))) for v in C4
    ]
    relative_index = {m: j for j, m in enumerate(relative_monomials)}
    relative_relations = []
    for r in range(3):
        row = [0] * len(relative_monomials)
        for v in range(5):
            mon = tuple(sorted((APEX, v)))
            if mon in relative_index:
                row[relative_index[mon]] += POINTS[v][r]
        relative_relations.append(row)
    A2_relative_relations = Matrix(relative_relations)
    assert A2_relative_relations.shape == (3, 5)
    assert A2_relative_relations.rank() == 3
    assert A2_relative_relations.rref()[1] == (0, 1, 2)
    A2_relative_basis = [3, 4]  # quotient basis [x_a*x_2], [x_a*x_3]

    # Multiplication by x_a is the face-ring-side map dual to the
    # partial derivative Cone Lemma II on geometric stress spaces.
    multiplication_columns = []
    for j in A1_basis:
        v = j  # A1 basis monomial x_v
        image = tuple(sorted((APEX, v)))
        multiplication_columns.append([
            int(image == relative_monomials[q])
            for q in A2_relative_basis
        ])
    multiplication_matrix = Matrix(multiplication_columns).T
    assert multiplication_matrix == Matrix.eye(2)
    assert A1_relations.rank() == A2_relative_relations.rank() == 3
    assert 5 - A1_relations.rank() == 2
    assert 5 - A2_relative_relations.rank() == 2

    print("C4 CONE-DISK ENVELOPE AUDIT")
    print("field=Q")
    print(f"E=C4*{{a}}: f-vector={fv}, Euler characteristic={5-8+4}")
    print("boundary(E)=C4: PASS")
    print("vertex/edge links: PL 2-manifold with boundary: PASS")
    print(f"nondegenerate triangle rank tests in Q^3={len(dets)}/4: PASS")
    print(f"degree-two relation matrix E: {RE.shape}, rank={RE.rank()}, dim A^2(E)={13-RE.rank()}")
    print(f"degree-two relation matrix C4: {RC.shape}, rank={RC.rank()}, dim A^2(C4)={8-RC.rank()}")
    print("unique geometric stress of E (squares, C4 edges, radial edges):")
    print(list(stressE))
    print("unique C4 stress (squares, C4 edges):")
    print(list(stressC))
    print("restriction/extension-by-zero identifies the two 1D stress spaces: PASS")
    print("dim A^2(E)=dim A^2(C4)=1; induced degree-two map is an isomorphism: PASS")
    print("Cone Lemma II relative pair (E,C4): A^1(E) basis=[x2,x3]: PASS")
    print("relative A^2(E,C4) basis=[x_a*x2,x_a*x3]: PASS")
    print("multiplication by x_a matrix on face modules:")
    print(multiplication_matrix)
    print("dual stress map (partial derivative d/dx_a) matrix=I_2: PASS")
    print("E is an explicit PL disk envelope in the chosen rational realization.")
    print("This certifies the envelope, not yet an octavian/hereditary railway.")

if __name__ == "__main__":
    main()
