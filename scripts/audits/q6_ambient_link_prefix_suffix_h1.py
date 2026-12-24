#!/usr/bin/env python3
"""Ambient-link H1 audit for the Q6 face-centre republic in a triangulated S6.

The ambient S6 is the suspension of the recursively face-centred
triangulation of the boundary of the 6-cube. The republic consists of the
64 cube vertices and the 240 square centres, with each square coned to its
centre. This script checks every ambient vertex outside the republic:
for every cut of the certified 304-vertex order, the induced prefix and
suffix inside lk_M(x) intersect Gamma are connected and have H1(F_2)=0.

H1(F_2)=0 implies H1(Q)=0 by universal coefficients (H_0 is free).
This is a local homology gate for the star-neighbourhood construction.
It does NOT by itself prove that any union of closed stars is a PL
manifold, or establish railway Conditions (1)-(3).
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
import json


N = 6
CORE_ORDER = tuple(t ^ (t >> 1) for t in range(1 << N))
CORE_RANK = {v: i for i, v in enumerate(CORE_ORDER)}


def cube_faces_by_dimension():
    result = defaultdict(list)
    for fixed_mask in range(1 << N):
        dim = N - fixed_mask.bit_count()
        if dim > 5:
            continue
        for bits in range(1 << N):
            if bits & ~fixed_mask:
                continue
            result[dim].append((fixed_mask, bits))
    return result


FACES = cube_faces_by_dimension()
CENTRE_ID = {}
next_vertex = 64
for dim in range(2, 6):
    for face in FACES[dim]:
        CENTRE_ID[face] = next_vertex
        next_vertex += 1
assert next_vertex == 536


def face_vertices(face):
    fixed_mask, fixed_bits = face
    return tuple(v for v in range(1 << N)
                 if (v & fixed_mask) == fixed_bits)


def codimension_one_faces(face):
    fixed_mask, fixed_bits = face
    free = [i for i in range(N) if not ((fixed_mask >> i) & 1)]
    for coordinate in free:
        for value in (0, 1):
            yield (
                fixed_mask | (1 << coordinate),
                fixed_bits | (value << coordinate),
            )


@lru_cache(maxsize=None)
def top_simplices(face):
    """Top-dimensional simplices in the recursively coned cube face."""
    fixed_mask, _ = face
    dim = N - fixed_mask.bit_count()
    if dim == 0:
        return (face_vertices(face),)
    if dim == 1:
        return (tuple(sorted(face_vertices(face))),)

    centre = CENTRE_ID[face]
    result = set()
    for facet in codimension_one_faces(face):
        for simplex in top_simplices(facet):
            result.add(tuple(sorted((centre,) + tuple(simplex))))
    return tuple(sorted(result))


def ambient_s6_facets():
    boundary_facets = []
    for face in FACES[5]:
        boundary_facets.extend(top_simplices(face))
    assert len(boundary_facets) == 23040
    north, south = 536, 537
    facets = [
        tuple(sorted((north,) + simplex)) for simplex in boundary_facets
    ] + [
        tuple(sorted((south,) + simplex)) for simplex in boundary_facets
    ]
    assert len(facets) == 46080
    assert all(len(simplex) == 7 for simplex in facets)
    return tuple(facets)


S6_FACETS = ambient_s6_facets()
GAMMA_VERTICES = set(range(304))
CORE_EDGES = {
    tuple(sorted((v, v ^ (1 << bit))))
    for v in range(64) for bit in range(N)
    if not ((v >> bit) & 1)
}


def square_descriptors():
    out = []
    for i, j in combinations(range(N), 2):
        other = [k for k in range(N) if k not in (i, j)]
        for bits in range(1 << len(other)):
            base = sum(((bits >> q) & 1) << k
                       for q, k in enumerate(other))
            out.append((
                base,
                base | (1 << i),
                base | (1 << i) | (1 << j),
                base | (1 << j),
            ))
    return tuple(out)


SQUARES = square_descriptors()


def global_republic_order():
    gap_centres = defaultdict(list)
    for square in SQUARES:
        differing = [
            i for i in range(N)
            if ((square[0] ^ square[1]) >> i) & 1
            or ((square[0] ^ square[3]) >> i) & 1
        ]
        fixed_mask = sum(1 << i for i in range(N) if i not in differing)
        face = (fixed_mask, square[0] & fixed_mask)
        centre = CENTRE_ID[face]
        ordered = tuple(sorted(square, key=CORE_RANK.__getitem__))
        assert (ordered[0] ^ ordered[1]).bit_count() == 1
        assert (ordered[2] ^ ordered[3]).bit_count() == 1
        gap_centres[CORE_RANK[ordered[1]] + 1].append(centre)

    order = []
    for gap in range(65):
        order.extend(sorted(gap_centres[gap]))
        if gap < 64:
            order.append(CORE_ORDER[gap])
    assert len(order) == 304 and len(set(order)) == 304
    return tuple(order)


ORDER = global_republic_order()
ORDER_RANK = {v: i for i, v in enumerate(ORDER)}


def verify_republic_is_induced():
    """Every ambient top simplex meets Gamma in exactly one republic triangle."""
    gamma_edges = set(CORE_EDGES)
    gamma_triangles = set()
    for square in SQUARES:
        differing = [
            i for i in range(N)
            if ((square[0] ^ square[1]) >> i) & 1
            or ((square[0] ^ square[3]) >> i) & 1
        ]
        fixed_mask = sum(1 << i for i in range(N) if i not in differing)
        centre = CENTRE_ID[(fixed_mask, square[0] & fixed_mask)]
        for vertex in square:
            gamma_edges.add(tuple(sorted((centre, vertex))))
        for i in range(4):
            gamma_triangles.add(tuple(sorted(
                (centre, square[i], square[(i + 1) % 4])
            )))
    assert len(gamma_edges) == 1152
    assert len(gamma_triangles) == 960
    # Count the actual ambient top simplices over every republic triangle.
    # Surjectivity onto the 960 republic triangles plus a constant fibre size
    # is the exact 46,080 = 960 * 48 incidence certificate.
    incidence = Counter()
    for facet in S6_FACETS:
        gamma_part = tuple(sorted(set(facet) & GAMMA_VERTICES))
        assert len(gamma_part) == 3, gamma_part
        assert gamma_part in gamma_triangles, gamma_part
        incidence[gamma_part] += 1
    assert set(incidence) == gamma_triangles
    incidence_histogram = Counter(incidence.values())
    assert incidence_histogram == {48: 960}, incidence_histogram
    assert sum(incidence.values()) == 46080
    return {
        "republic_is_full_subcomplex": True,
        "ambient_top_simplex_intersection": "exactly one triangle of Gamma",
        "distinct_republic_triangles_seen": len(incidence),
        "ambient_facets_per_republic_triangle": {
            str(k): v for k, v in sorted(incidence_histogram.items())
        },
        "minimum_facets_per_republic_triangle": min(incidence.values()),
        "maximum_facets_per_republic_triangle": max(incidence.values()),
        "republic_edges": len(gamma_edges),
        "republic_triangles": len(gamma_triangles),
    }


def gf2_rank(vectors):
    basis = {}
    for value in vectors:
        while value:
            pivot = value.bit_length() - 1
            if pivot in basis:
                value ^= basis[pivot]
            else:
                basis[pivot] = value
                break
    return len(basis)


def induced_h1_f2(vertices, edges, triangles):
    selected = set(vertices)
    if not selected:
        return {"vertices": 0, "edges": 0, "components": 0, "beta1_f2": 0}

    selected_edges = [
        edge for edge in edges
        if edge[0] in selected and edge[1] in selected
    ]
    adjacency = {v: set() for v in selected}
    for a, b in selected_edges:
        adjacency[a].add(b)
        adjacency[b].add(a)

    unseen = set(selected)
    components = 0
    while unseen:
        components += 1
        root = unseen.pop()
        stack = [root]
        while stack:
            vertex = stack.pop()
            for neighbour in adjacency[vertex] & unseen:
                unseen.remove(neighbour)
                stack.append(neighbour)

    edge_index = {edge: i for i, edge in enumerate(selected_edges)}
    boundaries = []
    for a, b, c in triangles:
        if a in selected and b in selected and c in selected:
            boundaries.append(
                (1 << edge_index[tuple(sorted((a, b)))])
                ^ (1 << edge_index[tuple(sorted((a, c)))])
                ^ (1 << edge_index[tuple(sorted((b, c)))])
            )
    rank_d2 = gf2_rank(boundaries)
    beta1 = len(selected_edges) - len(selected) + components - rank_d2
    assert beta1 >= 0
    return {
        "vertices": len(selected),
        "edges": len(selected_edges),
        "components": components,
        "beta1_f2": beta1,
    }


def ambient_link_intersections():
    triangles_by_vertex = defaultdict(set)
    for facet in S6_FACETS:
        gamma_part = tuple(sorted(set(facet) & GAMMA_VERTICES))
        for vertex in facet:
            if vertex not in GAMMA_VERTICES:
                tau = tuple(v for v in gamma_part if v != vertex)
                if len(tau) > 3:
                    raise AssertionError(("link intersection dimension >2", vertex, tau))
                if len(tau) == 3:
                    triangles_by_vertex[vertex].add(tau)

    complexes = {}
    for vertex, triangles in triangles_by_vertex.items():
        triangles = tuple(sorted(triangles))
        edges = set()
        vertices = set()
        for a, b, c in triangles:
            vertices.update((a, b, c))
            edges.update((
                tuple(sorted((a, b))),
                tuple(sorted((a, c))),
                tuple(sorted((b, c))),
            ))
        complexes[vertex] = (
            tuple(sorted(vertices)),
            tuple(sorted(edges)),
            triangles,
        )

    assert len(complexes) == 234
    type_counts = Counter(
        ("3-face-centre" if 304 <= v < 464 else
         "4-face-centre" if 464 <= v < 524 else
         "5-face-centre" if 524 <= v < 536 else
         "suspension-apex")
        for v in complexes
    )
    assert type_counts == {
        "3-face-centre": 160,
        "4-face-centre": 60,
        "5-face-centre": 12,
        "suspension-apex": 2,
    }
    expected_triangles = {
        "3-face-centre": 24,
        "4-face-centre": 96,
        "5-face-centre": 320,
        "suspension-apex": 960,
    }
    for vertex, (_, _, triangles) in complexes.items():
        kind = (
            "3-face-centre" if 304 <= vertex < 464 else
            "4-face-centre" if 464 <= vertex < 524 else
            "5-face-centre" if 524 <= vertex < 536 else
            "suspension-apex"
        )
        assert len(triangles) == expected_triangles[kind]
    return complexes, type_counts


def audit_all_ambient_links():
    induced_report = verify_republic_is_induced()
    complexes, type_counts = ambient_link_intersections()
    checks_by_type = Counter()
    max_local_f_vector = {}
    for vertex, (local_vertices, local_edges, local_triangles) in complexes.items():
        kind = (
            "3-face-centre" if 304 <= vertex < 464 else
            "4-face-centre" if 464 <= vertex < 524 else
            "5-face-centre" if 524 <= vertex < 536 else
            "suspension-apex"
        )
        max_local_f_vector[kind] = (
            len(local_vertices), len(local_edges), len(local_triangles)
        )
        for cut in range(1, len(ORDER)):
            prefix = [v for v in local_vertices if ORDER_RANK[v] < cut]
            suffix = [v for v in local_vertices if ORDER_RANK[v] >= cut]
            for side, selected in (("prefix", prefix), ("suffix", suffix)):
                if not selected:
                    continue
                report = induced_h1_f2(selected, local_edges, local_triangles)
                assert report["components"] == 1, (
                    vertex, cut, side, report
                )
                assert report["beta1_f2"] == 0, (
                    vertex, cut, side, report
                )
                checks_by_type[kind] += 1

    total = sum(checks_by_type.values())
    assert total == 111990
    return {
        "ambient_manifold": "suspension of the recursively face-centred boundary of the 6-cube",
        "ambient_dimension": 6,
        "ambient_vertices": 538,
        "ambient_6_simplices": len(S6_FACETS),
        "republic_vertices": 304,
        **induced_report,
        "external_ambient_vertices": len(complexes),
        "external_vertex_types": dict(type_counts),
        "local_link_intersection_f_vectors": max_local_f_vector,
        "prefix_suffix_cuts_checked": total,
        "checks_by_external_vertex_type": dict(checks_by_type),
        "all_nonempty_external_link_prefixes_connected": True,
        "all_nonempty_external_link_suffixes_connected": True,
        "all_external_link_prefixes_H1_F2_zero": True,
        "all_external_link_suffixes_H1_F2_zero": True,
        "rational_H1_consequence": (
            "H1(F2)=0 implies H1(Q)=0 by universal coefficients, since H0 is free"
        ),
        "scope": (
            "This is an ambient-link homology audit. It does not by itself "
            "certify that the unions of closed stars are PL manifolds or prove "
            "railway Conditions (1)-(3)."
        ),
    }


if __name__ == "__main__":
    report = audit_all_ambient_links()
    print(json.dumps(report, indent=2))
    print("Q6 AMBIENT-LINK PREFIX/SUFFIX AUDIT: PASS")
    print("ambient S6: 538 vertices, 46080 six-simplices")
    print("external ambient vertices: 234")
    print("local prefix/suffix cuts: 111990")
    print("all nonempty local prefix/suffix complexes connected with H1(F2)=0")
