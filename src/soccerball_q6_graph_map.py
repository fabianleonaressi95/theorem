"""Exploratory graph-level map from the soccer-ball mesh to Q6.

This supplies a reproducible vertex injection and shortest-path routing of
mesh edges into the Q6 hypercube graph. It is deliberately NOT called a
cellular embedding: face boundaries become closed walks, and collisions/
edge congestion are reported. No connection is pulled back here.
"""
from __future__ import annotations

from collections import Counter
import numpy as np

from src.truncated_icosahedron_curvature import (
    _planar_faces,
    truncated_icosahedron_vertices,
)


def _q6_shortest_path(source: int, target: int) -> list[int]:
    """Deterministic shortest path in Q6: flip differing bits in axis order."""
    current = int(source)
    path = [current]
    difference = current ^ int(target)
    for axis in range(6):
        if difference & (1 << axis):
            current ^= 1 << axis
            path.append(current)
    if current != target:
        raise AssertionError("path construction did not reach target")
    return path


def soccerball_to_q6_graph_map_report() -> dict:
    """Map 60 mesh vertices injectively to Q6 states and route all mesh edges."""
    xyz = truncated_icosahedron_vertices()
    faces = _planar_faces(xyz)

    # Stable but intentionally arbitrary vertex labeling: mesh index i -> Q6 state i.
    vertex_map = {i: i for i in range(len(xyz))}
    mesh_edges = set()
    for face in faces:
        for k, a in enumerate(face):
            b = face[(k + 1) % len(face)]
            mesh_edges.add(tuple(sorted((int(a), int(b)))))

    routed_edges = {}
    q6_edge_load = Counter()
    path_lengths = []
    for a, b in sorted(mesh_edges):
        route = _q6_shortest_path(vertex_map[a], vertex_map[b])
        routed_edges[(a, b)] = route
        path_lengths.append(len(route) - 1)
        for u, v in zip(route, route[1:]):
            q6_edge_load[tuple(sorted((u, v)))] += 1

    face_walk_lengths = []
    face_walk_closed = []
    for face in faces:
        walk = []
        for k, a in enumerate(face):
            b = face[(k + 1) % len(face)]
            key = tuple(sorted((int(a), int(b))))
            route = routed_edges[key]
            if a > b:
                route = list(reversed(route))
            if walk:
                if walk[-1] != route[0]:
                    raise AssertionError("routed face boundary is discontinuous")
                walk.extend(route[1:])
            else:
                walk.extend(route)
        face_walk_lengths.append(len(walk) - 1)
        face_walk_closed.append(walk[0] == walk[-1])

    lengths = np.asarray(path_lengths, dtype=int)
    loads = np.asarray(list(q6_edge_load.values()), dtype=int)
    return {
        "status": "NUMERIC_EXPLORATORY_GRAPH_MAP",
        "source_complex": "truncated icosahedron 1-skeleton",
        "target_complex": "Q6 hypercube 1-skeleton",
        "source_vertex_count": int(len(xyz)),
        "target_vertex_count": 64,
        "mapped_vertex_count": int(len(set(vertex_map.values()))),
        "unused_q6_states": sorted(set(range(64)) - set(vertex_map.values())),
        "source_edge_count": int(len(mesh_edges)),
        "source_face_count": int(len(faces)),
        "vertex_map_rule": "mesh vertex index i maps to integer Q6 state i, 0 <= i < 60",
        "edge_routing_rule": "flip differing Q6 bits in ascending coordinate order",
        "edge_path_length_histogram": {
            str(k): int(v) for k, v in sorted(Counter(map(int, lengths)).items())
        },
        "edge_path_length_min_max": [int(lengths.min()), int(lengths.max())],
        "edge_path_length_mean": float(lengths.mean()),
        "distinct_q6_edges_used": int(len(q6_edge_load)),
        "q6_edge_max_congestion": int(loads.max()),
        "q6_edges_with_multiple_source_edge_uses": int(np.count_nonzero(loads > 1)),
        "face_boundary_walk_count": int(len(face_walk_lengths)),
        "all_face_boundary_walks_closed": bool(all(face_walk_closed)),
        "face_boundary_walk_length_min_max": [
            int(min(face_walk_lengths)), int(max(face_walk_lengths))
        ],
        "is_cellular_embedding": False,
        "connection_pullback_defined": False,
        "interpretation": [
            "This is a deterministic graph map: each soccer-ball vertex is assigned a distinct Q6 vertex and each mesh edge is routed along a shortest Q6 path.",
            "The 32 polygon boundaries map to closed Q6 walks, but paths may overlap and no disjoint face filling is provided.",
            "The labeling is a reproducible baseline, not a canonical geometric map; changing the vertex permutation changes the routing statistics.",
            "No SO(2) to SO(3) representation, connection pullback, or equality of curvature operators is established.",
        ],
        "next_mathematical_obligation": "Construct a geometrically motivated cellular map/immersion and a compatible bundle map before comparing Regge holonomy with Q6 plaquette curvature.",
    }
