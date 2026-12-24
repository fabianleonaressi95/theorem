#!/usr/bin/env python3
"""Exact degree-one audit of the north-cone star-restriction square.

Model: Sigma = C4 * C3, with its standard rational free-sum realization
in Q^4.  The north cone is embedded in Q^5 by adjoining a new coordinate
and assigning rational heights a_v to the vertices of Sigma.

For every face sigma of Sigma (including the empty face), the script builds
the degree-one Artinian quotients of st_sigma(pi Sigma) and
st_{n*sigma}(susp Sigma), computes the global and local cone-I maps and
restriction maps, and checks the square exactly over Q.

This is a finite model audit of the source formula (Adiprasito v4,
Lemma 7.6 / cone-I coordinate elimination). It is not a proof of the
general source-specific statement in every degree or for every Sigma.
"""
from collections import Counter
from itertools import combinations

from sympy import Matrix, Rational, zeros


C4_EDGES = ((0, 1), (1, 2), (2, 3), (0, 3))
C3_EDGES = ((4, 5), (5, 6), (4, 6))
NORTH = 7

# Rational free-sum realization of C4 * C3 in Q^4.
POINTS = {
    0: Matrix([1, 0, 0, 0]),
    1: Matrix([0, 1, 0, 0]),
    2: Matrix([-1, 0, 0, 0]),
    3: Matrix([0, -1, 0, 0]),
    4: Matrix([0, 0, 1, 0]),
    5: Matrix([0, 0, Rational(-1, 2), 1]),
    6: Matrix([0, 0, Rational(-1, 2), -1]),
}
HEIGHTS = {v: Rational(v - 3, 2) for v in range(7)}
BASE_VERTICES = list(range(7))
CONE_VERTICES = [NORTH] + BASE_VERTICES


def all_faces(facets):
    result = {frozenset()}
    for facet in facets:
        for size in range(1, len(facet) + 1):
            result.update(frozenset(part) for part in combinations(facet, size))
    return result


def star_vertices(faces, sigma):
    vertices = set()
    for face in faces:
        if sigma <= face:
            vertices.update(face)
    return sorted(vertices)


def relation_matrix(coords, vertices, ambient_dimension):
    return Matrix([
        [coords[v][coordinate] for v in vertices]
        for coordinate in range(ambient_dimension)
    ])


def quotient_data(relations):
    """Return free variable positions and the exact quotient-coordinate map."""
    reduced, pivots = relations.rref()
    pivots = list(pivots)
    free = [j for j in range(relations.cols) if j not in pivots]

    def quotient_coordinates(vector):
        vector = Matrix(vector)
        result = [vector[j] for j in free]
        for row, pivot in enumerate(pivots):
            for column, free_position in enumerate(free):
                result[column] -= vector[pivot] * reduced[row, free_position]
        return Matrix(result)

    return free, quotient_coordinates


def base_coordinates(vertices):
    return relation_matrix(POINTS, vertices, 4)


def cone_coordinates(vertices):
    coords = {NORTH: Matrix([0, 0, 0, 0, 1])}
    for vertex in vertices:
        coords[vertex] = Matrix(list(POINTS[vertex]) + [HEIGHTS[vertex]])
    return relation_matrix(coords, [NORTH] + list(vertices), 5)


def cone_map(base_vertices, cone_vertices):
    base_data = quotient_data(base_coordinates(base_vertices))
    cone_data = quotient_data(cone_coordinates(base_vertices))
    base_free, _ = base_data
    _, cone_quotient = cone_data

    matrix = zeros(len(cone_data[0]), len(base_free))
    for column, position in enumerate(base_free):
        vertex = base_vertices[position]
        representative = [0] * len(cone_vertices)
        representative[cone_vertices.index(vertex)] = 1
        matrix[:, column] = cone_quotient(representative)
    return matrix, base_data, cone_data


def restriction_matrix(global_vertices, local_vertices, global_data, local_data):
    global_free, _ = global_data
    local_free, local_quotient = local_data
    matrix = zeros(len(local_free), len(global_free))

    for column, position in enumerate(global_free):
        vertex = global_vertices[position]
        representative = [0] * len(local_vertices)
        if vertex in local_vertices:
            representative[local_vertices.index(vertex)] = 1
        if local_free:
            matrix[:, column] = local_quotient(representative)
    return matrix


def main():
    facets = [
        frozenset(a) | frozenset(b)
        for a in C4_EDGES
        for b in C3_EDGES
    ]
    assert len(facets) == 12
    assert all(len(facet) == 4 for facet in facets)
    faces = all_faces(facets)
    assert len(faces) == 63

    # The projected realization has full rank four.
    assert base_coordinates(BASE_VERTICES).rank() == 4

    global_cone_map, global_base_data, global_cone_data = cone_map(
        BASE_VERTICES, CONE_VERTICES
    )
    assert global_cone_map == Matrix.eye(3)
    assert len(global_base_data[0]) == len(global_cone_data[0]) == 3

    face_count_by_local_dimension = Counter()
    checked_squares = 0
    maximum_defect_rank = 0

    # Check every closed face-star, including the empty face (the global square).
    for sigma in faces:
        local_vertices = star_vertices(faces, sigma)
        local_cone_vertices = [NORTH] + local_vertices

        local_cone_map, local_base_data, local_cone_data = cone_map(
            local_vertices, local_cone_vertices
        )
        base_restriction = restriction_matrix(
            BASE_VERTICES,
            local_vertices,
            global_base_data,
            local_base_data,
        )
        cone_restriction = restriction_matrix(
            CONE_VERTICES,
            local_cone_vertices,
            global_cone_data,
            local_cone_data,
        )

        defect = (
            local_cone_map * base_restriction
            - cone_restriction * global_cone_map
        )
        assert defect == zeros(*defect.shape), (
            "nonzero local naturality defect",
            tuple(sorted(sigma)),
            defect,
        )

        local_dimension = len(local_base_data[0])
        assert local_dimension == len(local_cone_data[0])
        face_count_by_local_dimension[local_dimension] += 1
        maximum_defect_rank = max(maximum_defect_rank, defect.rank())
        checked_squares += 1

    # The full simultaneous vertex-star restriction square in degree one.
    base_vertex_restrictions = []
    cone_vertex_restrictions = []
    for vertex in BASE_VERTICES:
        sigma = frozenset((vertex,))
        local_vertices = star_vertices(faces, sigma)
        local_cone_vertices = [NORTH] + local_vertices
        local_base_data = quotient_data(base_coordinates(local_vertices))
        local_cone_data = quotient_data(cone_coordinates(local_vertices))

        base_vertex_restrictions.append(restriction_matrix(
            BASE_VERTICES, local_vertices, global_base_data, local_base_data
        ))
        cone_vertex_restrictions.append(restriction_matrix(
            CONE_VERTICES, local_cone_vertices, global_cone_data, local_cone_data
        ))

    base_simultaneous = Matrix.vstack(*base_vertex_restrictions)
    cone_simultaneous = Matrix.vstack(*cone_vertex_restrictions)
    simultaneous_defect = (
        cone_simultaneous * global_cone_map
        - base_simultaneous
    )
    assert simultaneous_defect == zeros(*simultaneous_defect.shape)
    assert base_simultaneous.rank() == cone_simultaneous.rank() == 3
    assert len(base_simultaneous.nullspace()) == 0
    assert len(cone_simultaneous.nullspace()) == 0

    print("ADIPRASITO NORTH-CONE STAR NATURALITY AUDIT")
    print("coefficient_field=Q")
    print("model=Sigma=C4*C3; f_vector=(7,19,24,12)")
    print("projected_realization_rank=4")
    print(f"global_degree_one_quotient_dimensions=3 -> 3")
    print(f"global_cone_I_matrix={global_cone_map.tolist()}")
    print(f"closed_face_star_squares={checked_squares}/{len(faces)}: EXACT PASS")
    print(f"local_quotient_dimensions_by_count={dict(sorted(face_count_by_local_dimension.items()))}")
    print(f"maximum_exact_defect_rank={maximum_defect_rank}")
    print(
        "simultaneous_vertex_star_matrices="
        f"{base_simultaneous.shape} and {cone_simultaneous.shape}"
    )
    print(
        "simultaneous_vertex_star_ranks="
        f"{base_simultaneous.rank()} and {cone_simultaneous.rank()}"
    )
    print("simultaneous_vertex_star_kernels=0 and 0")
    print("simultaneous_vertex_star_square=EXACT PASS")
    print("SCOPE=degree-one finite model only; general quotient/Hall-Laman transport remains separate")


if __name__ == "__main__":
    main()
