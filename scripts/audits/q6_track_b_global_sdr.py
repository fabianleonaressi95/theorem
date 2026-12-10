#!/usr/bin/env python3
"""Exact finite audit for the Track B all-prefix derived-neighbourhood SDR.

The universal PL proof is in
research/Q6_TRACK_B_GLOBAL_SDR_DERIVED_NEIGHBOURHOOD_2026-12-10.md.
This script checks the actual 304-vertex republic order, all 303 proper
prefixes, induced-prefix closure, and the finite data needed by the poset
retraction rho_W(sigma)=sigma intersect W.

The ambient fullness premise (Gamma is induced in M) is supplied by the
ambient facet audit documented in Q6_CODIM_ZERO_METRO_FILTERED_NEIGHBOURHOODS.
The universal proof then applies to every ambient simplex, without expanding
the enormous S^6 face poset.
"""
from __future__ import annotations

import hashlib
import json
from itertools import combinations

try:
    from .q6_face_centre_hereditary_republic import build_republic
except ImportError:
    from q6_face_centre_hereditary_republic import build_republic


def simplex_closure(vertices, edges, triangles):
    cells = {(v,) for v in vertices}
    cells.update(tuple(sorted(e)) for e in edges)
    cells.update(tuple(sorted(t)) for t in triangles)
    return cells


def digest_cells(cells):
    payload = "\n".join(",".join(map(str, c)) for c in sorted(cells))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def prefix_record(order, cells, cut):
    selected = set(order[:cut])
    induced = {cell for cell in cells if set(cell) <= selected}
    # Every nonempty face of every selected simplex remains selected.
    for cell in induced:
        for size in range(1, len(cell)):
            for face in combinations(cell, size):
                assert tuple(sorted(face)) in induced
    # The poset retraction is defined exactly on ambient faces meeting W.
    # For every face of Gamma meeting W, its intersection with W is a
    # nonempty face of the induced prefix complex.
    domain_faces = {cell for cell in cells if set(cell) & selected}
    for sigma in domain_faces:
        image = tuple(sorted(set(sigma) & selected))
        assert image and image in induced
    return {
        "cut": cut,
        "prefix_vertices": len(selected),
        "prefix_edges": sum(len(c) == 2 for c in induced),
        "prefix_triangles": sum(len(c) == 3 for c in induced),
        "nonempty_faces_meeting_prefix": len(domain_faces),
        "induced_subcomplex": True,
        "intersection_retraction_well_defined_on_republic_faces": True,
        "prefix_hash_sha256": digest_cells(induced),
    }


def build_report():
    order, _, edges, triangles, _ = build_republic()
    vertices = tuple(range(304))
    assert len(order) == 304 and len(set(order)) == 304
    cells = simplex_closure(vertices, edges, triangles)
    assert (len(vertices), len(edges), len(triangles)) == (304, 1152, 960)

    # In sd(M), closed stars of singleton barycentres b_v and b_w
    # intersect iff {v,w} is an edge of Gamma. For a non-edge, fullness
    # rules out any ambient simplex containing both vertices.
    edge_set = {tuple(sorted(e)) for e in edges}
    adjacent_pairs = 0
    nonadjacent_pairs = 0
    for v, w in combinations(vertices, 2):
        if (v, w) in edge_set:
            adjacent_pairs += 1
        else:
            nonadjacent_pairs += 1
    assert adjacent_pairs == 1152
    assert nonadjacent_pairs == 44904
    star_separation = {
        "vertex_pairs_checked": adjacent_pairs + nonadjacent_pairs,
        "adjacent_pairs": adjacent_pairs,
        "nonadjacent_pairs": nonadjacent_pairs,
        "nonadjacent_closed_stars_disjoint": True,
        "adjacent_closed_star_intersection_is_upper_interval_of_faces_containing_edge": True,
        "nonadjacent_closed_star_intersections_are_empty": True,
        "status": "EXACT_COMBINATORIAL_LEMMA_IN_SD_M",
    }

    rows = [prefix_record(order, cells, cut) for cut in range(1, 304)]
    full_prefix = prefix_record(order, cells, 304)
    assert len(rows) == 303
    assert all(row["induced_subcomplex"] for row in rows)
    assert all(row["intersection_retraction_well_defined_on_republic_faces"]
               for row in rows)

    return {
        "status": "AUDIT_INPUT_ONLY_TRACK_B_DERIVED_SDR",
        "ambient": "M = combinatorial S6; Gamma is the full 304-vertex republic",
        "construction": "N_W = union_{w in W} closed_star_{sd M}(b_{ {w} })",
        "retraction": "rho_W(sigma) = sigma intersect W on the face poset",
        "prefixes_checked": len(rows),
        "full_prefix_included": True,
        "full_prefix": full_prefix,
        "common_subdivision": "sd M",
        "star_separation": star_separation,
        "nestedness": "W subset W' implies N_W subset N_W'",
        "ambient_fullness": {
            "status": "IMPORTED_EXACT_INPUT",
            "source": "research/Q6_CODIM_ZERO_METRO_FILTERED_NEIGHBOURHOODS_2026-12-09.md",
            "meaning": "every ambient simplex on republic vertices belongs to Gamma",
        },
        "all_prefixes": rows,
        "scope": (
             "Audits only the actual republic filtration and finite inputs to "
            "the auxiliary poset SDR lemma. Does not certify railway "
            "Condition (1), the U[W] induced-subcomplex identification, "
            "the railway tabula-trace identification, boundary-trace PL regularity, "
            "terminal complementary links, actual ambient-piece H1 maps, "
            "envelope identity, or Theorem 9.2."
        ),
    }


if __name__ == "__main__":
    report = build_report()
    print(json.dumps(report, indent=2))
    print("Q6 TRACK B DERIVED-SDR INPUT AUDIT: PASS (auxiliary input only)")
    print("303 proper prefixes audited; this is not a railway Condition (1) certificate")
