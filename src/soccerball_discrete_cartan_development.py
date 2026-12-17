"""Discrete Levi-Civita transport and Cartan development on the bulged ball.

The mesh is the explicit fan triangulation already used by the binocular
inflated-landmark audit. Across a shared edge, the minimal 3-D rotation taking
one oriented triangle normal to the other (axis = shared edge) is the
piecewise-flat Levi-Civita transport. Its restriction to local tangent frames
is an SO(2) link transport.

The developed translation is the path integral of the discrete solder form:
each dual centroid step is projected into the current triangle frame and
transported back to the initial frame. It is NOT identified with torsion or a
Burgers vector.
"""
from __future__ import annotations

from collections import defaultdict
import numpy as np

from src.soccerball_binocular_inflated_landmarks import (
    _surface_at_bulge,
    _unit,
)
from src.truncated_icosahedron_curvature import (
    _planar_faces,
    truncated_icosahedron_vertices,
)


def _mesh(q=1.0, bulge_fraction=0.08):
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)
    centers, _, _, _ = _surface_at_bulge(
        vertices, faces, q, bulge_fraction
    )
    points = np.vstack((vertices, centers))
    offset = len(vertices)
    triangles = []
    for fi, face in enumerate(faces):
        ci = offset + fi
        for k, a in enumerate(face):
            b = face[(k + 1) % len(face)]
            tri = [ci, int(a), int(b)]
            xyz = points[tri]
            normal = np.cross(xyz[1] - xyz[0], xyz[2] - xyz[0])
            if np.dot(normal, xyz.mean(axis=0)) < 0:
                tri[1], tri[2] = tri[2], tri[1]
            triangles.append(tuple(tri))
    return points, triangles


def _triangle_geometry(points, triangles):
    normals, frames, centroids = [], [], []
    for tri in triangles:
        xyz = points[list(tri)]
        normal = _unit(np.cross(xyz[1] - xyz[0], xyz[2] - xyz[0]))
        tangent1 = _unit(xyz[1] - xyz[0])
        tangent2 = _unit(np.cross(normal, tangent1))
        frame = np.column_stack((tangent1, tangent2, normal))
        normals.append(normal)
        frames.append(frame)
        centroids.append(xyz.mean(axis=0))
    return np.asarray(normals), np.asarray(frames), np.asarray(centroids)


def _minimal_normal_rotation(n_from, n_to):
    """SO(3) minimal rotation mapping n_from to n_to."""
    a = _unit(n_from)
    b = _unit(n_to)
    v = np.cross(a, b)
    c = float(np.clip(np.dot(a, b), -1.0, 1.0))
    if c < -1.0 + 1e-10:
        raise ValueError("adjacent triangle normals are antipodal")
    K = np.array([
        [0.0, -v[2], v[1]],
        [v[2], 0.0, -v[0]],
        [-v[1], v[0], 0.0],
    ])
    return np.eye(3) + K + (K @ K) / (1.0 + c)


def _link_transport(f, g, edge, normals, frames, points):
    """Tangent-coordinate transport U_(g<-f) across a shared primal edge."""
    R = _minimal_normal_rotation(normals[f], normals[g])
    # Verify that the edge direction is fixed by the hinge rotation.
    a, b = edge
    edge_direction = _unit(points[b] - points[a])
    hinge_error = float(np.linalg.norm(R @ edge_direction - edge_direction))
    U = frames[g][:, :2].T @ R @ frames[f][:, :2]
    return U, hinge_error


def _corner_angle(points, tri, vertex):
    other = [i for i in tri if i != vertex]
    u = _unit(points[other[0]] - points[vertex])
    v = _unit(points[other[1]] - points[vertex])
    return float(np.arccos(np.clip(np.dot(u, v), -1.0, 1.0)))


def _ordered_triangle_cycle(vertex, incident, edge_to_triangles):
    adjacency = {t: set() for t in incident}
    for t in incident:
        tri = None
        # The two edges of this triangle that contain the selected vertex.
        others = [x for x in range(3) if True]
        # triangle IDs are recovered by the caller's edge incidence map.
    for edge, adjacent in edge_to_triangles.items():
        if vertex in edge and len(adjacent) == 2:
            a, b = adjacent
            if a in adjacency and b in adjacency:
                adjacency[a].add(b)
                adjacency[b].add(a)
    if any(len(neighbors) != 2 for neighbors in adjacency.values()):
        raise AssertionError("incident triangle link must be a cycle")
    start = min(incident)
    cycle = [start]
    previous = None
    current = start
    while True:
        candidates = sorted(adjacency[current] - ({previous} if previous is not None else set()))
        nxt = candidates[0]
        if nxt == start:
            break
        if nxt in cycle:
            raise AssertionError("incident triangle link self-intersects")
        cycle.append(nxt)
        previous, current = current, nxt
    if len(cycle) != len(incident):
        raise AssertionError("incident triangle cycle is incomplete")
    return cycle


def _rotation2(angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[c, -s], [s, c]])


def discrete_cartan_development_report(q=1.0, bulge_fraction=0.08):
    points, triangles = _mesh(q, bulge_fraction)
    normals, frames, centroids = _triangle_geometry(points, triangles)

    edge_to_triangles = defaultdict(list)
    vertex_to_triangles = defaultdict(list)
    for tid, tri in enumerate(triangles):
        for v in tri:
            vertex_to_triangles[v].append(tid)
        for k in range(3):
            edge = tuple(sorted((tri[k], tri[(k + 1) % 3])))
            edge_to_triangles[edge].append(tid)

    link_data = {}
    max_orthogonality_error = 0.0
    max_hinge_error = 0.0
    max_determinant_error = 0.0
    for edge, adjacent in edge_to_triangles.items():
        if len(adjacent) != 2:
            continue
        f, g = adjacent
        U, hinge_error = _link_transport(
            f, g, edge, normals, frames, points
        )
        link_data[(f, g)] = U
        link_data[(g, f)] = U.T
        max_orthogonality_error = max(
            max_orthogonality_error, float(np.linalg.norm(U.T @ U - np.eye(2)))
        )
        max_hinge_error = max(max_hinge_error, hinge_error)
        max_determinant_error = max(
            max_determinant_error, abs(float(np.linalg.det(U)) - 1.0)
        )

    loops = []
    max_holonomy_defect_error = 0.0
    max_holonomy_orthogonality_error = 0.0
    developed_norms = []
    for vertex, incident in sorted(vertex_to_triangles.items()):
        cycle = _ordered_triangle_cycle(vertex, incident, edge_to_triangles)
        base = cycle[0]
        H = np.eye(2)
        cumulative = np.eye(2)  # maps base-frame components to current frame
        developed = np.zeros(2)
        for k, f in enumerate(cycle):
            g = cycle[(k + 1) % len(cycle)]
            U = link_data[(f, g)]
            H = U @ H
            step_current = frames[f][:, :2].T @ (centroids[g] - centroids[f])
            developed += cumulative.T @ step_current
            cumulative = U @ cumulative

        angle_sum = sum(_corner_angle(points, triangles[t], vertex) for t in incident)
        defect = 2.0 * np.pi - angle_sum
        target_plus = _rotation2(defect)
        target_minus = _rotation2(-defect)
        defect_error = min(
            float(np.linalg.norm(H - target_plus)),
            float(np.linalg.norm(H - target_minus)),
        )
        orth_error = float(np.linalg.norm(H.T @ H - np.eye(2)))
        max_holonomy_defect_error = max(max_holonomy_defect_error, defect_error)
        max_holonomy_orthogonality_error = max(
            max_holonomy_orthogonality_error, orth_error
        )
        developed_norms.append(float(np.linalg.norm(developed)))
        loops.append({
            "vertex_id": int(vertex),
            "dual_triangle_cycle": [int(x) for x in cycle],
            "regge_angle_defect_radians": float(defect),
            "linear_holonomy": H.tolist(),
            "holonomy_matches_defect_up_to_orientation_error": defect_error,
            "cartan_developed_translation_in_base_frame": developed.tolist(),
            "cartan_developed_translation_norm": float(np.linalg.norm(developed)),
            "translation_is_not_labelled_torsion": True,
        })

    return {
        "status": "NUMERIC_DISCRETE_LEVI_CIVITA_AND_CARTAN_DEVELOPMENT",
        "mesh": {
            "vertices": int(len(points)),
            "triangles": int(len(triangles)),
            "dual_links": int(sum(len(v) == 2 for v in edge_to_triangles.values())),
            "bulge_parameter_q": float(q),
            "bulge_fraction": float(bulge_fraction),
        },
        "connection": {
            "definition": "minimal hinge rotation mapping adjacent oriented triangle normals; restricted to local tangent frames",
            "structure_group": "SO(2)",
            "max_link_orthogonality_error": max_orthogonality_error,
            "max_link_hinge_axis_error": max_hinge_error,
            "max_link_determinant_error": max_determinant_error,
        },
        "vertex_loop_holonomy": {
            "loop_count": len(loops),
            "loops": loops,
            "max_holonomy_orthogonality_error": max_holonomy_orthogonality_error,
            "max_holonomy_vs_regge_defect_error_up_to_orientation": max_holonomy_defect_error,
        },
        "cartan_development": {
            "definition": "sum of each dual centroid displacement projected in the current tangent frame and parallel-transported back to the base frame",
            "min_loop_translation_norm": float(min(developed_norms)),
            "max_loop_translation_norm": float(max(developed_norms)),
            "mean_loop_translation_norm": float(np.mean(developed_norms)),
            "interpretation": "path-developed solder displacement; not a Burgers vector and not a torsion measurement",
        },
        "epistemic_limits": [
            "The discrete tangent connection is the piecewise-flat Levi-Civita connection of the explicit triangulated shell.",
            "The local SO(2) holonomy is compared with the intrinsic Regge angle defect; this is a NUMERIC finite-mesh audit.",
            "The affine/cart an translation is a developed solder-form path integral and depends on the specified dual paths and frame convention.",
            "Nonzero developed translation does not by itself imply torsion; Levi-Civita transport is torsion-free in the smooth limit.",
            "No teleparallel connection, Burgers torsion, Q6 transfer, human binocular physiology, or real material-pressure law is inferred.",
        ],
    }
