#!/usr/bin/env python3
"""Incremental connectivity screen for all vertex links of ambient closed-star prefixes.

For A_r = union_{v in W_r} cl st_M(v), a vertex link is the pure
5-complex whose facets are F\\{x} for ambient 6-facets F containing x
and with min_rank(F intersect Gamma) < r.

A PL 6-manifold with boundary has each vertex link a PL 5-ball or
5-sphere, hence connected.  This audit checks that necessary condition
for every ambient vertex and every proper nonempty prefix, plus r=304.
It is NOT a ball/sphere recognition algorithm and does not certify that
the links are PL balls or spheres.
"""
from collections import defaultdict
from itertools import combinations

import q6_ambient_link_prefix_suffix_h1 as ambient


class IncrementalDisjointSet:
    def __init__(self, count):
        self.parent = [-1] * count
        self.size = [1] * count
        self.components = 0

    def activate(self, i):
        assert self.parent[i] == -1
        self.parent[i] = i
        self.components += 1

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.components -= 1


def build_ranked_vertex_links():
    """Map x to rank buckets of link facets; each facet occurs exactly once."""
    rank = ambient.ORDER_RANK
    pending = defaultdict(lambda: defaultdict(list))
    for facet in ambient.S6_FACETS:
        gamma = [v for v in facet if v in ambient.GAMMA_VERTICES]
        assert len(gamma) == 3
        first_rank = min(rank[v] for v in gamma)
        for x in facet:
            link_facet = tuple(sorted(v for v in facet if v != x))
            pending[x][first_rank].append(link_facet)
    assert len(pending) == 538
    return pending


def make_link_state(rank_buckets):
    """Prepare a DSU and active codimension-one-face incidence map for one x."""
    facets = []
    for rank in sorted(rank_buckets):
        facets.extend((rank, face) for face in rank_buckets[rank])
    dsu = IncrementalDisjointSet(len(facets))
    by_rank = defaultdict(list)
    for i, (rank, face) in enumerate(facets):
        by_rank[rank].append((i, face))
    return facets, by_rank, dsu


def audit():
    pending = build_ranked_vertex_links()
    states = {x: make_link_state(buckets) for x, buckets in pending.items()}
    active_faces = {x: defaultdict(list) for x in pending}
    order = ambient.ORDER
    first_failure = None
    tested = 0
    worst_components = 0
    worst_record = None

    # r=1,...,304; a facet enters exactly when its first Gamma rank is r-1.
    for r in range(1, len(order) + 1):
        for x, (_, by_rank, dsu) in states.items():
            for i, link_facet in by_rank.get(r - 1, ()):
                dsu.activate(i)
                for codim_one in combinations(link_facet, 5):
                    key = tuple(codim_one)
                    neighbours = active_faces[x][key]
                    # The preceding codimension-one screen checks this bound.
                    if len(neighbours) > 1:
                        dsu.union(i, neighbours[0])
                    neighbours.append(i)

            if dsu.components > 1 and (worst_record is None or
                                       dsu.components > worst_components):
                worst_components = dsu.components
                worst_record = {
                    "prefix_length": r,
                    "ambient_vertex": x,
                    "link_dimension": 5,
                    "link_facets": sum(dsu.parent[i] != -1
                                       for i in range(len(dsu.parent))),
                    "dual_components": dsu.components,
                }
            if dsu.components > 1 and first_failure is None:
                first_failure = {
                    "prefix_length": r,
                    "prefix_last_vertex": order[r - 1],
                    "ambient_vertex": x,
                    "link_dimension": 5,
                    "dual_components": dsu.components,
                    "link_facets": sum(p != -1 for p in dsu.parent),
                }
        tested += 1

    return {
        "ambient": "explicit face-centred combinatorial S6",
        "ambient_vertices": 538,
        "ambient_facets": len(ambient.S6_FACETS),
        "republic_vertices": len(order),
        "tested_prefix_lengths": tested,
        "tested_vertex_links": tested * 538,
        "first_disconnected_link": first_failure,
        "maximum_components_seen": worst_components,
        "maximum_components_witness": worst_record,
        "scope": (
            "Necessary connectivity screen for every vertex link of the naive "
            "ambient closed-star union. Connectedness is required for a PL "
            "5-ball or 5-sphere, but does not recognize either. This does not "
            "certify lower-dimensional links, PL ball/sphere type, or a distinct "
            "relative codimension-zero neighbourhood U."
        ),
    }


if __name__ == "__main__":
    import json
    report = audit()
    print(json.dumps(report, indent=2))
    if report["first_disconnected_link"] is None:
        print("ALL TESTED VERTEX LINKS CONNECTED (NOT PL BALL/SPHERE RECOGNITION)")
    else:
        print("DISCONNECTED VERTEX LINK FOUND: AMBIENT CANDIDATE FAILS NECESSARY SCREEN")
}