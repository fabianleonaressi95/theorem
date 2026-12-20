#!/usr/bin/env python3
"""Audit canonical cuboctahedron face identities and oriented boundaries."""
from __future__ import annotations
import json
from pathlib import Path
DATA = Path(__file__).resolve().parents[1] / "data" / "cuboctahedron_oriented_incidence.json"

def audit():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    vertices = {v["id"] for v in d["vertices"]}
    edges = {e["id"]: e["vertices"] for e in d["edges"]}
    faces = d["faces"]
    assert len(vertices) == 12 and len(edges) == 24 and len(faces) == 14
    assert sum(f["kind"] == "triangle" for f in faces) == 8
    assert sum(f["kind"] == "square" for f in faces) == 6
    # Check every signed edge agrees with its oriented endpoint pair.
    for f in faces:
        assert len(f["vertices"]) == (3 if f["kind"] == "triangle" else 4)
        for item in f["signed_edges"]:
            a, b = item["from"], item["to"]
            assert a in vertices and b in vertices
            canonical = edges[item["edge"]]
            assert canonical == sorted([a, b])
            assert item["coefficient"] == (1 if a == canonical[0] else -1)
    # Each face boundary is a closed 1-chain: every vertex has zero net boundary.
    for f in faces:
        balance = {v: 0 for v in vertices}
        for item in f["signed_edges"]:
            balance[item["from"]] -= item["coefficient"]
            balance[item["to"]] += item["coefficient"]
        assert all(x == 0 for x in balance.values()), f["id"]
    # Every edge belongs to exactly two faces in this closed polyhedral surface.
    incidence = {e: 0 for e in edges}
    for f in faces:
        for item in f["signed_edges"]:
            incidence[item["edge"]] += 1
    assert set(incidence.values()) == {2}
    assert d["verified_invariants"]["euler_characteristic"] == 2
    assert d["verified_invariants"]["face_edge_incidences"] == 48
    assert d["verified_invariants"]["twice_edges"] == 48
    return {"status":"PASS","vertices":12,"edges":24,"faces":14,
            "triangles":8,"squares":6,"edge_face_degrees":sorted(set(incidence.values())),
            "boundary_squared_zero":True,"euler_characteristic":2,
            "stuart_panel_face_identity":"OPEN"}
if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
