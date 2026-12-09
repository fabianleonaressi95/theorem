"""Exact combinatorial Vesica C6 -> Jitterbug panel-cycle correspondence.

The map is a graph isomorphism onto the induced six-panel subgraph obtained
by deleting one antipodal pair from the panel-contact cube Q3. It is not a
3D frame-field equivalence or a kinematic embedding.
"""
from __future__ import annotations

import json
from itertools import product
from pathlib import Path
import argparse
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.jitterbug_panel_frames import panel_incidence


# Bits are converted to panel signs by 0 -> +1 and 1 -> -1.
# This cyclic order follows the six unit-circle points
# 1, -omega^2, omega, -1, omega^2, -omega.
VESICA_CYCLE = (
    (1, 1, -1),   # 001
    (1, -1, -1),  # 011
    (1, -1, 1),   # 010
    (-1, -1, 1),  # 110
    (-1, 1, 1),   # 100
    (-1, 1, -1),  # 101
)
OMITTED_ANTIPODAL_PAIR = ((1, 1, 1), (-1, -1, -1))

# T143's archived six-state embedding into Q6, indexed by integer vertex labels.
# PR #422's quotient takes the first three bits, i.e. g >> 3.
T143_IMAGE = (3, 5, 9, 4, 2, 14)


def hamming_distance(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    return sum(x != y for x, y in zip(a, b))


def cube_vertices() -> tuple[tuple[int, int, int], ...]:
    return tuple(product((1, -1), repeat=3))


def cube_edges(vertices=None) -> set[tuple[tuple[int, ...], tuple[int, ...]]]:
    vertices = cube_vertices() if vertices is None else tuple(vertices)
    edges = set()
    for i, a in enumerate(vertices):
        for b in vertices[i + 1:]:
            if hamming_distance(a, b) == 1:
                edges.add((a, b))
    return edges


def canonical_edge(a, b):
    return tuple(sorted((tuple(a), tuple(b))))


def actual_panel_contact_edges():
    incidence = panel_incidence()
    contacts = set()
    multiplicities = []
    for panels in incidence["vertex_panels"].values():
        multiplicities.append(len(panels))
        if len(panels) == 2:
            contacts.add(canonical_edge(panels[0], panels[1]))
    return contacts, multiplicities


def sign_to_bit(signs):
    return tuple(0 if x == 1 else 1 for x in signs)


def audit() -> dict:
    vertices = cube_vertices()
    actual_contacts, vertex_panel_multiplicities = actual_panel_contact_edges()
    abstract_q3_edges = {canonical_edge(a, b) for a, b in cube_edges(vertices)}
    actual_graph_is_q3 = actual_contacts == abstract_q3_edges
    omitted = set(OMITTED_ANTIPODAL_PAIR)
    selected = tuple(v for v in vertices if v not in omitted)
    selected_edges = {
        edge for edge in actual_contacts
        if edge[0] in set(selected) and edge[1] in set(selected)
    }
    cycle_edges = {
        canonical_edge(VESICA_CYCLE[i], VESICA_CYCLE[(i + 1) % 6])
        for i in range(6)
    }
    degrees = {v: 0 for v in selected}
    for a, b in selected_edges:
        degrees[a] += 1
        degrees[b] += 1

    # Every antipodal pair in Q3 gives an equivalent six-cycle deletion.
    antipodal_pairs = []
    for v in vertices:
        w = tuple(-x for x in v)
        pair = tuple(sorted((v, w)))
        if pair not in antipodal_pairs:
            antipodal_pairs.append(pair)
    all_four_are_cycles = True
    for pair in antipodal_pairs:
        remaining = [v for v in vertices if v not in set(pair)]
        edges = cube_edges(remaining)
        deg = {v: 0 for v in remaining}
        for a, b in edges:
            deg[a] += 1
            deg[b] += 1
        all_four_are_cycles = all_four_are_cycles and (
            len(edges) == 6 and all(d == 2 for d in deg.values())
        )

    # A graph-preserving section of the C6 panel cycle into Q6 must keep
    # the last-three-bit fibre coordinate constant along every cycle edge.
    fibre = (0, 0, 0)
    q6_section = tuple(sign_to_bit(panel) + fibre for panel in VESICA_CYCLE)
    q6_edge_lift_ok = all(
        sum(a != b for a, b in zip(q6_section[i], q6_section[(i + 1) % 6])) == 1
        for i in range(6)
    )
    q6_base_antipode_ok = all(
        q6_section[(i + 3) % 6] ==
        tuple(1 - b for b in q6_section[i][:3]) + q6_section[i][3:]
        for i in range(6)
    )
    q6_full_complement_ok = all(
        q6_section[(i + 3) % 6] ==
        tuple(1 - b for b in q6_section[i])
        for i in range(6)
    )
    # T143 does not project injectively to the Q3 panel base: its RGS
    # involution g -> g xor 7 changes only the last three (fibre) bits.
    t143_panel_bits = tuple(g >> 3 for g in T143_IMAGE)
    t143_unique_panel_labels = len(set(t143_panel_bits))
    t143_rgs_antitwin_preserves_panel = all(
        ((g ^ 7) >> 3) == (g >> 3) for g in T143_IMAGE
    )
    t143_q6_complement_flips_panel = all(
        ((g ^ 63) >> 3) == ((g >> 3) ^ 7) for g in T143_IMAGE
    )

    # Antipodal involution is preserved by the cyclic correspondence.
    antipodal_ok = all(
        VESICA_CYCLE[(i + 3) % 6] ==
        tuple(-x for x in VESICA_CYCLE[i])
        for i in range(6)
    )

    return {
        "status": "PASS" if (
            len(vertices) == 8
            and len(selected) == 6
            and len(selected_edges) == 6
            and selected_edges == cycle_edges
            and all(d == 2 for d in degrees.values())
            and antipodal_ok
            and len(antipodal_pairs) == 4
            and all_four_are_cycles
            and actual_graph_is_q3
            and len(vertex_panel_multiplicities) == 12
            and all(m == 2 for m in vertex_panel_multiplicities)
            and t143_unique_panel_labels == 2
            and t143_rgs_antitwin_preserves_panel
            and t143_q6_complement_flips_panel
            and q6_edge_lift_ok
            and q6_base_antipode_ok
            and not q6_full_complement_ok
        ) else "FAIL",
        "classification": "EXACT_COMBINATORIAL_GRAPH_ISOMORPHISM",
        "Q6_section_lift": {
            "constant_fibre_section_is_edge_preserving": q6_edge_lift_ok,
            "base_antipode_xor_56_intertwined": q6_base_antipode_ok,
            "full_complement_xor_63_intertwined": q6_full_complement_ok,
            "interpretation": "An edge-preserving section over connected C6 has constant fibre bits; it intertwines base antipodality, not the full Q6 complement. No such section can be full-complement equivariant.",
        },
        "T143_to_Q3_quotient": {
            "T143_Q6_vertex_labels": list(T143_IMAGE),
            "projected_first_three_bits": [format(x, "03b") for x in t143_panel_bits],
            "distinct_panel_labels": t143_unique_panel_labels,
            "RGS_involution_xor_7_preserves_panel_fibre": t143_rgs_antitwin_preserves_panel,
            "Q6_complement_xor_63_flips_panel_label": t143_q6_complement_flips_panel,
            "interpretation": "T143 is not a six-panel embedding under the PR422 quotient; its archive-documented xor-7 AntiTwin acts within fibres.",
        },
        "actual_panel_incidence": {
            "panel_contact_graph_is_Q3": actual_graph_is_q3,
            "panel_contact_edges": len(actual_contacts),
            "vertex_panel_multiplicities": sorted(vertex_panel_multiplicities),
        },
        "vesica_cyclic_order": [
            "1", "-omega^2", "omega", "-1", "omega^2", "-omega"
        ],
        "panel_cycle": [list(v) for v in VESICA_CYCLE],
        "omitted_antipodal_panels": [list(v) for v in OMITTED_ANTIPODAL_PAIR],
        "counts": {
            "Q3_panel_vertices": len(vertices),
            "selected_panels": len(selected),
            "induced_edges": len(selected_edges),
            "contacts_to_omitted_panels": len(actual_contacts) - len(selected_edges),
            "selected_panel_degrees": sorted(degrees.values()),
            "antipodal_pairs_in_Q3": len(antipodal_pairs),
            "antipodal_pair_deletions_yielding_C6": 4 if all_four_are_cycles else 0,
        },
        "checks": {
            "actual_panel_contact_graph_is_Q3": actual_graph_is_q3,
            "induced_edges_equal_cycle_edges": selected_edges == cycle_edges,
            "all_selected_degrees_two": all(d == 2 for d in degrees.values()),
            "antipodal_involution_intertwined": antipodal_ok,
            "all_antipodal_pair_deletions_are_C6": all_four_are_cycles,
        },
        "limitations": [
            "No bijection from six Vesica states to all eight panels is claimed.",
            "The chosen omitted antipodal pair is a coordinate convention, not a phase-selected physical result.",
            "The two omitted panels remain connected to the selected six by six additional panel-contact joints; they are not discarded from the mechanism.",
            "No equality of 3D panel frames, shared-joint transports, or Gray-path dynamics is proved.",
            "The map does not construct the Q6/64-TG geometric immersion.",
            "The existing T143 RGS embedding projects to only two Q3 panel labels; it is not the new six-panel cycle map.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if result["status"] != "PASS":
        raise SystemExit("Vesica/Jitterbug panel-cycle audit failed")


if __name__ == "__main__":
    main()
