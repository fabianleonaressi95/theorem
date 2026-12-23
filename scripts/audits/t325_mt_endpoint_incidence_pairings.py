#!/usr/bin/env python3
"""T325: exact endpoint incidence and DAP-pairing audit for Stachel M_T.

At lambda=1/2 the two complementary edge fractions coincide. The audit
keeps all eight panel labels and records the four incidences at each of the
six tetrahedron-edge midpoints. It enumerates the two possible bijective
pairings of the two duplicate panels on opposite faces, independently on
each edge. This is a combinatorial endpoint audit, not a Jacobian-rank or
finite-motion proof.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_stachel_mt_reconstruction import (
    oriented_faces, tetrahedron,
)


def audit():
    vertices = tetrahedron()
    faces = oriented_faces(vertices)
    incidences = {}
    for face_index, face in enumerate(faces):
        for branch in (0, 1):
            # At lambda=1/2 both complementary fractions are exactly 1/2.
            for k in range(3):
                edge = tuple(sorted((face[k], face[(k + 1) % 3])))
                incidences.setdefault(edge, []).append({
                    "panel": f"F{face_index}_B{branch}",
                    "face_index": face_index,
                    "branch": branch,
                    "local_vertex": k,
                })

    if len(incidences) != 6:
        raise AssertionError(f"expected six tetrahedron edges, got {len(incidences)}")
    for edge, records in incidences.items():
        if len(records) != 4:
            raise AssertionError(f"edge {edge}: expected four endpoint incidences")
        if len({r["face_index"] for r in records}) != 2:
            raise AssertionError(f"edge {edge}: incidences do not come from two faces")
        if {r["branch"] for r in records} != {0, 1}:
            raise AssertionError(f"edge {edge}: missing duplicate panel labels")

    edge_reports = []
    per_edge_choices = {}
    for edge, records in sorted(incidences.items()):
        by_face = {}
        for record in records:
            by_face.setdefault(record["face_index"], {})[record["branch"]] = record["panel"]
        face_ids = sorted(by_face)
        a, b = face_ids
        # The interior M_T continuation pairs complementary branches across
        # the two oppositely oriented face cycles.
        continuation = [
            [by_face[a][0], by_face[b][1]],
            [by_face[a][1], by_face[b][0]],
        ]
        alternative = [
            [by_face[a][0], by_face[b][0]],
            [by_face[a][1], by_face[b][1]],
        ]
        per_edge_choices[edge] = {
            "continuation": continuation,
            "alternative": alternative,
        }
        edge_reports.append({
            "tetrahedron_edge": list(edge),
            "endpoint_point": "edge midpoint",
            "panel_vertex_incidence_multiplicity": 4,
            "incident_panels": sorted(r["panel"] for r in records),
            "continuation_pairing": continuation,
            "alternative_pairing": alternative,
            "pairings_are_distinct": continuation != alternative,
        })

    # Every edge independently admits two perfect matchings between the
    # two duplicate panels on either side: 2^6 global endpoint assignments.
    global_pairing_count = 2 ** len(incidences)
    report = {
        "status": "PASS",
        "epistemic_label": "EXACT_COMBINATORIAL",
        "endpoint": "lambda=1/2",
        "tetrahedron_edges": len(incidences),
        "panel_count_with_labels_retained": 8,
        "panel_vertex_incidences": sum(map(len, incidences.values())),
        "distinct_endpoint_points": len(incidences),
        "incidence_multiplicity_at_each_point": 4,
        "dap_pairings_per_edge": 2,
        "independent_global_pairing_assignments": global_pairing_count,
        "edge_data": edge_reports,
        "interpretation": (
            "The endpoint is not a simple labelled limit of twelve isolated DAP "
            "points: each of the six edge midpoints carries four panel incidences. "
            "The interior M_T labelling selects one of two pairings at each midpoint, "
            "but endpoint coincidence alone does not select it. There are 64 global "
            "pairing assignments if the six local choices are independent."
        ),
        "scope": (
            "Exact incidence and matching count only. No endpoint Jacobian rank, "
            "nonlinear integrability, or finite M_T-to-M_O continuation is proved."
        ),
    }
    return report


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit(1)
