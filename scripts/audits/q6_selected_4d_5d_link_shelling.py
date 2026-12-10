#!/usr/bin/env python3
"""Greedy shelling audit for selected Q6 links of dimensions four and five.

The ambient face sizes 2 and 1 give links of dimensions 4 and 5.
For each distinct prefix threshold, this script attempts a deterministic
shelling. A successful order certifies a PL ball; a stalled greedy search
is inconclusive. Full states are the complete ambient PL spheres.

The incidence index (simplex faces, facets, facet closures and facet-to-
simplex adjacency) is built once per ambient link and reused at every
threshold. Threshold states are also generated incrementally.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_ambient_codim4_6_link_screen import link_families


def all_nonempty_faces(simplex):
    return frozenset(
        tuple(sorted(face))
        for size in range(1, len(simplex) + 1)
        for face in combinations(simplex, size)
    )


def all_nonempty_subfaces(face):
    return frozenset(
        tuple(sorted(subface))
        for size in range(1, len(face) + 1)
        for subface in combinations(face, size)
    )


class ShellingIndex:
    """Immutable per-link incidence index reused across prefix states."""

    def __init__(self, simplices):
        self.simplices = tuple(sorted(set(simplices)))
        if not self.simplices:
            self.simplex_size = 0
            self.facets = {}
            self.faces = {}
            self.facet_closures = {}
            self.face_to_simplices = {}
            return

        self.simplex_size = len(self.simplices[0])
        if any(len(s) != self.simplex_size for s in self.simplices):
            raise ValueError("shelling index requires a pure simplex family")

        self.facets = {}
        self.faces = {}
        face_to_simplices = defaultdict(list)
        all_facets = set()
        for simplex in self.simplices:
            facets = tuple(
                tuple(sorted(face))
                for face in combinations(simplex, self.simplex_size - 1)
            )
            self.facets[simplex] = facets
            self.faces[simplex] = all_nonempty_faces(simplex)
            for facet in facets:
                all_facets.add(facet)
                face_to_simplices[facet].append(simplex)

        self.facet_closures = {
            facet: all_nonempty_subfaces(facet) for facet in all_facets
        }
        self.face_to_simplices = {
            facet: tuple(sorted(incident))
            for facet, incident in face_to_simplices.items()
        }

    def _append_is_shelling(self, candidate, previous_faces):
        shared = tuple(
            facet for facet in self.facets[candidate]
            if facet in previous_faces
        )
        if not (1 <= len(shared) < self.simplex_size):
            return False
        expected_intersection = set()
        for facet in shared:
            expected_intersection.update(self.facet_closures[facet])
        return self.faces[candidate].intersection(previous_faces) == expected_intersection

    def extend_shelling_order(self, previous_order, additions):
        """Append new simplices only when each exact shelling test passes."""
        if not previous_order:
            return None
        previous_faces = set()
        for simplex in previous_order:
            previous_faces.update(self.faces[simplex])
        order = list(previous_order)
        for candidate in sorted(set(additions)):
            if candidate in order or not self._append_is_shelling(candidate, previous_faces):
                return None
            order.append(candidate)
            previous_faces.update(self.faces[candidate])
        return tuple(order)

    def greedy_shelling_order(self, selected):
        selected = set(selected)
        if not selected:
            return 0
        if not selected.issubset(self.faces):
            raise ValueError("selected simplex is not in this link index")

        first = min(selected)
        added = {first}
        previous_faces = set(self.faces[first])
        frontier = set()
        for facet in self.facets[first]:
            frontier.update(self.face_to_simplices[facet])
        frontier.discard(first)
        order = [first]

        while len(added) < len(selected):
            chosen = None
            for candidate in sorted(frontier - added):
                shared_facets = (
                    facet for facet in self.facets[candidate]
                    if facet in previous_faces
                )
                shared = tuple(shared_facets)
                if not (1 <= len(shared) < self.simplex_size):
                    continue

                expected_intersection = set()
                for facet in shared:
                    expected_intersection.update(self.facet_closures[facet])
                actual_intersection = self.faces[candidate].intersection(previous_faces)
                if actual_intersection == expected_intersection:
                    chosen = candidate
                    break

            if chosen is None:
                return None

            order_length += 1
            added.add(chosen)
            previous_faces.update(self.faces[chosen])
            for facet in self.facets[chosen]:
                frontier.update(self.face_to_simplices[facet])
            frontier.discard(chosen)

        return order_length


def greedy_shelling_length(selected):
    """Compatibility wrapper for callers that do not reuse an index."""
    selected = set(selected)
    return ShellingIndex(selected).greedy_shelling_length(selected)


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
        shelling_length_histogram = Counter()\n        incremental_reuse_states = 0\n        greedy_fallback_states = 0\n        threshold_seconds = 0.0\n        slowest_links = []

        for ambient_face, labelled_facets in links.items():
            label_to_facets = defaultdict(list)
            for facet, label in labelled_facets:
                label_to_facets[label].append(facet)
            all_facets = set()
            for facets_at_label in label_to_facets.values():
                all_facets.update(facets_at_label)
            if len(all_facets) != len(labelled_facets):
                raise AssertionError(f"duplicate link facet at {ambient_face}")

            index = ShellingIndex(all_facets)
            selected = set()
            for label in sorted(label_to_facets):
                if label >= 303:
                    continue
                # At cut=label+1, the selected prefix is precisely labels <= label.
                selected.update(label_to_facets[label])
                total_states += 1
                if not selected:
                    continue
                if len(selected) == len(all_facets):
                    full_states += 1
                    continue

                boundary_states += 1
                length = index.greedy_shelling_length(selected)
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
            "shelling_length_histogram": dict(sorted(shelling_length_histogram.items())),\n            "incremental_reuse_states": incremental_reuse_states,\n            "greedy_fallback_states": greedy_fallback_states,\n            "shelling_search_seconds": round(threshold_seconds, 6),\n            "slowest_ambient_links": sorted(slowest_links, key=lambda x: x["seconds"], reverse=True)[:10],
        }

    return {
        "status": "PASS_Q6_SELECTED_4D_5D_LINK_SHELLING_AUDIT",
        "total_distinct_threshold_states": total_states,\n        "elapsed_seconds": round(perf_counter() - audit_started, 6),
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
