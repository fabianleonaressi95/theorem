#!/usr/bin/env python3
"""Greedy shelling certificates for selected Q6 3-dimensional links.

Each selected link is a pure tetrahedron complex already recognized as a
PL 3-manifold with boundary by the all-face link gates. This audit attempts
to construct an explicit shelling order. A candidate tetrahedron may be
added only when its intersection with the preceding union is exactly a
nonempty proper union of its triangular facets (hence a PL 2-disk).

A successful order is a finite, checkable shelling certificate. A stuck
greedy run is inconclusive: it does not prove non-shellability, because a
different choice order might work. Closed states are separately checked
to equal the complete ambient 3-sphere link.
"""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_selected_3d_link_global_diagnostic import (
    build_selected_3links, boundary_data,
)


def all_faces(tetra):
    out = set()
    for size in (1, 2, 3):
        for face in combinations(tetra, size):
            out.add(tuple(sorted(face)))
    return out


def shelling_order(selected):
    """Return a deterministic shelling order, or None if greedy gets stuck."""
    selected = set(selected)
    if not selected:
        return ()

    triangles_to_tetra = defaultdict(list)
    tetra_triangles = {}
    tetra_faces = {}
    for tetra in selected:
        triangles = tuple(tuple(sorted(face)) for face in combinations(tetra, 3))
        tetra_triangles[tetra] = triangles
        tetra_faces[tetra] = all_faces(tetra)
        for tri in triangles:
            triangles_to_tetra[tri].append(tetra)

    first = min(selected)
    order = [first]
    added = {first}
    previous_faces = set(tetra_faces[first])
    frontier = set()
    for tri in tetra_triangles[first]:
        frontier.update(triangles_to_tetra[tri])
    frontier.discard(first)

    while len(added) < len(selected):
        chosen = None
        for candidate in sorted(frontier - added):
            shared = [
                tri for tri in tetra_triangles[candidate]
                if tri in previous_faces
            ]
            if not (1 <= len(shared) <= 3):
                continue
            expected = set()
            for tri in shared:
                expected.update(all_faces(tri + ()))
            actual = tetra_faces[candidate] & previous_faces
            if actual == expected:
                chosen = candidate
                break
        if chosen is None:
            return None

        order.append(chosen)
        added.add(chosen)
        previous_faces.update(tetra_faces[chosen])
        for tri in tetra_triangles[chosen]:
            frontier.update(triangles_to_tetra[tri])
        frontier.discard(chosen)

    return tuple(order)


def audit_shellability():
    links = build_selected_3links()
    ambient_tetra_count = {
        tau: len(labelled) for tau, labelled in links.items()
    }
    states = 0
    boundary_states = 0
    closed_states = 0
    shellable_boundary_states = 0
    stuck_histogram = Counter()
    shelling_length_histogram = Counter()
    boundary_chi_histogram = Counter()
    boundary_component_histogram = Counter()
    closed_equals_full = 0
    maximum_shelling_length = 0

    for tau, labelled_tetrahedra in links.items():
        labels = sorted({label for _, label in labelled_tetrahedra})
        cuts = [label + 1 for label in labels if label < 303]
        full = {tetra for tetra, _ in labelled_tetrahedra}
        for cut in cuts:
            states += 1
            selected = {
                tetra for tetra, label in labelled_tetrahedra if label < cut
            }
            if not selected:
                continue
            bdry = boundary_data(selected)
            if bdry["boundary_triangles"] == 0:
                closed_states += 1
                if selected == full:
                    closed_equals_full += 1
                else:
                    raise AssertionError(
                        ("closed selected subset is not the full ambient link",
                         tau, cut, len(selected), len(full))
                    )
                continue

            boundary_states += 1
            boundary_chi_histogram[
                bdry["boundary_euler_characteristic"]
            ] += 1
            boundary_component_histogram[
                bdry["boundary_triangle_components"]
            ] += 1
            order = shelling_order(selected)
            if order is None:
                stuck_histogram[len(selected)] += 1
            else:
                shellable_boundary_states += 1
                shelling_length_histogram[len(order)] += 1
                maximum_shelling_length = max(maximum_shelling_length, len(order))

    assert states == 192286
    assert closed_states == 54832
    assert boundary_states == 137454
    return {
        "status": "PASS_Q6_SELECTED_3D_LINK_SHELLING_AUDIT",
        "ambient_2_faces": len(links),
        "distinct_threshold_states": states,
        "closed_states": closed_states,
        "closed_states_equal_full_ambient_link": closed_equals_full,
        "boundary_states": boundary_states,
        "boundary_euler_characteristic_histogram": dict(
            sorted(boundary_chi_histogram.items())
        ),
        "boundary_component_histogram": dict(
            sorted(boundary_component_histogram.items())
        ),
        "greedy_shellable_boundary_states": shellable_boundary_states,
        "greedy_stuck_boundary_states": boundary_states - shellable_boundary_states,
        "greedy_stuck_selected_tetrahedra_histogram": dict(
            sorted(stuck_histogram.items())
        ),
        "shelling_length_histogram": dict(sorted(shelling_length_histogram.items())),
        "maximum_shelling_length": maximum_shelling_length,
        "scope": (
            "For every successful state the returned deterministic order is "
            "a shelling: each new tetrahedron meets the preceding complex in "
            "exactly a nonempty proper union of its triangular facets, a PL "
            "2-disk. Such a certificate proves that state is a PL 3-ball. "
            "A greedy-stuck state is inconclusive, not a proof of "
            "non-shellability. Closed states are checked to be the full "
            "ambient link, hence the PL 3-sphere."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_shellability(), indent=2))
    print("Q6 SELECTED 3D LINK SHELLING AUDIT: PASS")
