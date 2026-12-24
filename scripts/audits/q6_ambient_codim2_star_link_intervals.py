#!/usr/bin/env python3
"""Codimension-two link-interval audit for all Q6 prefix star unions.

For a prefix W_r of the 304-vertex tabula, an ambient 6-simplex is in
the union of the closed stars of W_r exactly when its republic triangle
contains a vertex of W_r. Label each ambient facet by the least global
rank of its three republic vertices.

Every codimension-two face of the ambient combinatorial S6 has a circular
link. This audit proves that, for every one of the 303 cuts, the selected
facets in each such link form either the empty set, the whole circle, or
one connected interval. This rules out multiple local boundary arcs at
codimension two. It is not a full PL-manifold certificate: higher
codimension links still need ball/sphere recognition.
"""
from collections import Counter, defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))


from scripts.audits.q6_ambient_link_prefix_suffix_h1 import (
    GAMMA_VERTICES,
    ORDER,
    ORDER_RANK,
    S6_FACETS,
)


def build_codim1_incidence():
    incidence = defaultdict(list)
    for facet_id, facet in enumerate(S6_FACETS):
        for omit in range(7):
            face = facet[:omit] + facet[omit + 1:]
            incidence[face].append(facet_id)
    assert len(incidence) == 161280
    assert all(len(facets) == 2 for facets in incidence.values())
    return incidence


def build_codim2_link_cycles(codim1_incidence):
    links = defaultdict(lambda: defaultdict(set))
    for codim1_face, incident_facets in codim1_incidence.items():
        first, second = incident_facets
        for omit in range(6):
            codim2_face = (
                codim1_face[:omit] + codim1_face[omit + 1:]
            )
            links[codim2_face][first].add(second)
            links[codim2_face][second].add(first)

    assert len(links) == 222720
    return links


def audit_cycle_thresholds():
    codim1 = build_codim1_incidence()
    links = build_codim2_link_cycles(codim1)
    facet_labels = []
    for facet in S6_FACETS:
        gamma_vertices = set(facet) & GAMMA_VERTICES
        assert len(gamma_vertices) == 3
        facet_labels.append(min(ORDER_RANK[v] for v in gamma_vertices))

    cycle_length_histogram = Counter()
    total_thresholds = 0
    for face, adjacency in links.items():
        vertices = set(adjacency)
        assert vertices
        assert all(len(adjacency[v]) == 2 for v in vertices), face

        # A connected finite 2-regular graph is a cycle.
        seen = {next(iter(vertices))}
        stack = list(seen)
        while stack:
            current = stack.pop()
            for neighbour in adjacency[current] - seen:
                seen.add(neighbour)
                stack.append(neighbour)
        assert seen == vertices, face
        cycle_length_histogram[len(vertices)] += 1

        # A facet is selected at cut r iff its label is < r. Each cycle
        # edge contributes one transition for r in (min(label), max(label)].
        events = [0] * (len(ORDER) + 2)
        for first in vertices:
            for second in adjacency[first]:
                if first < second:
                    low, high = sorted((
                        facet_labels[first], facet_labels[second]
                    ))
                    if low < high:
                        events[low + 1] += 1
                        events[high + 1] -= 1

        transitions = 0
        for cut in range(1, len(ORDER)):
            transitions += events[cut]
            assert transitions in (0, 2), (
                face, cut, transitions,
                sorted(facet_labels[f] for f in vertices),
            )
            total_thresholds += 1

    assert dict(cycle_length_histogram) == {4: 184320, 6: 38400}
    assert total_thresholds == 222720 * 303
    return {
        "status": "PASS_Q6_AMBIENT_CODIM2_STAR_LINK_INTERVALS",
        "ambient_codim1_faces": len(codim1),
        "ambient_codim2_faces": len(links),
        "codim2_link_cycle_length_histogram": dict(
            sorted(cycle_length_histogram.items())
        ),
        "prefix_cuts_per_link": 303,
        "link_thresholds_checked": total_thresholds,
        "all_codim1_faces_have_two_ambient_facets": True,
        "all_codim2_links_are_cycles": True,
        "all_selected_facet_sets_are_empty_full_or_one_interval": True,
        "scope": (
            "For every prefix, the ambient star union has no branching or "
            "multiple boundary arcs in any codimension-two link. This is "
            "a necessary local PL gate, not a proof that all higher-codimension "
            "links are PL balls or spheres, and not yet the metro U in M."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_cycle_thresholds(), indent=2))
    print("Q6 AMBIENT CODIMENSION-TWO STAR-LINK AUDIT: PASS")
