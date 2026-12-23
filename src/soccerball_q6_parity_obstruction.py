"""Exact parity obstruction to an edge-preserving soccer-ball -> Q6 map.

The truncated-icosahedron 1-skeleton contains pentagonal 5-cycles. The Q6
hypercube graph is bipartite under binary-weight parity and therefore has no
odd closed walks. Consequently no graph homomorphism can send every source
edge to a single Q6 edge while preserving all pentagon boundary steps.
"""
from __future__ import annotations

from collections import Counter
from src.truncated_icosahedron_curvature import (
    _planar_faces,
    truncated_icosahedron_vertices,
)


def soccerball_q6_parity_obstruction_report() -> dict:
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)
    face_lengths = Counter(len(face) for face in faces)

    # Q6 bipartition certificate: color q by parity of its six-bit Hamming weight.
    q6_colors = {
        q: sum((q >> axis) & 1 for axis in range(6)) % 2
        for q in range(64)
    }
    q6_edges = [
        (q, q ^ (1 << axis))
        for q in range(64)
        for axis in range(6)
        if q < (q ^ (1 << axis))
    ]
    q6_bipartite_certificate = all(
        q6_colors[a] != q6_colors[b] for a, b in q6_edges
    )

    odd_source_face_lengths = sorted(k for k, count in face_lengths.items()
                                     if k % 2 and count)
    odd_closed_walk_forbidden = bool(q6_bipartite_certificate)
    direct_edge_preserving_map_exists = not (
        odd_source_face_lengths and odd_closed_walk_forbidden
    )

    # Subdividing each source edge once doubles every face-boundary length.
    subdivided_face_lengths = {
        str(k): 2 * k for k in sorted(face_lengths)
    }
    return {
        "status": "EXACT_COMBINATORIAL_OBSTRUCTION",
        "source_vertices": int(len(vertices)),
        "source_faces": int(len(faces)),
        "source_face_length_histogram": {
            str(k): int(v) for k, v in sorted(face_lengths.items())
        },
        "source_odd_face_lengths": odd_source_face_lengths,
        "target": "Q6 hypercube graph",
        "target_vertices": 64,
        "target_edges": 192,
        "target_bipartition": "parity of six-bit Hamming weight",
        "target_bipartition_class_sizes": [
            sum(color == 0 for color in q6_colors.values()),
            sum(color == 1 for color in q6_colors.values()),
        ],
        "target_bipartite_certificate_valid": bool(q6_bipartite_certificate),
        "target_has_odd_closed_walks": False,
        "edge_preserving_graph_homomorphism_exists": bool(
            direct_edge_preserving_map_exists
        ),
        "obstruction": (
            "A source pentagon is a closed walk of odd length 5. An edge-preserving "
            "graph homomorphism would map it to an odd closed walk in Q6, impossible "
            "because Q6 is bipartite."
        ),
        "uniform_one_subdivision_face_lengths": subdivided_face_lengths,
        "one_subdivision_removes_this_parity_obstruction": True,
        "one_subdivision_suffices_for_embedding": False,
        "interpretation": [
            "The 12 pentagonal faces rule out a direct edge-to-edge graph map into Q6.",
            "Routing source edges by multi-edge paths, as in the previous audit, avoids the obstruction but is not an edge-preserving graph homomorphism.",
            "Subdividing every source edge once makes all pentagon and hexagon boundary lengths even, removing this particular parity obstruction only.",
            "No cellular embedding, metric compatibility, or connection pullback follows from parity correction.",
        ],
        "epistemic_limits": [
            "The nonexistence result is an EXACT_CERTIFICATE for edge-preserving graph homomorphisms into Q6.",
            "It does not rule out graph maps that replace source edges by paths.",
            "It does not rule out a cellular map after subdivision or a higher-dimensional immersion.",
            "Curvature comparison between Regge SO(2) and Q6 SO(3) remains OPEN.",
        ],
    }
