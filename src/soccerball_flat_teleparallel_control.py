"""Flat pure-gauge dual connection and Burgers-vector null control.

This is deliberately a *control*, not a claim that the soccer-ball Regge
curvature has been converted into teleparallel torsion. A global ambient
orthonormal frame is assigned to each polygonal face. Link transports are
frame transitions, hence pure gauge and flat. Face-centroid edge coframes
are developed around each dual vertex loop; their Burgers closure telescopes
to zero. This demonstrates that flatness alone does not encode the Regge
defect as torsion: a nontrivial affine/development prescription is still
needed.
"""
from __future__ import annotations

import numpy as np

from src.soccerball_q6_so3_holonomy import (
    _face_normal,
    _ordered_incident_faces,
)
from src.truncated_icosahedron_curvature import (
    _planar_faces,
    truncated_icosahedron_vertices,
)


def _unit(v):
    v = np.asarray(v, dtype=float)
    norm = float(np.linalg.norm(v))
    if norm <= 1e-14:
        raise ValueError("cannot normalize a zero vector")
    return v / norm


def _face_frame(vertices, face):
    """Return Q_f in SO(3), with columns (tangent_1,tangent_2,outward normal)."""
    normal = _face_normal(vertices, face)
    points = vertices[list(face)]
    candidate = points[0] - points.mean(axis=0)
    tangent_1 = _unit(candidate - np.dot(candidate, normal) * normal)
    tangent_2 = _unit(np.cross(normal, tangent_1))
    frame = np.column_stack((tangent_1, tangent_2, normal))
    if np.linalg.det(frame) < 0:
        raise AssertionError("face frame must be positively oriented")
    return frame


def soccerball_flat_ambient_dual_control_report():
    """Audit pure-gauge flatness and zero centroid-coframe Burgers closure."""
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)
    frames = [_face_frame(vertices, face) for face in faces]
    centroids = [vertices[list(face)].mean(axis=0) for face in faces]

    incident_faces = [[] for _ in vertices]
    edge_faces = {}
    for face_id, face in enumerate(faces):
        for vertex_id in face:
            incident_faces[vertex_id].append(face_id)
        for k, a in enumerate(face):
            b = face[(k + 1) % len(face)]
            edge_faces.setdefault(tuple(sorted((int(a), int(b)))), []).append(face_id)

    links = []
    for edge, adjacent in sorted(edge_faces.items()):
        if len(adjacent) != 2:
            raise AssertionError("closed polyhedral edge must have two incident faces")
        f, g = sorted(adjacent)
        # Coordinates of a vector in frame f -> coordinates in frame g.
        U_g_from_f = frames[g].T @ frames[f]
        links.append({
            "primal_edge": list(edge),
            "face_from": int(f),
            "face_to": int(g),
            "transport": U_g_from_f.tolist(),
            "orthogonality_error": float(np.linalg.norm(
                U_g_from_f.T @ U_g_from_f - np.eye(3)
            )),
            "determinant": float(np.linalg.det(U_g_from_f)),
        })

    loop_records = []
    max_holonomy_error = 0.0
    max_burgers_norm = 0.0
    for vertex_id, incident in enumerate(incident_faces):
        if len(incident) != 3:
            raise AssertionError("truncated icosahedron must be trivalent")
        cycle = _ordered_incident_faces(vertices[vertex_id], incident,
                                         [_face_normal(vertices, f) for f in faces])
        base = cycle[0]
        holonomy = np.eye(3)
        developed_sum = np.zeros(3)
        for k, f in enumerate(cycle):
            g = cycle[(k + 1) % len(cycle)]
            U_g_from_f = frames[g].T @ frames[f]
            holonomy = U_g_from_f @ holonomy
            # Edge coframe in frame f, transported back to the base frame.
            edge_coframe_f = frames[f].T @ (centroids[g] - centroids[f])
            to_base = frames[base].T @ frames[f]
            developed_sum += to_base @ edge_coframe_f
        holonomy_error = float(np.linalg.norm(holonomy - np.eye(3)))
        burgers_norm = float(np.linalg.norm(developed_sum))
        max_holonomy_error = max(max_holonomy_error, holonomy_error)
        max_burgers_norm = max(max_burgers_norm, burgers_norm)
        loop_records.append({
            "vertex_id": int(vertex_id),
            "dual_face_cycle": [int(x) for x in cycle],
            "flat_holonomy_frobenius_error": holonomy_error,
            "centroid_coframe_burgers_vector_in_base_frame": developed_sum.tolist(),
            "centroid_coframe_burgers_norm": burgers_norm,
        })

    return {
        "status": "NUMERIC_PURE_GAUGE_FLATNESS_AND_ZERO_BURGERS_CONTROL",
        "source_vertices": int(len(vertices)),
        "source_edges": int(len(edge_faces)),
        "source_faces": int(len(faces)),
        "dual_links": links,
        "dual_vertex_loops": loop_records,
        "max_link_orthogonality_error": max(
            x["orthogonality_error"] for x in links
        ),
        "min_link_determinant": min(x["determinant"] for x in links),
        "max_link_determinant": max(x["determinant"] for x in links),
        "max_dual_loop_holonomy_frobenius_error": max_holonomy_error,
        "max_centroid_coframe_burgers_norm": max_burgers_norm,
        "regge_local_defect_radians": float(np.pi / 15.0),
        "flat_connection_is_pure_gauge": True,
        "centroid_coframe_burgers_is_zero_control": True,
        "teleparallel_torsion_recovered": False,
        "epistemic_limits": [
            "The flatness identity follows exactly by telescoping the face-frame transitions Q_g^T Q_f around every closed dual loop.",
            "The numerical matrices and Burgers closure residuals are floating-point diagnostics.",
            "The centroid coframe is an exact ambient positional difference; its loop sum telescopes and therefore cannot encode the nonzero Regge defect as Burgers torsion.",
            "This is a null control, not a discrete teleparallel gravity model and not a torsion reconstruction.",
            "A nontrivial affine development or discrete Cartan coframe prescription, compatible with the same metric and with the chosen topology, remains OPEN.",
            "No Q6 ambient connection or Weitzenboeck operator comparison is claimed."
        ],
    }
