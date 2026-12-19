#!/usr/bin/env python3
"""Necessary local pseudomanifold screen for ambient Q6 closed-star prefixes.

This tests the naive candidate N_r = union_{v in W_r} cl st_M(v)
inside the explicit 538-vertex triangulated S^6.  It does NOT test a
separately constructed codimension-zero U, so a failure is an obstruction
to this ambient candidate only, not to every possible métro.

For a vertex x outside W_r, lk_{N_r}(x) is the union of the 5-simplices
lk_M(x) coming from ambient 6-facets that contain at least one W_r vertex.
A necessary condition for this link to be a PL 5-manifold with boundary is
that every 4-face belongs to one or two of its 5-facets.  Incidence >2 is
an immediate local obstruction.  Passing this screen is NOT sufficient:
lower-dimensional links and ball/sphere recognition still have to be
checked.
"""
from collections import Counter, defaultdict
from itertools import combinations

import q6_ambient_link_prefix_suffix_h1 as ambient


def build_vertex_link_facets():
    """Return x -> [(5-simplex in lk_M(x), minimum republic rank in facet)]."""
    rank = ambient.ORDER_RANK
    out = defaultdict(list)
    for facet in ambient.S6_FACETS:
        gamma = [v for v in facet if v in ambient.GAMMA_VERTICES]
        assert len(gamma) == 3
        first_rank = min(rank[v] for v in gamma)
        for x in facet:
            link_facet = tuple(v for v in facet if v != x)
            out[x].append((link_facet, first_rank))
    assert len(out) == 538
    return out


def first_overfull_link_face(link_facets):
    incidence = Counter()
    for simplex in link_facets:
        for face in combinations(simplex, 5):
            incidence[tuple(sorted(face))] += 1
    bad = [(face, count) for face, count in incidence.items() if count > 2]
    if not bad:
        return None
    bad.sort(key=lambda item: (-item[1], item[0]))
    return bad[0]


def audit():
    links = build_vertex_link_facets()
    order = ambient.ORDER
    first_failure = None
    per_cut = []
    for r in range(1, len(order)):
        selected_count = 0
        for x, records in links.items():
            # If x itself is selected, its entire ambient link is present.
            if x in set(order[:r]):
                selected = [simplex for simplex, _ in records]
            else:
                selected = [simplex for simplex, first_rank in records
                            if first_rank < r]
            if not selected:
                continue
            selected_count += 1
            obstruction = first_overfull_link_face(selected)
            if obstruction is not None and first_failure is None:
                face, multiplicity = obstruction
                first_failure = {
                    "prefix_length": r,
                    "prefix_last_vertex": order[r - 1],
                    "ambient_vertex": x,
                    "link_dimension": 5,
                    "overfull_4_face": face,
                    "incidence": multiplicity,
                    "selected_link_facets": len(selected),
                }
        per_cut.append((r, selected_count))
        if first_failure is not None:
            break

    return {
        "ambient": "explicit face-centred combinatorial S6",
        "ambient_vertices": 538,
        "ambient_facets": len(ambient.S6_FACETS),
        "republic_vertices": len(order),
        "tested_prefix_lengths": len(per_cut),
        "first_failure": first_failure,
        "scope": (
            "Only the naive closed-star union inside the whole ambient M is tested. "
            "An overfull codimension-one link face disproves the PL-manifold "
            "condition for this candidate. No failure in this screen would not "
            "prove the manifold condition, and this does not rule out a different "
            "codimension-zero U with a relative triangulation."
        ),
    }


if __name__ == "__main__":
    import json
    report = audit()
    print(json.dumps(report, indent=2))
    if report["first_failure"] is None:
        print("NO CODIMENSION-ONE OBSTRUCTION FOUND IN SCREEN (NOT A MANIFOLD CERTIFICATE)")
    else:
        print("AMBIENT CLOSED-STAR CANDIDATE: LOCAL PSEUDOMANIFOLD OBSTRUCTION FOUND")
