#!/usr/bin/env python3
"""Complete H2 audit for all Q6 external ambient-link prefix/suffix cuts.

The local link intersections are 2-dimensional face-centred cube skeleta.
A 2-cycle is a sum of complete square fans: radial edges force the four
triangles at a square-centre to have the same coefficient. The remaining
cycle condition is cancellation of the cubical square boundaries.

Thus beta_2 is the nullity of the cubical boundary matrix restricted to
the complete caps. We independently compare this with the exact F2 rank
of the full simplicial triangle-boundary matrix for every cut.
"""
from collections import Counter, defaultdict

from scripts.audits.q6_ambient_link_prefix_suffix_h1 import (
    ORDER,
    ORDER_RANK,
    ambient_link_intersections,
)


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


def components(vertices, edges):
    selected = set(vertices)
    adjacency = {v: set() for v in selected}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    unseen = set(selected)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            v = stack.pop()
            for u in adjacency[v] & unseen:
                unseen.remove(u)
                stack.append(u)
    return count


def cap_data(triangles):
    """Recover each square cap from its unique centre and four corners."""
    neighbours = defaultdict(set)
    for a, b, c in triangles:
        for v, x, y in ((a, b, c), (b, a, c), (c, a, b)):
            if v >= 64:
                neighbours[v].update((x, y))
    caps = []
    for centre, corners in neighbours.items():
        assert len(corners) == 4, (centre, corners)
        cycle_edges = {
            tuple(sorted((a, b)))
            for a, b, c in triangles
            if centre in (a, b, c)
            for x, y in [(tuple(v for v in (a, b, c) if v != centre))]
            for pair in [(x, y)]
            for a0, b0 in [pair]
            if False
        }
        # The four boundary edges are the core edges occurring in the fan.
        radial_triangles = [t for t in triangles if centre in t]
        boundary = set()
        for tri in radial_triangles:
            other = [v for v in tri if v != centre]
            boundary.add(tuple(sorted(other)))
        assert len(boundary) == 4, (centre, boundary)
        caps.append((centre, tuple(sorted(corners)), tuple(sorted(boundary))))
    return tuple(caps)


def induced_report(vertices, edges, triangles, caps):
    selected = set(vertices)
    selected_edges = tuple(
        e for e in edges if e[0] in selected and e[1] in selected
    )
    selected_triangles = tuple(
        t for t in triangles if all(v in selected for v in t)
    )
    edge_index = {e: i for i, e in enumerate(selected_edges)}
    triangle_boundaries = []
    for a, b, c in selected_triangles:
        triangle_boundaries.append(
            (1 << edge_index[tuple(sorted((a, b)))])
            ^ (1 << edge_index[tuple(sorted((a, c)))])
            ^ (1 << edge_index[tuple(sorted((b, c)))])
        )
    rank_d2 = gf2_rank(triangle_boundaries)
    beta2_simplicial = len(selected_triangles) - rank_d2
    cc = components(selected, selected_edges)
    rank_d1 = len(selected) - cc
    beta1 = len(selected_edges) - rank_d1 - rank_d2

    complete_caps = [
        cap for cap in caps
        if cap[0] in selected and all(v in selected for v in cap[1])
    ]
    core_edges = sorted({
        edge for _, _, boundary in complete_caps for edge in boundary
    })
    core_edge_index = {e: i for i, e in enumerate(core_edges)}
    cap_boundaries = []
    for _, _, boundary in complete_caps:
        vector = 0
        for edge in boundary:
            vector ^= 1 << core_edge_index[edge]
        cap_boundaries.append(vector)
    cap_boundary_rank = gf2_rank(cap_boundaries)
    beta2_caps = len(complete_caps) - cap_boundary_rank
    assert beta2_caps == beta2_simplicial, (
        len(selected), len(selected_triangles), rank_d2,
        len(complete_caps), cap_boundary_rank,
    )
    return {
        "components": cc,
        "beta1_f2": beta1,
        "beta2_f2": beta2_simplicial,
        "complete_caps": len(complete_caps),
        "cap_boundary_rank": cap_boundary_rank,
    }


def audit_all_local_h2():
    complexes, type_counts = ambient_link_intersections()
    histogram = Counter()
    by_type = defaultdict(Counter)
    maxima = Counter()
    checked = 0
    for vertex, (vertices, edges, triangles) in complexes.items():
        kind = (
            "3-face-centre" if 304 <= vertex < 464 else
            "4-face-centre" if 464 <= vertex < 524 else
            "5-face-centre" if 524 <= vertex < 536 else
            "suspension-apex"
        )
        caps = cap_data(triangles)
        for cut in range(1, len(ORDER)):
            prefix = [v for v in vertices if ORDER_RANK[v] < cut]
            suffix = [v for v in vertices if ORDER_RANK[v] >= cut]
            for side, selected in (("prefix", prefix), ("suffix", suffix)):
                if not selected:
                    continue
                report = induced_report(selected, edges, triangles, caps)
                assert report["components"] == 1
                assert report["beta1_f2"] == 0
                beta2 = report["beta2_f2"]
                histogram[beta2] += 1
                by_type[kind][beta2] += 1
                maxima[kind] = max(maxima[kind], beta2)
                checked += 1

    assert checked == 111990
    expected_maxima = {
        "3-face-centre": 1,
        "4-face-centre": 7,
        "5-face-centre": 31,
        "suspension-apex": 101,
    }
    assert dict(maxima) == expected_maxima
    return {
        "status": "PASS_Q6_AMBIENT_LINK_H2_CAP_AUDIT",
        "ambient_external_vertices": sum(type_counts.values()),
        "prefix_suffix_complexes_checked": checked,
        "all_connected": True,
        "all_H1_F2_zero": True,
        "all_H2_matches_complete_cap_kernel": True,
        "beta2_histogram": dict(sorted(histogram.items())),
        "beta2_histogram_by_type": {
            kind: dict(sorted(counts.items()))
            for kind, counts in by_type.items()
        },
        "maximum_beta2_by_type": dict(maxima),
        "interpretation": (
            "H2 classes are exactly linear combinations of complete square "
            "fans whose cubical boundary edges cancel. The nonzero H2 ranks "
            "are retained; they are not treated as failures."
        ),
        "scope": (
            "This is complete homology data for the 2-dimensional local "
            "prefix/suffix intersections. It does not construct the PL metro "
            "or prove Conditions (1)-(3), (5')-(6')."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_all_local_h2(), indent=2))
    print("Q6 AMBIENT-LINK H2 CAP AUDIT: PASS")
