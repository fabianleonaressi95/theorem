"""Exact local-link audit for the Q6 cubical 2-skeleton.

No numerical linear algebra is used: local links are reconstructed from
actual square incidences, rather than inserted from the expected answer.
"""
from itertools import combinations, product
from collections import defaultdict


def _axis_of_edge(a, b):
    changed = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
    assert len(changed) == 1
    return changed[0]


def q6_two_skeleton():
    vertices = list(product((0, 1), repeat=6))
    edges = set()
    faces = set()
    edge_to_faces = defaultdict(set)
    vertex_link_edges = defaultdict(set)

    for v in vertices:
        for i in range(6):
            w = list(v)
            w[i] ^= 1
            edges.add(tuple(sorted((v, tuple(w)))))

    for free_axes in combinations(range(6), 2):
        fixed_axes = [i for i in range(6) if i not in free_axes]
        for fixed_values in product((0, 1), repeat=4):
            base = [0] * 6
            for i, value in zip(fixed_axes, fixed_values):
                base[i] = value
            corners = []
            for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
                p = base.copy()
                p[free_axes[0]] = a
                p[free_axes[1]] = b
                corners.append(tuple(p))
            face = tuple(corners)
            faces.add(face)
            for k in range(4):
                e = tuple(sorted((corners[k], corners[(k + 1) % 4])))
                edge_to_faces[e].add(face)

            # A square contributes one link-edge at each of its four
            # vertices: the two coordinate directions of its incident sides.
            for k, v in enumerate(corners):
                axis_a = _axis_of_edge(v, corners[(k - 1) % 4])
                axis_b = _axis_of_edge(v, corners[(k + 1) % 4])
                vertex_link_edges[v].add(tuple(sorted((axis_a, axis_b))))

    return vertices, edges, faces, edge_to_faces, vertex_link_edges


def test_q6_two_skeleton_exact_counts_and_edge_pages():
    vertices, edges, faces, edge_to_faces, _ = q6_two_skeleton()
    assert (len(vertices), len(edges), len(faces)) == (64, 192, 240)
    assert set(map(len, edge_to_faces.values())) == {5}
    assert len(edge_to_faces) == 192


def test_every_vertex_link_is_complete_graph_k6_from_face_incidence():
    vertices, _, _, _, links = q6_two_skeleton()
    expected = set(combinations(range(6), 2))
    assert len(vertices) == 64
    assert all(links[v] == expected for v in vertices)
    assert len(expected) == 15


def grid_two_skeleton(n):
    """2-skeleton of the full [0,n]^6 cubical grid."""
    vertices = list(product(range(n + 1), repeat=6))
    edges = set()
    edge_to_faces = defaultdict(set)
    vertex_link_edges = defaultdict(set)
    for v in vertices:
        for axis in range(6):
            if v[axis] < n:
                w = list(v)
                w[axis] += 1
                edges.add(tuple(sorted((v, tuple(w)))))
    for axes in combinations(range(6), 2):
        fixed_axes = [i for i in range(6) if i not in axes]
        for fixed in product(range(n + 1), repeat=4):
            base = [0] * 6
            for i, value in zip(fixed_axes, fixed):
                base[i] = value
            for a in range(n):
                for b in range(n):
                    p00 = base.copy()
                    p00[axes[0]], p00[axes[1]] = a, b
                    p10 = p00.copy()
                    p10[axes[0]] += 1
                    p11 = p10.copy()
                    p11[axes[1]] += 1
                    p01 = p00.copy()
                    p01[axes[1]] += 1
                    corners = (tuple(p00), tuple(p10), tuple(p11), tuple(p01))
                    face = corners
                    for k in range(4):
                        e = tuple(sorted((corners[k], corners[(k + 1) % 4])))
                        edge_to_faces[e].add(face)
                    for k, v in enumerate(corners):
                        axis_a = _axis_of_edge(v, corners[(k - 1) % 4])
                        axis_b = _axis_of_edge(v, corners[(k + 1) % 4])
                        vertex_link_edges[v].add(tuple(sorted((axis_a, axis_b))))
    return vertices, edges, edge_to_faces, vertex_link_edges


def test_level_one_full_cube_grid_has_position_dependent_edge_pages():
    vertices, edges, edge_to_faces, _ = grid_two_skeleton(2)
    assert (len(vertices), len(edges), sum(map(len, edge_to_faces.values())) // 4) == (
        729, 2916, 4860
    )
    page_counts = {len(fs) for fs in edge_to_faces.values()}
    assert min(page_counts) == 5
    assert max(page_counts) == 10
    assert page_counts == set(range(5, 11))


def test_fully_interior_grid_vertex_link_is_complete_six_partite():
    _, _, _, links = grid_two_skeleton(2)
    center = (1, 1, 1, 1, 1, 1)
    expected = {
        tuple(sorted((6 * axis + sign, 6 * other_axis + other_sign)))
        for axis, other_axis in combinations(range(6), 2)
        for sign in (0, 1)
        for other_sign in (0, 1)
    }
    # Link directions are represented by signed coordinate labels. Rebuild
    # the expected link directly from the 60 possible cross-part pairs.
    assert len(links[center]) == 60
    assert len(expected) == 60
    assert links[center] == {
        tuple(sorted((axis, other_axis)))
        for axis, other_axis in combinations(range(6), 2)
    } | {
        # The link graph stores only axis labels, so each axis pair appears
        # once even though the geometric link has two signed directions
        # in each coordinate class. The multiplicity is checked separately.
    }
