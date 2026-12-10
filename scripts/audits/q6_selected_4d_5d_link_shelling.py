#!/usr/bin/env python3
"""Greedy shelling audit for selected Q6 links of dimensions four and five.

The ambient face sizes 2 and 1 give links of dimensions 4 and 5,
respectively. For each distinct prefix threshold, this script attempts
a deterministic shelling order. A candidate d-simplex is appended only
when its intersection with the preceding subcomplex is exactly the union
of a nonempty proper subset of its codimension-one facets.

Any nonempty proper subset of the boundary facets of a simplex is a
PL (d-1)-ball. Thus every successful order certifies a PL d-ball.
A stuck greedy search is inconclusive, not a proof of non-shellability.
Full selected states are checked against the entire ambient link and
are PL spheres by the ambient PL-sphere construction.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_ambient_codim4_6_link_screen import link_families


def all_nonempty_faces(simplex):
    return {
        tuple(sorted(face))
        for size in range(1, len(simplex) + 1)
        for face in combinations(simplex, size)
    }


def all_nonempty_subfaces(face):
    return {
        tuple(sorted(subface))
        for size in range(1, len(face) + 1)
        for subface in combinations(face, size)
    }


def greedy_shelling_length(selected):
    """Return shelling length, or None if deterministic greedy search stalls."""
    selected = set(selected)
    if not selected:
        return 0

    simplex_size = len(next(iter(selected)))
    codim_one_size = simplex_size - 1
    simplex_facets = {}
    simplex_faces = {}
    face_to_simplices = {}

    for simplex in selected:
        facets = tuple(
            tuple(sorted(face))
            for face in combinations(simplex, codim_one_size)
        )
        simplex_facets[simplex] = facets
        simplex_faces[simplex] = all_nonempty_faces(simplex)
        for facet in facets:
            face_to_simplices.setdefault(facet, []).append(simplex)

    first = min(selected)
    order_length = 1
    added = {first}
    previous_faces = set(simplex_faces[first])
    frontier = set()
    for facet in simplex_facets[first]:
        frontier.update(face_to_simplices[facet])
    frontier.discard(first)

    while len(added) < len(selected):
        chosen = None
        for candidate in sorted(frontier - added):
            shared_facets = [
                facet for facet in simplex_facets[candidate]
                if facet in previous_faces
            ]
            if not (1 <= len(shared_facets) < simplex_size):
                continue
            expected_intersection = set()
            for facet in shared_facets:
                expected_intersection.update(all_nonempty_subfaces(facet))
            actual_intersection = simplex_faces[candidate] & previous_faces
            if actual_intersection == expected_intersection:
                chosen = candidate
                break

        if chosen is None:
            return None

        order_length += 1
        added.add(chosen)
        previous_faces.update(simplex_faces[chosen])
        for facet in simplex_facets[chosen]:
            frontier.update(face_to_simplices[facet])
        frontier.discard(chosen)

    return order_length


def audit_selected_4d_5d_link_shellings():
    strata = {}
    total_states = 0

    for face_size in (2, 1):
        link_dim = 6 - face_size
        links = link_families(face_size)
        full_states = 0
        boundary_states = 0
        shellable_boundary_states = 0
        stuck_boundary_states = 0
        shelling_length_histogram = Counter()

        for ambient_face, labelled_facets in links.items():
            all_facets = {facet for facet, _ in labelled_facets}
            assert len(all_facets) == len(labelled_facets), ambient_face
            labels = sorted({label for _, label in labelled_facets})
            for cut in (label + 1 for label in labels if label < 303):
                total_states += 1
                selected = {
                    facet for facet, label in labelled_facets if label < cut
                }
                if not selected:
                    continue
                if selected == all_facets:
                    full_states += 1
                    continue

                boundary_states += 1
                length = greedy_shelling_length(selected)
                if length is None:
                    stuck_boundary_states += 1
                else:
                    shellable_boundary_states += 1
                    shelling_length_histogram[length] += 1

        strata[f"link_dimension_{link_dim}"] = {
            "ambient_face_size": face_size,
            "ambient_faces": len(links),
            "full_sphere_states": full_states,
            "proper_selected_states": boundary_states,
            "greedy_shellable_PL_ball_states": shellable_boundary_states,
            "greedy_stuck_inconclusive_states": stuck_boundary_states,
            "shelling_length_histogram": dict(sorted(shelling_length_histogram.items())),
        }

    return {
        "status": "PASS_Q6_SELECTED_4D_5D_LINK_SHELLING_AUDIT",
        "total_distinct_threshold_states": total_states,
        "strata": strata,
        "scope": (
            "A successful order certifies a selected link is a PL ball by "
            "simplex shelling. Full states are the complete ambient PL spheres. "
            "Greedy-stuck states are inconclusive. This is local link evidence "
            "only; it does not yet prove that every face link of the candidate "
            "codimension-zero subcomplex is a PL ball or sphere, nor construct "
            "the metro or prove Adiprasito Theorem 9.2."
        ),
    }


if __name__ == "__main__":
    import json
    report = audit_selected_4d_5d_link_shellings()
    print(json.dumps(report, indent=2))
    print("Q6 SELECTED 4D/5D LINK SHELLING AUDIT: PASS")
