#!/usr/bin/env python3
"""Higher-codimension incidence screen for Q6 ambient star-link pieces.

This is deliberately a diagnostic screen, not a PL ball/sphere recognizer.
For links of ambient faces of dimensions 2, 1 and 0 (link dimensions 3, 4,
5), it enumerates every distinct tabula threshold and records purity,
facet-dual connectivity, codimension-one incidence, Euler characteristic,
and boundary-facet count. No homology or PL conclusion is inferred.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_ambient_link_prefix_suffix_h1 import (
    GAMMA_VERTICES, ORDER_RANK, S6_FACETS
)


def connected(graph):
    if not graph:
        return False
    root = next(iter(graph))
    seen = {root}
    stack = [root]
    while stack:
        v = stack.pop()
        for w in graph[v] - seen:
            seen.add(w)
            stack.append(w)
    return len(seen) == len(graph)


def link_families(face_size):
    """Return each ambient face and its labelled complementary link facets."""
    links = defaultdict(list)
    for ambient_facet in S6_FACETS:
        gamma = set(ambient_facet) & GAMMA_VERTICES
        assert len(gamma) == 3
        label = min(ORDER_RANK[v] for v in gamma)
        for face in combinations(ambient_facet, face_size):
            link_facet = tuple(sorted(set(ambient_facet) - set(face)))
            links[tuple(face)].append((link_facet, label))
    return links


def inspect_state(link_dim, all_facets, selected):
    if not selected:
        return "empty"
    if len(selected) == len(all_facets):
        return "full"
    facet_size = link_dim + 1
    codim1_incidence = defaultdict(list)
    vertices = set()
    for facet in selected:
        vertices.update(facet)
        for face in combinations(facet, facet_size - 1):
            codim1_incidence[tuple(face)].append(facet)

    bad_incidence = sum(
        len(incident) not in (1, 2) for incident in codim1_incidence.values()
    )
    boundary_faces = [
        face for face, incident in codim1_incidence.items()
        if len(incident) == 1
    ]
    dual = {facet: set() for facet in selected}
    for incident in codim1_incidence.values():
        if len(incident) == 2:
            a, b = incident
            dual[a].add(b)
            dual[b].add(a)

    # Euler characteristic of the selected simplicial complex.
    all_faces = [set() for _ in range(link_dim + 1)]
    for facet in selected:
        for size in range(1, facet_size + 1):
            all_faces[size - 1].update(combinations(facet, size))
    chi = sum((1 if i % 2 == 0 else -1) * len(fs)
              for i, fs in enumerate(all_faces))

    if bad_incidence:
        return "bad_codim1_incidence"
    if not connected(dual):
        return "disconnected_facet_dual"
    if not boundary_faces:
        return "closed_proper_subset"
    if chi != 1:
        return "manifold_candidate_chi_not_one"
    return "manifold_candidate_chi_one"


def audit_higher_codimension():
    summary = {}
    total_states = 0
    for face_size in (3, 2, 1):
        link_dim = 6 - face_size
        links = link_families(face_size)
        histogram = Counter()
        face_threshold_counts = Counter()
        for face, labelled in links.items():
            facets = [facet for facet, _ in labelled]
            assert len(set(facets)) == len(facets), face
            labels = sorted({label for _, label in labelled})
            # A selected state changes only when the threshold passes a label.
            for cut in (label + 1 for label in labels if label < 303):
                selected = {
                    facet for facet, label in labelled if label < cut
                }
                kind = inspect_state(link_dim, facets, selected)
                histogram[kind] += 1
                face_threshold_counts[len(labels)] += 0
                total_states += 1
        summary[f"codim_{face_size}"] = {
            "ambient_face_dimension": face_size - 1,
            "link_dimension": link_dim,
            "ambient_faces": len(links),
            "distinct_threshold_states": sum(histogram.values()),
            "state_histogram": dict(sorted(histogram.items())),
            "scope": (
                "Incidence/connectivity/Euler diagnostic only; not a PL "
                "ball/sphere recognition certificate."
            ),
        }
    return {
        "status": "PASS_Q6_HIGHER_CODIMENSION_DIAGNOSTIC_COMPLETED",
        "total_distinct_threshold_states": total_states,
        "strata": summary,
        "pl_ball_or_sphere_claim": False,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_higher_codimension(), indent=2))
    print("Q6 HIGHER-CODIMENSION LINK SCREEN: COMPLETE")
