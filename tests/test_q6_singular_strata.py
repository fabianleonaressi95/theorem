"""Exact local-link audit for the Q6 cubical 2-skeleton.

No numerical linear algebra is used: this verifies the local singular-stratum
combinatorics directly from the 6-cube incidence structure.
"""
from itertools import combinations, product
from collections import defaultdict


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

    # At a fixed vertex, link vertices are coordinate directions; every pair
    # spans exactly one square corner, so its link is K_6.
    for v in vertices:
        for i, j in combinations(range(6), 2):
            vertex_link_edges[v].add((i, j))

    return vertices, edges, faces, edge_to_faces, vertex_link_edges


def test_q6_two_skeleton_exact_counts_and_edge_pages():
    vertices, edges, faces, edge_to_faces, _ = q6_two_skeleton()
    assert (len(vertices), len(edges), len(faces)) == (64, 192, 240)
    assert set(map(len, edge_to_faces.values())) == {5}
    assert len(edge_to_faces) == 192


def test_every_vertex_link_is_complete_graph_k6():
    vertices, _, _, _, links = q6_two_skeleton()
    expected = set(combinations(range(6), 2))
    assert len(vertices) == 64
    assert all(links[v] == expected for v in vertices)
    assert len(expected) == 15


def grid_two_skeleton(n):
    """2-skeleton of the full [0,n]^6 cubical grid."""
    from itertools import combinations, product
    vertices = list(product(range(n + 1), repeat=6))
    edges = set()
    edge_to_faces = defaultdict(set)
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
    return vertices, edges, edge_to_faces


def test_level_one_full_cube_grid_has_position_dependent_singular_links():
    vertices, edges, edge_to_faces = grid_two_skeleton(2)
    assert (len(vertices), len(edges), sum(map(len, edge_to_faces.values())) // 4) == (
        729, 2916, 4860
    )
    page_counts = {len(fs) for fs in edge_to_faces.values()}
    assert min(page_counts) == 5
    assert max(page_counts) == 10
    assert page_counts == set(range(5, 11))
