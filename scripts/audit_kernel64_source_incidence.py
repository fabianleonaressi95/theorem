#!/usr/bin/env python3
"""Source-first validator for a proposed kernel-64 aggregate incidence dataset.

This tool validates supplied source data. It never constructs missing source
incidences from Q6, and it does not infer a cubical structure from |V|=64.
"""
from __future__ import annotations

import argparse
import json
from collections import deque
from pathlib import Path


def audit(data: dict) -> dict:
    errors: list[str] = []
    provenance = data.get("provenance")
    if not isinstance(provenance, dict):
        errors.append("missing provenance object")
        provenance = {}
    for key in ("document", "version", "extraction_method"):
        if not isinstance(provenance.get(key), str) or not provenance[key].strip():
            errors.append(f"missing provenance.{key}")

    vertices = data.get("vertices")
    if not isinstance(vertices, list):
        vertices = []
        errors.append("vertices must be a list")
    ids = []
    for item in vertices:
        if isinstance(item, str):
            ids.append(item)
        elif isinstance(item, dict) and isinstance(item.get("id"), str):
            ids.append(item["id"])
        else:
            errors.append(f"invalid vertex record: {item!r}")
    if len(ids) != len(set(ids)):
        errors.append("vertex identifiers are not unique")
    if len(set(ids)) != 64:
        errors.append(f"kernel-64 input must contain exactly 64 unique vertices; found {len(set(ids))}")
    vertex_set = set(ids)

    raw_edges = data.get("edges")
    if not isinstance(raw_edges, list):
        raw_edges = []
        errors.append("edges must be a list")
    edges: set[tuple[str, str]] = set()
    adjacency = {v: set() for v in vertex_set}
    for item in raw_edges:
        if not (isinstance(item, list) and len(item) == 2
                and all(isinstance(x, str) for x in item)):
            errors.append(f"invalid edge record: {item!r}")
            continue
        a, b = item
        if a not in vertex_set or b not in vertex_set:
            errors.append(f"edge references unknown vertex: {item!r}")
            continue
        if a == b:
            errors.append(f"loop edge: {item!r}")
            continue
        e = tuple(sorted((a, b)))
        if e in edges:
            errors.append(f"duplicate undirected edge: {item!r}")
            continue
        edges.add(e)
        adjacency[a].add(b)
        adjacency[b].add(a)

    # Connected components.
    unseen = set(vertex_set)
    components = []
    while unseen:
        root = min(unseen)
        seen = {root}
        queue = deque([root])
        unseen.remove(root)
        while queue:
            u = queue.popleft()
            for v in adjacency[u]:
                if v in unseen:
                    unseen.remove(v)
                    seen.add(v)
                    queue.append(v)
        components.append(len(seen))

    # Bipartite test and a canonical two-colouring when it exists.
    colour: dict[str, int] = {}
    bipartite = True
    for root in sorted(vertex_set):
        if root in colour:
            continue
        colour[root] = 0
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in adjacency[u]:
                if v not in colour:
                    colour[v] = 1 - colour[u]
                    queue.append(v)
                elif colour[v] == colour[u]:
                    bipartite = False

    # Source faces are supplied as cyclically ordered vertex IDs.
    raw_faces = data.get("square_faces")
    if "square_faces" not in data:
        errors.append("missing square_faces field: absence is not an explicit empty incidence set")
        raw_faces = []
    elif not isinstance(raw_faces, list):
        errors.append("square_faces must be a list (use [] only when the source explicitly states there are no square faces)")
        raw_faces = []
    face_keys = set()
    edge_face_incidence = {e: 0 for e in edges}
    for i, face in enumerate(raw_faces):
        if not (isinstance(face, list) and len(face) == 4
                and all(isinstance(v, str) for v in face)):
            errors.append(f"square_faces[{i}] must be a 4-vertex cyclic list")
            continue
        if len(set(face)) != 4:
            errors.append(f"square_faces[{i}] repeats a vertex")
            continue
        if any(v not in vertex_set for v in face):
            errors.append(f"square_faces[{i}] references unknown vertex")
            continue
        cyc = [tuple(sorted((face[j], face[(j + 1) % 4]))) for j in range(4)]
        missing = [e for e in cyc if e not in edges]
        if missing:
            errors.append(f"square_faces[{i}] uses non-edges: {missing!r}")
            continue
        # A square is unoriented for duplicate detection; rotations/reversal
        # have the same canonical edge set.
        key = tuple(sorted(cyc))
        if key in face_keys:
            errors.append(f"duplicate square face at index {i}")
            continue
        face_keys.add(key)
        for e in cyc:
            edge_face_incidence[e] += 1

    n, m = len(vertex_set), len(edges)
    degree_sequence = sorted(len(adjacency[v]) for v in vertex_set)
    report = {
        "status": ("EXACT_CERTIFICATE" if not errors else
                   "INCOMPLETE_SOURCE_DATA" if errors == ["missing square_faces field: absence is not an explicit empty incidence set"] else
                   "INVALID_INPUT"),
        "scope": "only the source records supplied to this validator",
        "provenance": provenance,
        "counts": {"vertices": n, "edges": m, "square_faces": len(face_keys) if "square_faces" in data else None},
        "graph": {
            "connected_components": sorted(components, reverse=True),
            "degree_sequence": degree_sequence,
            "degree_set": sorted(set(degree_sequence)),
            "bipartite": bipartite,
            "cycle_rank": m - n + len(components),
        },
        "square_incidence": {
            "edge_face_incidence_histogram": {
                str(k): list(edge_face_incidence.values()).count(k)
                for k in sorted(set(edge_face_incidence.values()))
            },
            "all_faces_are_four_cycles_in_graph": (
                None if "square_faces" not in data else not any(
                    "square_faces[" in e for e in errors
                )
            ),
        },
        "errors": errors,
        "q6_target_counts_match": (
            None if "square_faces" not in data else
            n == 64 and m == 192 and len(face_keys) == 240
        ),
        "warning": (
            "Matching Q6 counts is necessary only for this coarse comparison; "
            "it is not a graph/cell-complex isomorphism certificate or a "
            "geometric/physical equivalence proof."
        ),
    }
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    report = audit(data)
    rendered = json.dumps(report, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if report["status"] == "EXACT_CERTIFICATE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
