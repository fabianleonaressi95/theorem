#!/usr/bin/env python3
"""Instrumented greedy shelling audit for selected Q6 links of dimensions four and five.

Successful simplex orders are exact shelling certificates. Greedy stalls are
inconclusive. Prefix certificates are extended only after checking every new
simplex against the exact shelling-intersection criterion; otherwise the
deterministic full greedy search is rerun.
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
        """Return an extended certificate iff every appended simplex shells."""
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
            return ()
        if not selected.issubset(self.faces):
            raise ValueError("selected simplex is not in this link index")

        first = min(selected)
        added = {first}
        order = [first]
        previous_faces = set(self.faces[first])
        frontier = set()
        for facet in self.facets[first]:
            frontier.update(self.face_to_simplices[facet])
        frontier.discard(first)

        while len(added) < len(selected):
            chosen = None
            for candidate in sorted(frontier - added):
                if candidate in selected and self._append_is_shelling(candidate, previous_faces):
                    chosen = candidate
                    break
            if chosen is None:
                return None
            order.append(chosen)
            added.add(chosen)
            previous_faces.update(self.faces[chosen])
            for facet in self.facets[chosen]:
                frontier.update(self.face_to_simplices[facet])
            frontier.discard(chosen)
        return tuple(order)

    def greedy_shelling_length(self, selected):
        order = self.greedy_shelling_order(selected)
        return None if order is None else len(order)


def greedy_shelling_length(selected):
    """Compatibility wrapper for callers that do not reuse an index."""
    selected = set(selected)
    return ShellingIndex(selected).greedy_shelling_length(selected)


def audit_selected_4d_5d_link_shellings():
    audit_started = perf_counter()
    strata = {}
    total_states = 0

    for face_size in (2, 1):
        link_dim = 6 - face_size
        links = link_families(face_size)
        full_states = boundary_states = shellable_states = stuck_states = 0
        shelling_length_histogram = Counter()
        incremental_reuse_states = greedy_fallback_states = 0
        shelling_search_seconds = 0.0
        slowest_links = []

        for ambient_face, labelled_facets in links.items():
            link_started = perf_counter()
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
            previous_selected = set()
            previous_order = None
            for label in sorted(label_to_facets):
                if label >= 303:
                    continue
                selected.update(label_to_facets[label])
                total_states += 1
                if not selected:
                    continue
                if len(selected) == len(all_facets):
                    full_states += 1
                    continue

                boundary_states += 1
                new_simplices = selected - previous_selected
                state_started = perf_counter()
                order = (
                    index.extend_shelling_order(previous_order, new_simplices)
                    if previous_order is not None else None
                )
                if order is not None:
                    incremental_reuse_states += 1
                else:
                    greedy_fallback_states += 1
                    order = index.greedy_shelling_order(selected)
                shelling_search_seconds += perf_counter() - state_started
                previous_selected = set(selected)
                previous_order = order

                if order is None:
                    stuck_states += 1
                else:
                    shellable_states += 1
                    shelling_length_histogram[len(order)] += 1

            slowest_links.append({
                "ambient_face": list(ambient_face),
                "seconds": round(perf_counter() - link_started, 6),
            })
            print(json.dumps({
                "progress": "link_complete",
                "link_dimension": link_dim,
                "ambient_face": list(ambient_face),
                "elapsed_seconds": round(perf_counter() - link_started, 6),
                "threshold_states_processed": sum(1 for label in label_to_facets if label < 303),
                "boundary_states": boundary_states,
                "shellable_states": shellable_states,
                "inconclusive_states": stuck_states,
            }), flush=True)

        strata[f"link_dimension_{link_dim}"] = {
            "ambient_face_size": face_size,
            "ambient_faces": len(links),
            "full_sphere_states": full_states,
            "proper_selected_states": boundary_states,
            "greedy_shellable_PL_ball_states": shellable_states,
            "greedy_stuck_inconclusive_states": stuck_states,
            "shelling_length_histogram": dict(sorted(shelling_length_histogram.items())),
            "incremental_reuse_states": incremental_reuse_states,
            "greedy_fallback_states": greedy_fallback_states,
            "shelling_search_seconds": round(shelling_search_seconds, 6),
            "slowest_ambient_links": sorted(
                slowest_links, key=lambda item: item["seconds"], reverse=True
            )[:10],
        }

    return {
        "status": "PASS_Q6_SELECTED_4D_5D_LINK_SHELLING_AUDIT",
        "total_distinct_threshold_states": total_states,
        "elapsed_seconds": round(perf_counter() - audit_started, 6),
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
