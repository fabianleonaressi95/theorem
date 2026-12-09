"""Exact audit of the T224 relative two-sheet target and subdivision map."""
from itertools import combinations, product
from collections import Counter, defaultdict


def weight(v):
    return sum(v)


def vertices_of_square(axes, fixed):
    fixed_axes = tuple(i for i in range(6) if i not in axes)
    out = {}
    for a, b in product((0, 1), repeat=2):
        v = [0] * 6
        v[axes[0]], v[axes[1]] = a, b
        for i, bit in zip(fixed_axes, fixed):
            v[i] = bit
        out[(a, b)] = tuple(v)
    return out


def edge_key(a, b):
    return tuple(sorted((a, b)))


def edge_chain(boundary):
    out = Counter()
    for a, b in zip(boundary, boundary[1:] + boundary[:1]):
        key = edge_key(a, b)
        out[key] += 1 if (a, b) == key else -1
    return {edge: coefficient for edge, coefficient in out.items() if coefficient}


def add_chains(*chains):
    out = Counter()
    for chain in chains:
        out.update(chain)
    return {edge: coefficient for edge, coefficient in out.items() if coefficient}


def square_class(q):
    ws = [weight(v) for v in q.values()]
    if max(ws) <= 3:
        return "minus"
    if min(ws) >= 3:
        return "plus"
    return "cross"


def audit():
    original_vertices = set(product((0, 1), repeat=6))
    original_edges = set()
    lower_edges, upper_edges = set(), set()
    lower_squares, upper_squares = set(), set()
    lower_triangles, upper_triangles = set(), set()
    interface_edges = set()
    lower, upper, crossing = 0, 0, 0
    chain_checks = 0

    # Original Q6 edges, partitioned by closed side.
    for v in original_vertices:
        for i in range(6):
            if v[i] == 0:
                u = list(v)
                u[i] = 1
                u = tuple(u)
                e = edge_key(v, u)
                original_edges.add(e)
                if max(weight(v), weight(u)) <= 3:
                    lower_edges.add(e)
                if min(weight(v), weight(u)) >= 3:
                    upper_edges.add(e)

    # All original 2-faces and their subdivision images.
    for axes in combinations(range(6), 2):
        for fixed in product((0, 1), repeat=4):
            q = vertices_of_square(axes, fixed)
            kind = square_class(q)
            v00, v10, v01, v11 = q[(0, 0)], q[(1, 0)], q[(0, 1)], q[(1, 1)]
            original_oriented = (v00, v10, v11, v01)
            if kind == "minus":
                lower += 1
                lower_squares.add(frozenset(q.values()))
                image = [original_oriented]
            elif kind == "plus":
                upper += 1
                upper_squares.add(frozenset(q.values()))
                image = [original_oriented]
            else:
                crossing += 1
                assert [weight(v) for v in (v00, v10, v01, v11)] == [2, 3, 3, 4]
                lower_tri = (v00, v10, v01)
                upper_tri = (v10, v11, v01)
                assert max(map(weight, lower_tri)) <= 3
                assert min(map(weight, upper_tri)) >= 3
                diagonal = edge_key(v10, v01)
                assert weight(v10) == weight(v01) == 3
                interface_edges.add(diagonal)
                lower_triangles.add(frozenset(lower_tri))
                upper_triangles.add(frozenset(upper_tri))
                image = [lower_tri, upper_tri]

            # Chain-map check: boundary of the subdivision image equals
            # the boundary of the original oriented square.
            lhs = add_chains(*(edge_chain(tuple(t)) for t in image))
            rhs = edge_chain(original_oriented)
            assert lhs == rhs
            chain_checks += 1

    # Interface is the Johnson graph J(6,3).
    interface_vertices = {v for v in original_vertices if weight(v) == 3}
    degree = Counter()
    for a, b in interface_edges:
        degree[a] += 1
        degree[b] += 1
    assert len(interface_vertices) == 20
    assert len(interface_edges) == 90
    assert set(degree) == interface_vertices
    assert set(degree.values()) == {9}
    adjacency = defaultdict(set)
    for a, b in interface_edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    reached = set()
    frontier = [next(iter(interface_vertices))]
    while frontier:
        vertex = frontier.pop()
        if vertex in reached:
            continue
        reached.add(vertex)
        frontier.extend(adjacency[vertex] - reached)
    assert reached == interface_vertices
    for a, b in interface_edges:
        assert sum(x != y for x, y in zip(a, b)) == 2

    # Sheet intersections and cell counts.
    lower_vertices = {v for v in original_vertices if weight(v) <= 3}
    upper_vertices = {v for v in original_vertices if weight(v) >= 3}
    lower_sheet_edges = lower_edges | interface_edges
    upper_sheet_edges = upper_edges | interface_edges
    lower_sheet_faces = lower_squares | lower_triangles
    upper_sheet_faces = upper_squares | upper_triangles
    assert lower_vertices & upper_vertices == interface_vertices
    assert lower_sheet_edges & upper_sheet_edges == interface_edges
    assert not (lower_sheet_faces & upper_sheet_faces)
    assert len(original_edges) == 192
    assert lower_edges | upper_edges == original_edges
    lower_face_count = len(lower_squares) + len(lower_triangles)
    upper_face_count = len(upper_squares) + len(upper_triangles)
    lower_edge_count = len(lower_edges) + len(interface_edges)
    upper_edge_count = len(upper_edges) + len(interface_edges)
    assert (len(lower_vertices), len(lower_edges), len(interface_edges), lower_face_count) == (42, 96, 90, 165)
    assert (len(upper_vertices), len(upper_edges), len(interface_edges), upper_face_count) == (42, 96, 90, 165)
    assert (lower, upper, crossing) == (75, 75, 90)
    assert (len(lower_triangles), len(upper_triangles)) == (90, 90)

    # The relative subcomplex A0 is the original lower carrier.
    a0_counts = (len(lower_vertices), len(lower_edges), len(lower_squares))
    assert a0_counts == (42, 96, 75)

    union_counts = (
        len(lower_vertices) + len(upper_vertices) - len(interface_vertices),
        lower_edge_count + upper_edge_count - len(interface_edges),
        lower_face_count + upper_face_count,
    )
    assert union_counts == (64, 282, 330)

    return {
        "original_square_partition": {"minus": lower, "plus": upper, "crossing": crossing},
        "interface": {
            "graph": "J(6,3)",
            "vertices": len(interface_vertices),
            "edges": len(interface_edges),
            "degree_min": min(degree.values()),
            "degree_max": max(degree.values()),
            "cycle_rank": len(interface_edges) - len(interface_vertices) + 1,
            "connected": len(reached) == len(interface_vertices),
        },
        "lower_sheet_f_vector": (len(lower_vertices), lower_edge_count, lower_face_count),
        "upper_sheet_f_vector": (len(upper_vertices), upper_edge_count, upper_face_count),
        "relative_subcomplex_A0_f_vector": a0_counts,
        "union_f_vector": union_counts,
        "subdivision_chain_identity_checks": chain_checks,
        "relative_chain_map_preserves_interface_edges": True,
        "intersection_is_exactly_interface_graph": True,
        "all_192_original_edges_preserved": len(original_edges) == 192,
        "sheet_face_intersection_empty": not (lower_sheet_faces & upper_sheet_faces),
    }


if __name__ == "__main__":
    print(audit())
