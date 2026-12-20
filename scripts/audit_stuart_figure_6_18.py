#!/usr/bin/env python3
"""Audit the source-grounded stage inventories transcribed for Figure 6-18.

The audit checks standard combinatorial invariants of the named solids.
It deliberately does not invent face-boundary lists or transition matrices.
"""
from __future__ import annotations

import json
from pathlib import Path

DATA = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "stuart_figure_6_18_stage_inventory.json"
)


def load_data():
    return json.loads(DATA.read_text(encoding="utf-8"))


def audit():
    payload = load_data()
    stages = payload["stages"]
    assert [s["id"] for s in stages] == [
        "octahedron", "icosahedron", "cuboctahedron", "cube"
    ]

    checked = []
    for stage in stages:
        v, e, f = stage["vertices"], stage["edges"], stage["faces"]
        face_sizes = {int(k): n for k, n in stage["face_size_counts"].items()}
        assert sum(face_sizes.values()) == f, stage["id"]
        assert sum(k * n for k, n in face_sizes.items()) == 2 * e, stage["id"]
        assert v - e + f == 2, stage["id"]
        assert 2 * e % v == 0, stage["id"]
        assert 2 * e // v == stage["vertex_degree"], stage["id"]
        checked.append({
            "id": stage["id"],
            "f_vector": [v, e, f],
            "euler_characteristic": v - e + f,
            "face_edge_incidences": sum(k * n for k, n in face_sizes.items()),
            "twice_edges": 2 * e,
            "average_vertex_degree": 2 * e / v,
        })

    events = payload["figure_phase_events"]
    assert [event["panel"] for event in events] == ["a", "d", "e", "g", "h", "l"]
    assert events[1]["solid"] == "icosahedron"
    assert events[1]["source_status"] == "PROSE_IDENTIFIES_AS_3_5"
    assert events[3]["face_event"]["count"] == 8
    assert events[4]["face_event"]["count"] == 6
    assert payload["transition_model"]["ordinary_chain_map_claimed"] is False

    transitions = payload["reported_transitions"]
    assert [(t["from"], t["to"]) for t in transitions] == [
        ("octahedron", "icosahedron"),
        ("icosahedron", "cuboctahedron"),
        ("cuboctahedron", "cube"),
    ]
    assert all(t["status"] == "SOURCE_REPORTED" for t in transitions)

    return {
        "status": "PASS",
        "epistemic_status": payload["epistemic_status"],
        "stage_count": len(checked),
        "transition_count": len(transitions),
        "figure_panel_event_count": len(events),
        "incidence_surgery_model": payload["transition_model"]["type"],
        "stages": checked,
        "transition_matrices_constructed": False,
        "reason": "The source does not supply explicit cell correspondences or boundary lists.",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
