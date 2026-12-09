#!/usr/bin/env python3
"""Exact 0-sphere link audit for the Q6 3D link-manifold theorem.

A 2-face tau in the ambient combinatorial S^6 has a 3-dimensional link.
For each such link, its triangle-face links are controlled by ambient
5-faces. Every ambient 5-face must have exactly two incident 6-facets;
at each prefix threshold the selected subset of those two points is
empty, a singleton, or the full S^0.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_ambient_link_prefix_suffix_h1 import (
    GAMMA_VERTICES, ORDER, ORDER_RANK, S6_FACETS
)


def audit_codim1_zero_sphere_states():
    """Check all ambient codimension-one links at all 303 prefix cuts."""
    incident_labels = defaultdict(list)
    for facet in S6_FACETS:
        gamma = set(facet) & GAMMA_VERTICES
        assert len(gamma) == 3, (facet, gamma)
        label = min(ORDER_RANK[v] for v in gamma)
        for face in combinations(facet, 6):
            incident_labels[tuple(sorted(face))].append(label)

    assert len(incident_labels) == 161280
    assert all(len(labels) == 2 for labels in incident_labels.values())

    histogram = Counter()
    checked = 0
    for labels in incident_labels.values():
        for cut in range(1, len(ORDER)):
            selected_points = sum(label < cut for label in labels)
            assert selected_points in (0, 1, 2)
            histogram[selected_points] += 1
            checked += 1

    assert checked == 161280 * 303
    assert sum(histogram.values()) == checked
    return {
        "status": "PASS_Q6_CODIM1_LINK_S0_STATES",
        "ambient_codim1_faces": len(incident_labels),
        "prefix_cuts_per_face": 303,
        "link_cut_states_checked": checked,
        "selected_point_count_histogram": dict(sorted(histogram.items())),
        "all_ambient_links_are_two_point_spheres": True,
        "all_selected_links_are_empty_singleton_or_full_S0": True,
        "scope": (
            "Exact triangle-link gate for every selected 3D ambient link. "
            "Together with the codimension-two interval and codimension-three "
            "disk/sphere certificates, this proves all proper face links of "
            "each selected 3D link are PL balls or spheres. It does not prove "
            "that the 3D link itself is a ball or sphere."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_codim1_zero_sphere_states(), indent=2))
    print("Q6 CODIMENSION-ONE LINK S0 AUDIT: PASS")
