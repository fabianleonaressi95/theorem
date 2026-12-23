#!/usr/bin/env python3
"""T316 incidence audit: O is the 24 cube face-vertex incidences.

Uses exact quaternion arithmetic in Q(sqrt(2)); standard library only.
"""
from itertools import product, combinations

ZERO = (0, 0)
ONE = (2, 0)


def raw(u, v):
    p, q = u
    r, s = v
    return (p*r + 2*q*s, p*s + q*r)


def qmul(x, y):
    a, b, c, d = x
    e, f, g, h = y

    def combine(terms):
        u = sum(t*raw(l, r)[0] for t, l, r in terms)
        v = sum(t*raw(l, r)[1] for t, l, r in terms)
        assert u % 2 == 0 and v % 2 == 0
        return (u//2, v//2)

    return (
        combine([(1, a, e), (-1, b, f), (-1, c, g), (-1, d, h)]),
        combine([(1, a, f), (1, b, e), (1, c, h), (-1, d, g)]),
        combine([(1, a, g), (-1, b, h), (1, c, e), (1, d, f)]),
        combine([(1, a, h), (1, b, g), (-1, c, f), (1, d, e)]),
    )


def qconj(x):
    return (x[0],) + tuple((-u, -v) for u, v in x[1:])


def group_2o():
    out = set()
    for i in range(4):
        for sign in (-1, 1):
            q = [ZERO]*4
            q[i] = (2*sign, 0)
            out.add(tuple(q))
    for signs in product((-1, 1), repeat=4):
        out.add(tuple((s, 0) for s in signs))
    for i, j in combinations(range(4), 2):
        for si, sj in product((-1, 1), repeat=2):
            q = [ZERO]*4
            q[i] = (0, si)
            q[j] = (0, sj)
            out.add(tuple(q))
    return out


def qact(q, vector):
    pure = ((0, 0),) + tuple((2*x, 0) for x in vector)
    out = qmul(qmul(q, pure), qconj(q))
    assert out[0] == (0, 0)
    values = []
    for a, b in out[1:]:
        assert b == 0 and a % 2 == 0
        values.append(a//2)
    return tuple(values)


def main():
    group = group_2o()
    ex = (1, 0, 0)
    v0 = (1, 1, 1)
    central_minus_one = ((-2, 0), ZERO, ZERO, ZERO)
    identity = (ONE, ZERO, ZERO, ZERO)

    faces = {
        tuple(sign if i == axis else 0 for i in range(3))
        for axis in range(3) for sign in (-1, 1)
    }
    vertices = set(product((-1, 1), repeat=3))
    incidences = {
        (face, vertex)
        for face in faces for vertex in vertices
        if sum(a*b for a, b in zip(face, vertex)) == 1
    }
    assert (len(group), len(faces), len(vertices), len(incidences)) == (48, 6, 8, 24)

    # Incidence matrix over GF(2), with rows indexed by directed faces
    # and columns by cube vertices. Its rank is an exact module invariant.
    face_list = sorted(faces)
    vertex_list = sorted(vertices)
    incidence_matrix = [
        [int((face, vertex) in incidences) for vertex in vertex_list]
        for face in face_list
    ]

    def rank_gf2(matrix):
        work = [row[:] for row in matrix]
        rows, cols = len(work), len(work[0])
        pivot_row = 0
        for col in range(cols):
            pivot = next((r for r in range(pivot_row, rows)
                          if work[r][col]), None)
            if pivot is None:
                continue
            work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
            for r in range(rows):
                if r != pivot_row and work[r][col]:
                    work[r] = [a ^ b for a, b in
                               zip(work[r], work[pivot_row])]
            pivot_row += 1
            if pivot_row == rows:
                break
        return pivot_row

    incidence_rank = rank_gf2(incidence_matrix)
    assert incidence_rank == 4
    assert [sum(row) for row in incidence_matrix] == [4] * 6
    assert [sum(incidence_matrix[i][j] for i in range(6))
            for j in range(8)] == [3] * 8

    # Equivariance of the 6 x 8 incidence matrix under all rotations.
    face_index = {face: i for i, face in enumerate(face_list)}
    vertex_index = {vertex: i for i, vertex in enumerate(vertex_list)}
    for q in group:
        face_perm = [face_index[qact(q, face)] for face in face_list]
        vertex_perm = [vertex_index[qact(q, vertex)] for vertex in vertex_list]
        for i in range(6):
            for j in range(8):
                assert incidence_matrix[i][j] == incidence_matrix[face_perm[i]][vertex_perm[j]]


    # Every spin quaternion maps the reference face/vertex pair to an
    # incident pair. The image is all 24 incidences, each with two lifts.
    image = {g: (qact(g, ex), qact(g, v0)) for g in group}
    assert set(image.values()) == incidences
    fibres = {pair: [g for g in group if image[g] == pair] for pair in incidences}
    assert set(map(len, fibres.values())) == {2}

    # The ordered-incidence stabilizer in 2O is exactly its centre {±1}.
    stabilizer = {g for g in group if image[g] == (ex, v0)}
    assert stabilizer == {identity, central_minus_one}

    face_degree = {
        face: sum(1 for f, _ in incidences if f == face)
        for face in faces
    }
    vertex_degree = {
        vertex: sum(1 for _, v in incidences if v == vertex)
        for vertex in vertices
    }
    assert set(face_degree.values()) == {4}
    assert set(vertex_degree.values()) == {3}

    # The face-vertex incidence graph is connected, with 14 nodes and 24 edges.
    nodes = [("F", face) for face in faces] + [("V", vertex) for vertex in vertices]
    adjacency = {node: set() for node in nodes}
    for face, vertex in incidences:
        f_node, v_node = ("F", face), ("V", vertex)
        adjacency[f_node].add(v_node)
        adjacency[v_node].add(f_node)
    seen, stack = set(), [nodes[0]]
    while stack:
        node = stack.pop()
        if node not in seen:
            seen.add(node)
            stack.extend(adjacency[node] - seen)
    assert len(seen) == 14

    # Its line graph has one node per incidence; adjacency means sharing
    # the face or the vertex. It is 5-regular (3+2 neighbours).
    line_degrees = {
        pair: sum(
            1 for other in incidences
            if other != pair and (other[0] == pair[0] or other[1] == pair[1])
        )
        for pair in incidences
    }
    assert set(line_degrees.values()) == {5}

    print("T316 cube face-vertex incidence audit: PASS")
    print("O acts simply transitively on the 24 face-vertex incidences")
    print("2O -> incidence flags: 24 fibres x 2 spin lifts; stabilizer is {+1,-1}")
    print("incidence graph: 6 faces + 8 vertices = 14 nodes; 24 edges; degrees (4,3); connected")
    print("line graph: 24 incidence flags, degree 5")
    print("GF(2) incidence matrix: 6 x 8, rank 4; equivariant under all 24 rotations")


if __name__ == "__main__":
    main()
