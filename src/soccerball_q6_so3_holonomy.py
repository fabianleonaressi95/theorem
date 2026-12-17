"""Lift intrinsic soccer-ball Regge holonomy to an SO(3) face-dual connection.

For adjacent face normals n_f,n_g, use the unique shortest SO(3) rotation
taking n_f to n_g. Around a primal vertex, the ordered product along the
three incident face transitions is the spherical-normal holonomy. Its
rotation angle is the spherical excess, equal to the intrinsic Regge angle
defect. This is a surface/dual-graph connection; it is not yet an ambient
Q6 connection.
"""
from __future__ import annotations

import numpy as np

from src.truncated_icosahedron_curvature import (
    _planar_faces,
    truncated_icosahedron_vertices,
)


def _unit(v):
    v = np.asarray(v, dtype=float)
    n = np.linalg.norm(v)
    if n <= 1e-14:
        raise ValueError("cannot normalize zero vector")
    return v / n


def _face_normal(vertices, face):
    points = vertices[list(face)]
    normal = None
    for i in range(1, len(points) - 1):
        candidate = np.cross(points[i] - points[0], points[i + 1] - points[0])
        if np.linalg.norm(candidate) > 1e-12:
            normal = _unit(candidate)
            break
    if normal is None:
        raise ValueError("degenerate polygon face")
    if np.dot(normal, points.mean(axis=0)) < 0:
        normal = -normal
    return normal


def _minimal_rotation(a, b):
    """SO(3) shortest rotation carrying unit vector a to unit vector b."""
    a, b = _unit(a), _unit(b)
    cross = np.cross(a, b)
    s = float(np.linalg.norm(cross))
    c = float(np.clip(np.dot(a, b), -1.0, 1.0))
    if s < 1e-14:
        if c > 0:
            return np.eye(3)
        raise ValueError("antipodal face normals need a chosen edge-axis gauge")
    K = np.asarray([
        [0.0, -cross[2], cross[1]],
        [cross[2], 0.0, -cross[0]],
        [-cross[1], cross[0], 0.0],
    ])
    return np.eye(3) + K + (K @ K) * ((1.0 - c) / (s * s))


def _rotation_angle(R):
    return float(np.arccos(np.clip((np.trace(R) - 1.0) / 2.0, -1.0, 1.0)))


def _ordered_incident_faces(vertex, incident, normals):
    radial = _unit(vertex)
    reference = np.asarray([1.0, 0.0, 0.0])
    if abs(np.dot(reference, radial)) > 0.9:
        reference = np.asarray([0.0, 1.0, 0.0])
    e1 = _unit(np.cross(radial, reference))
    e2 = np.cross(radial, e1)

    def angle(face_id):
        n = normals[face_id]
        projected = n - np.dot(n, radial) * radial
        return float(np.arctan2(np.dot(projected, e2), np.dot(projected, e1)))

    return sorted(incident, key=angle)


def soccerball_so3_regge_holonomy_report():
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)
    normals = [_face_normal(vertices, face) for face in faces]

    incident_faces = [[] for _ in vertices]
    edge_faces = {}
    for face_id, face in enumerate(faces):
        for vertex_id in face:
            incident_faces[vertex_id].append(face_id)
        for k, a in enumerate(face):
            b = face[(k + 1) % len(face)]
            edge = tuple(sorted((int(a), int(b))))
            edge_faces.setdefault(edge, []).append(int(face_id))

    # One dual-graph link per primal edge, with canonical orientation f_low -> f_high.
    dual_links = []
    for edge, adjacent in sorted(edge_faces.items()):
        if len(adjacent) != 2:
            raise AssertionError("closed soccer-ball edge must have two incident faces")
        f0, f1 = sorted(adjacent)
        R = _minimal_rotation(normals[f0], normals[f1])
        dual_links.append({
            "primal_edge": list(edge),
            "face_from": int(f0),
            "face_to": int(f1),
            "transport_so3": R.tolist(),
            "orthogonality_error": float(np.linalg.norm(R.T @ R - np.eye(3))),
            "determinant": float(np.linalg.det(R)),
        })

    vertex_holonomies = []
    for vertex_id, incident in enumerate(incident_faces):
        if len(incident) != 3:
            raise AssertionError("truncated icosahedron must be trivalent")
        cycle = _ordered_incident_faces(vertices[vertex_id], incident, normals)
        H = np.eye(3)
        for k in range(len(cycle)):
            f0 = cycle[k]
            f1 = cycle[(k + 1) % len(cycle)]
            H = _minimal_rotation(normals[f0], normals[f1]) @ H
        # Column-vector convention: apply f0->f1, then f1->f2, then f2->f0.
        # The ordered product therefore fixes the initial face normal.
        angle = _rotation_angle(H)
        expected = np.pi / 15.0
        axis = _unit(np.asarray([
            H[2, 1] - H[1, 2],
            H[0, 2] - H[2, 0],
            H[1, 0] - H[0, 1],
        ])) if abs(np.sin(angle)) > 1e-12 else normals[cycle[0]]
        axis_alignment = float(abs(np.dot(axis, normals[cycle[0]])))
        vertex_holonomies.append({
            "vertex_id": int(vertex_id),
            "incident_face_cycle": [int(x) for x in cycle],
            "so3_holonomy": H.tolist(),
            "so3_rotation_angle_radians": float(angle),
            "expected_regge_defect_radians": float(expected),
            "absolute_angle_error": float(abs(angle - expected)),
            "so3_trace": float(np.trace(H)),
            "expected_so3_trace": float(1.0 + 2.0 * np.cos(expected)),
            "fixed_axis_alignment_with_initial_face_normal": axis_alignment,
            "orthogonality_error": float(np.linalg.norm(H.T @ H - np.eye(3))),
            "determinant": float(np.linalg.det(H)),
        })

    angle_errors = [x["absolute_angle_error"] for x in vertex_holonomies]
    return {
        "status": "NUMERIC_SO3_LIFT_OF_REGGE_HOLONOMY",
        "source_vertices": int(len(vertices)),
        "source_faces": int(len(faces)),
        "source_edges": int(len(edge_faces)),
        "dual_graph_vertices": int(len(faces)),
        "dual_graph_links": int(len(dual_links)),
        "face_normal_transport": "shortest SO(3) rotation mapping adjacent outward face normals",
        "dual_connection_links": dual_links,
        "vertex_holonomies": vertex_holonomies,
        "expected_local_regge_defect_radians": float(np.pi / 15.0),
        "max_so3_holonomy_angle_error": float(max(angle_errors)),
        "max_so3_orthogonality_error": float(max(
            x["orthogonality_error"] for x in vertex_holonomies
        )),
        "min_so3_determinant": float(min(x["determinant"] for x in vertex_holonomies)),
        "max_so3_determinant": float(max(x["determinant"] for x in vertex_holonomies)),
        "min_fixed_axis_alignment": float(min(
            x["fixed_axis_alignment_with_initial_face_normal"]
            for x in vertex_holonomies
        )),
        "intrinsic_so2_to_so3_lift": (
            "SO(2) holonomy R(delta) is represented by its conjugate SO(3) rotation "
            "about the oriented face-normal axis; both have rotation angle delta."
        ),
        "connection_domain": "dual graph of the soccer-ball face decomposition",
        "connection_is_defined_on_q6_ambient_edges": False,
        "connection_is_pullback_to_embedded_surface": True,
        "ambient_q6_extension_defined": False,
        "epistemic_limits": [
            "The face-dual SO(3) link transports are computed from the explicit polyhedral face normals.",
            "The local SO(3) holonomy angle is a NUMERIC check against the exact regular-polyhedron defect pi/15.",
            "The SO(2) to SO(3) lift is a group representation after choosing the oriented normal axis.",
            "This constructs the connection on the soccer-ball face-dual graph, not on all edges of the ambient Q6 refinement.",
            "An extension to an ambient Q6 simplicial connection and comparison with the Q6 Weitzenboeck operator remain OPEN."
        ],
    }
