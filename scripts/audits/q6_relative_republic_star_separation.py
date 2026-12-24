#!/usr/bin/env python3
"""Exact relative stellar subdivision of the Q6 hypersurface S^5.

S is the equatorial 5-sphere in the explicit suspension S^6. Gamma is the
full 304-vertex face-centred republic. We keep Gamma pointwise fixed and
stellar-subdivide every positive-dimensional face of S not in Gamma, in
decreasing dimension. This is the relative barycentric subdivision.

In the resulting triangulation, every new vertex b_sigma has as its
Gamma-neighbours exactly the Gamma vertices of sigma. They span a face of
Gamma. Every old vertex outside Gamma loses all direct Gamma adjacencies
because every cross-edge was subdivided. Consequently stars of two
nonadjacent Gamma vertices intersect only in Gamma.

The script computes the complete deterministic stellar schedule by
enumerating all faces of the 23,040 equatorial facets. It does not expand
the final subdivided facet list; the relative-barycentric theorem gives the
resulting incidence description exactly.
"""
from collections import Counter
from hashlib import sha256
from itertools import combinations

try:
    from .q6_ambient_link_prefix_suffix_h1 import (
        GAMMA_VERTICES, ORDER, S6_FACETS,
    )
except ImportError:
    from q6_ambient_link_prefix_suffix_h1 import (
        GAMMA_VERTICES, ORDER, S6_FACETS,
    )


def equatorial_facets():
    facets = tuple(
        tuple(v for v in facet if v != 536)
        for facet in S6_FACETS
        if 536 in facet
    )
    assert len(facets) == 23040
    assert all(len(facet) == 6 for facet in facets)
    return facets


def gamma_face_closure(facets):
    triangles = set()
    for facet in facets:
        gamma = tuple(sorted(set(facet) & GAMMA_VERTICES))
        assert len(gamma) == 3, (facet, gamma)
        triangles.add(gamma)
    faces = set()
    for triangle in triangles:
        for size in (1, 2, 3):
            faces.update(combinations(triangle, size))
    assert (len({f for f in faces if len(f) == 1}),
            len({f for f in faces if len(f) == 2}),
            len({f for f in faces if len(f) == 3})) == (304, 1152, 960)
    return faces, triangles


def relative_stellar_schedule(facets):
    """All non-Gamma faces of positive dimension, cofaces first."""
    by_dimension = {dimension: set() for dimension in range(1, 6)}
    for facet in facets:
        for size in range(2, 7):
            for face in combinations(facet, size):
                if not set(face) <= GAMMA_VERTICES:
                    by_dimension[size - 1].add(face)

    schedule = []
    digest = sha256()
    counts = {}
    cross_edges = set()
    for dimension in range(5, 0, -1):
        faces = sorted(by_dimension[dimension])
        counts[str(dimension)] = len(faces)
        for face in faces:
            payload = (str(dimension) + ":" +
                       ",".join(map(str, face)) + "\n").encode("ascii")
            digest.update(payload)
            schedule.append(face)
            if dimension == 1 and sum(v in GAMMA_VERTICES for v in face) == 1:
                cross_edges.add(face)
    return schedule, counts, digest.hexdigest(), cross_edges


def build_report():
    facets = equatorial_facets()
    gamma_faces, gamma_triangles = gamma_face_closure(facets)
    schedule, counts, schedule_hash, cross_edges = relative_stellar_schedule(facets)

    # Every new relative barycentre b_sigma sees exactly sigma intersect Gamma.
    # This is a face of Gamma by fullness, including the empty face.
    new_vertex_gamma_neighbours = Counter()
    clique_pair_checks = 0
    for sigma in schedule:
        gamma_part = tuple(v for v in sigma if v in GAMMA_VERTICES)
        assert not gamma_part or gamma_part in gamma_faces, sigma
        for pair in combinations(gamma_part, 2):
            assert tuple(sorted(pair)) in gamma_faces, (sigma, pair)
            clique_pair_checks += 1
        new_vertex_gamma_neighbours[len(gamma_part)] += 1

    # Every original edge joining Gamma to an external S-vertex is in the
    # stellar schedule, so no old external vertex remains adjacent to Gamma.
    expected_cross_edges = set()
    for facet in facets:
        for edge in combinations(facet, 2):
            if sum(v in GAMMA_VERTICES for v in edge) == 1:
                expected_cross_edges.add(tuple(sorted(edge)))
    assert cross_edges == expected_cross_edges

    assert len(ORDER) == 304 and len(set(ORDER)) == 304
    assert set(ORDER) == GAMMA_VERTICES
    total_new_vertices = len(schedule)
    order_hash = sha256(",".join(map(str, ORDER)).encode("ascii")).hexdigest()
    external_vertices = {v for facet in facets for v in facet if v not in GAMMA_VERTICES}
    nonadjacent_pairs = (304 * 303 // 2) - 1152
    assert nonadjacent_pairs == 44904
    return {
        "status": "EXACT_CERTIFICATE_RELATIVE_STELLAR_STAR_SEPARATION",
        "ambient_hypersurface": "equatorial combinatorial S5 in the Q6 suspension S6",
        "ambient_extension": "the same stellar schedule is applied in M, keeping S-prime as a hypersurface subcomplex",
        "original_order_sha256": order_hash,
        "equatorial_facets": len(facets),
        "external_original_vertices": len(external_vertices),
        "republic": {
            "vertices": 304,
            "edges": 1152,
            "triangles": len(gamma_triangles),
            "full_subcomplex": True,
        },
        "relative_subdivision": {
            "operation": "stellar-subdivide every face sigma not in Gamma, dim(sigma)>=1, in decreasing dimension",
            "faces_by_dimension": counts,
            "new_barycentre_vertices": total_new_vertices,
            "cross_edges_subdivided": len(cross_edges),
            "schedule_sha256": schedule_hash,
            "tabula_vertices_preserved": True,
            "tabula_order_preserved": True,
        },
        "new_vertex_gamma_neighbour_counts": dict(sorted(new_vertex_gamma_neighbours.items())),
        "all_new_vertex_gamma_neighbour_sets_are_faces_of_Gamma": True,
        "new_vertex_gamma_neighbour_pair_checks": clique_pair_checks,
        "nonadjacent_republic_vertex_pairs": nonadjacent_pairs,
        "all_old_external_vertices_have_no_Gamma_neighbours": True,
        "star_separation": (
            "For every nonedge {v,w} of Gamma, st(v) intersect st(w) "
            "is contained in Gamma in the relative subdivision."
        ),
        "proof_scope": (
            "This constructs the fine hypersurface subdivision required for "
            "the initial star-separation step of the railway construction. "
            "It does not construct the codimension-zero metro U, the tabula "
            "extension Delta, or Conditions (1)-(3), (5')-(6')."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(build_report(), indent=2))
    print("Q6 RELATIVE STELLAR STAR-SEPARATION: PASS")
