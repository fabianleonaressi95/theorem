#!/usr/bin/env python3
"""T328: exact graph stratification of the 64 tetrahedral endpoint pairings.

The eight labelled panels are vertices (face, branch). Each of the six
tetrahedron-edge midpoints contributes two DAP vertices, one for each matched
pair of panels. This audit classifies the resulting 8-panel/12-DAP incidence
graphs by connected components and cycle rank, and checks S4 invariance.

It is an incidence-graph certificate, not a rigid-body realization or
endpoint-Jacobian computation.
"""
from __future__ import annotations

import collections
import itertools
import json

VERTICES = tuple(range(4))
FACES = tuple(itertools.combinations(VERTICES, 3))
EDGES = tuple(itertools.combinations(VERTICES, 2))
EDGE_INDEX = {edge: i for i, edge in enumerate(EDGES)}
PERMUTATIONS = tuple(itertools.permutations(VERTICES))


def incident_faces(edge):
    result = [i for i, face in enumerate(FACES) if set(edge) <= set(face)]
    if len(result) != 2:
        raise AssertionError(f"edge {edge} has {len(result)} incident faces")
    return result


def act(mask, permutation):
    """S4 transports the six pairing bits as an edge-colouring of K4."""
    image = 0
    for i, (a, b) in enumerate(EDGES):
        target = tuple(sorted((permutation[a], permutation[b])))
        if (mask >> i) & 1:
            image |= 1 << EDGE_INDEX[target]
    return image


def pairing_edges(mask):
    """Return the 12 panel-to-panel links, each standing for one DAP."""
    links = []
    for edge_index, edge in enumerate(EDGES):
        face_a, face_b = incident_faces(edge)
        bit = (mask >> edge_index) & 1
        branch_pairs = ((0, 1), (1, 0)) if bit == 0 else ((0, 0), (1, 1))
        for branch_a, branch_b in branch_pairs:
            links.append(((face_a, branch_a), (face_b, branch_b)))
    if len(links) != 12:
        raise AssertionError("each of six midpoint locations must contribute two DAP links")
    return links


def graph_report(mask):
    links = pairing_edges(mask)
    panels = tuple((face, branch) for face in range(4) for branch in (0, 1))
    degree = {panel: 0 for panel in panels}
    parent = {panel: panel for panel in panels}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for a, b in links:
        if a == b:
            raise AssertionError("a DAP cannot join a panel to itself")
        degree[a] += 1
        degree[b] += 1
        union(a, b)

    if set(degree.values()) != {3}:
        raise AssertionError(f"every panel must have degree 3, got {degree}")

    components = {}
    for panel in panels:
        components.setdefault(find(panel), []).append(panel)

    component_reports = []
    for members in components.values():
        member_set = set(members)
        component_links = [(a, b) for a, b in links
                           if a in member_set and b in member_set]
        panel_count = len(members)
        dap_count = len(component_links)
        vertex_count = panel_count + dap_count
        edge_count = 2 * dap_count
        cycle_rank = edge_count - vertex_count + 1
        component_reports.append({
            "panel_count": panel_count,
            "dap_count": dap_count,
            "incidence_vertices": vertex_count,
            "incidence_edges": edge_count,
            "cycle_rank": cycle_rank,
        })

    component_reports.sort(key=lambda x: (x["panel_count"], x["dap_count"]))
    return {
        "component_count": len(component_reports),
        "panel_degree_sequence": sorted(degree.values()),
        "components": component_reports,
        "total_cycle_rank": sum(x["cycle_rank"] for x in component_reports),
    }


def classify_s4_orbits():
    unseen = set(range(1 << len(EDGES)))
    records = []
    while unseen:
        representative = min(unseen)
        members = {act(representative, p) for p in PERMUTATIONS}
        if not members <= unseen:
            raise AssertionError("S4 orbit partition overlap")
        unseen.difference_update(members)
        records.append({
            "representative_mask": representative,
            "orbit_size": len(members),
            "connectedness_profile": dict(sorted(collections.Counter(
                graph_report(mask)["component_count"] for mask in members
            ).items())),
        })
    return sorted(records, key=lambda x: (x["orbit_size"], x["representative_mask"]))


def audit():
    reports = [graph_report(mask) for mask in range(64)]
    component_histogram = dict(sorted(collections.Counter(
        report["component_count"] for report in reports
    ).items()))
    component_size_profiles = dict(sorted(collections.Counter(
        tuple((c["panel_count"], c["dap_count"], c["cycle_rank"])
              for c in report["components"])
        for report in reports
    ).items(), key=lambda item: str(item[0])))

    # The graph invariants must be constant on every natural S4 orbit.
    equivariance_checks = 0
    for mask in range(64):
        invariant = graph_report(mask)
        for permutation in PERMUTATIONS:
            if graph_report(act(mask, permutation)) != invariant:
                raise AssertionError("graph structure changed under S4 transport")
            equivariance_checks += 1

    orbits = classify_s4_orbits()
    orbit_histogram = dict(sorted(collections.Counter(
        record["orbit_size"] for record in orbits
    ).items()))
    disconnected_orbit_representatives = [
        record["representative_mask"] for record in orbits
        if record["connectedness_profile"].get("2", 0)
    ]

    expected_profiles = {
        ((4, 6, 3), (4, 6, 3)): 8,
        ((8, 12, 5),): 56,
    }
    normalized_profiles = {
        str(profile): count for profile, count in component_size_profiles.items()
    }
    status = (
        len(reports) == 64
        and component_histogram == {1: 56, 2: 8}
        and len(orbits) == 11
        and orbit_histogram == {1: 2, 3: 2, 4: 2, 6: 2, 12: 3}
        and equivariance_checks == 1536
        and sum(sum(profile.values()) for profile in
                (r["connectedness_profile"] for r in orbits)) == 64
    )
    return {
        "status": "PASS" if status else "FAIL",
        "epistemic_status": "EXACT_COMBINATORIAL",
        "model": "8 labelled panel vertices + 12 DAP vertices; 24 incidence edges",
        "assignment_count": 64,
        "panel_degree": 3,
        "dap_degree": 2,
        "connectedness_histogram": component_histogram,
        "component_profiles": [
            {
                "profile": [list(x) for x in profile],
                "assignment_count": count,
            }
            for profile, count in sorted(component_size_profiles.items(), key=lambda x: str(x[0]))
        ],
        "connected_case": {
            "components": 1,
            "panels": 8,
            "daps": 12,
            "incidence_graph_cycle_rank": 5,
            "assignment_count": 56,
        },
        "disconnected_case": {
            "components": 2,
            "each_component_panels": 4,
            "each_component_daps": 6,
            "each_component_cycle_rank": 3,
            "total_cycle_rank": 6,
            "assignment_count": 8,
        },
        "s4_orbit_count": len(orbits),
        "s4_orbit_size_histogram": orbit_histogram,
        "s4_orbit_connectedness_profiles": orbits,
        "s4_invariance_checks": equivariance_checks,
        "interpretation": (
            "The 64 endpoint pairing assignments split into 56 connected "
            "incidence graphs and 8 disconnected graphs. Each disconnected "
            "case consists of two components with four panels and six DAPs "
            "each. The graph invariants are preserved by the natural S4 action."
        ),
        "scope": (
            "This classifies labelled incidence graphs only. It does not show "
            "that every graph is geometrically realizable, compute any "
            "endpoint Jacobian rank, establish nonlinear integrability, or "
            "prove a finite M_T-to-M_O path."
        ),
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit("T328 endpoint pairing graph audit failed")
