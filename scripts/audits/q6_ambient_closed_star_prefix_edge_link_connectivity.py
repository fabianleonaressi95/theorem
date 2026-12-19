#!/usr/bin/env python3
"""Incremental dual-connectivity screen for edge links of ambient closed-star prefixes.

For A_r = union_{v in W_r} cl st_M(v), the link of an ambient edge e
has facets F\\e for ambient 6-facets F containing e and meeting W_r.
A PL 6-manifold with boundary has each such nonempty edge link a PL
4-ball or 4-sphere, hence its facet dual graph is connected.

This is a necessary-condition screen only. It does not recognize PL
balls/spheres and does not certify the desired relative neighbourhood U.
"""
from collections import defaultdict
from itertools import combinations

import q6_ambient_link_prefix_suffix_h1 as ambient


class DSU:
    def __init__(self, n):
        self.parent = [-1] * n
        self.size = [1] * n
        self.components = 0
        self.active = 0

    def activate(self, i):
        assert self.parent[i] == -1
        self.parent[i] = i
        self.components += 1
        self.active += 1

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        self.components -= 1


def build_ranked_edge_links():
    rank = ambient.ORDER_RANK
    pending = defaultdict(lambda: defaultdict(list))
    for facet in ambient.S6_FACETS:
        gamma = [v for v in facet if v in ambient.GAMMA_VERTICES]
        assert len(gamma) == 3
        first_rank = min(rank[v] for v in gamma)
        for edge in combinations(facet, 2):
            edge = tuple(edge)
            link_facet = tuple(v for v in facet if v not in edge)
            assert len(link_facet) == 5
            pending[edge][first_rank].append(link_facet)
    return pending


def make_state(buckets):
    facets = []
    for r in sorted(buckets):
        facets.extend((r, face) for face in buckets[r])
    by_rank = defaultdict(list)
    for i, (r, face) in enumerate(facets):
        by_rank[r].append((i, face))
    return by_rank, DSU(len(facets))


def audit():
    pending = build_ranked_edge_links()
    states = {e: make_state(buckets) for e, buckets in pending.items()}
    active_codim1 = {e: defaultdict(list) for e in pending}
    order = ambient.ORDER
    first_failure = None
    worst_components = 0
    worst_record = None
    tested_prefixes = 0

    for r in range(1, len(order) + 1):
        for edge, (by_rank, dsu) in states.items():
            for i, link_facet in by_rank.get(r - 1, ()):
                dsu.activate(i)
                for codim_one in combinations(link_facet, 4):
                    key = tuple(codim_one)
                    neighbours = active_codim1[edge][key]
                    for previous in neighbours:
                        dsu.union(i, previous)
                    neighbours.append(i)

            if dsu.components > worst_components:
                worst_components = dsu.components
                worst_record = {
                    "prefix_length": r,
                    "edge": list(edge),
                    "link_dimension": 4,
                    "link_facets": dsu.active,
                    "dual_components": dsu.components,
                }
            if dsu.components > 1 and first_failure is None:
                first_failure = {
                    "prefix_length": r,
                    "prefix_last_vertex": order[r - 1],
                    "edge": list(edge),
                    "link_dimension": 4,
                    "link_facets": dsu.active,
                    "dual_components": dsu.components,
                }
        tested_prefixes += 1

    return {
        "ambient": "explicit face-centred combinatorial S6",
        "ambient_vertices": 538,
        "ambient_facets": len(ambient.S6_FACETS),
        "republic_vertices": len(order),
        "ambient_edges_tested": len(states),
        "tested_prefix_lengths": tested_prefixes,
        "tested_edge_prefix_pairs": len(states) * tested_prefixes,
        "first_disconnected_edge_link": first_failure,
        "maximum_dual_components": worst_components,
        "maximum_components_witness": worst_record,
        "scope": (
            "Necessary connectivity screen for nonempty edge links of the naive "
            "ambient closed-star union. A PL 4-ball or 4-sphere is connected; "
            "this test does not recognize either, does not certify all lower "
            "links, and does not establish a relative codimension-zero U."
        ),
    }


if __name__ == "__main__":
    import json
    report = audit()
    print(json.dumps(report, indent=2))
    if report["first_disconnected_edge_link"] is None:
        print("ALL TESTED EDGE LINKS CONNECTED (NOT PL BALL/SPHERE RECOGNITION)")
    else:
        print("DISCONNECTED EDGE LINK FOUND: AMBIENT CANDIDATE FAILS NECESSARY SCREEN")
