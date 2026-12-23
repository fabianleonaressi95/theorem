"""Intrinsic Regge-curvature audit of the pentagon-hexagon soccer-ball shell.

Construct the truncated icosahedron by truncating every icosahedral edge at
one third. Recover its planar faces from a convex hull, measure corner angles,
and compute the polyhedral angle defect at every vertex.

This is a two-dimensional intrinsic SO(2) holonomy calculation. It is not
identified with the six-dimensional SO(3) bundle curvature in the Q6 audits.
"""
from __future__ import annotations

from collections import Counter
from itertools import product
import numpy as np
from scipy.spatial import ConvexHull


def _icosahedron_vertices():
    phi = (1.0 + np.sqrt(5.0)) / 2.0
    return np.asarray(
        [(0.0, s1, s2 * phi) for s1, s2 in product((-1.0, 1.0), repeat=2)]
        + [(s1, s2 * phi, 0.0) for s1, s2 in product((-1.0, 1.0), repeat=2)]
        + [(s1 * phi, 0.0, s2) for s1, s2 in product((-1.0, 1.0), repeat=2)],
        dtype=float,
    )


def truncated_icosahedron_vertices():
    """Return the 60 points obtained by 1/3 truncation of icosahedron edges."""
    vertices = _icosahedron_vertices()
    hull = ConvexHull(vertices)
    edges = set()
    for tri in hull.simplices:
        for a, b in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
            edges.add(tuple(sorted((int(a), int(b)))))
    lengths = [np.linalg.norm(vertices[a] - vertices[b]) for a, b in edges]
    if len(edges) != 30 or not np.allclose(lengths, lengths[0], atol=1e-10):
        raise AssertionError("input hull is not the expected regular icosahedron")
    out = []
    for a, b in sorted(edges):
        out.extend(((2.0 * vertices[a] + vertices[b]) / 3.0,
                    (vertices[a] + 2.0 * vertices[b]) / 3.0))
    return np.asarray(out, dtype=float)


def _planar_faces(vertices, decimals=7):
    """Recover maximal coplanar hull facets and order their boundary vertices."""
    hull = ConvexHull(vertices)
    groups = {}
    for equation, simplex in zip(hull.equations, hull.simplices):
        key = tuple(np.round(equation, decimals=decimals))
        groups.setdefault(key, set()).update(int(i) for i in simplex)
    faces = []
    for key, ids_set in groups.items():
        ids = list(ids_set)
        points = vertices[ids]
        center = points.mean(axis=0)
        normal = np.asarray(key[:3], dtype=float)
        u = points[0] - center
        u /= np.linalg.norm(u)
        v = np.cross(normal, u)
        angles = np.arctan2((points - center) @ v, (points - center) @ u)
        faces.append([ids[i] for i in np.argsort(angles)])
    return faces


def _corner_angle(vertices, previous, current, following):
    a = vertices[previous] - vertices[current]
    b = vertices[following] - vertices[current]
    cosine = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
    return float(np.arccos(np.clip(cosine, -1.0, 1.0)))


def _rotation(angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.asarray(((c, -s), (s, c)), dtype=float)


def truncated_icosahedron_curvature_report():
    """Return combinatorial, angular-defect, and SO(2)-holonomy diagnostics."""
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)
    vertex_angles = [[] for _ in range(len(vertices))]
    edges = set()
    face_sizes = Counter()

    for face in faces:
        face_sizes[len(face)] += 1
        for k, current in enumerate(face):
            previous = face[k - 1]
            following = face[(k + 1) % len(face)]
            vertex_angles[current].append(
                _corner_angle(vertices, previous, current, following)
            )
            edges.add(tuple(sorted((previous, current))))

    defects = np.asarray(
        [2.0 * np.pi - sum(angles) for angles in vertex_angles], dtype=float
    )
    local_holonomies = [_rotation(float(kappa)) for kappa in defects]
    total_holonomy = np.eye(2)
    for holonomy in local_holonomies:
        total_holonomy = holonomy @ total_holonomy

    expected_defect = np.pi / 15.0
    euler_characteristic = len(vertices) - len(edges) + len(faces)
    return {
        "status": "NUMERIC_GEOMETRIC_REGGE_AUDIT",
        "construction": "truncate every edge of a regular icosahedron at one third",
        "vertices": int(len(vertices)),
        "edges": int(len(edges)),
        "faces": int(len(faces)),
        "pentagons": int(face_sizes[5]),
        "hexagons": int(face_sizes[6]),
        "face_size_histogram": {str(k): int(v) for k, v in sorted(face_sizes.items())},
        "vertex_valence_histogram": {
            str(k): int(v) for k, v in sorted(Counter(map(len, vertex_angles)).items())
        },
        "corner_angle_degrees_histogram": {
            str(k): int(v) for k, v in sorted(Counter(
                str(round(float(np.degrees(a)), 8))
                for angles in vertex_angles for a in angles
            ).items())
        },
        "angle_defect_radians_min_max": [
            float(defects.min()), float(defects.max())
        ],
        "angle_defect_degrees_min_max": [
            float(np.degrees(defects.min())), float(np.degrees(defects.max()))
        ],
        "expected_local_defect_radians": float(expected_defect),
        "max_local_defect_abs_error": float(
            np.max(np.abs(defects - expected_defect))
        ),
        "total_defect_radians": float(defects.sum()),
        "total_defect_degrees": float(np.degrees(defects.sum())),
        "gauss_bonnet_target_radians": float(2.0 * np.pi * euler_characteristic),
        "gauss_bonnet_abs_error": float(
            abs(defects.sum() - 2.0 * np.pi * euler_characteristic)
        ),
        "euler_characteristic": int(euler_characteristic),
        "single_vertex_so2_holonomy_trace": float(np.trace(_rotation(expected_defect))),
        "product_of_all_vertex_so2_holonomies_fro_error_from_identity": float(
            np.linalg.norm(total_holonomy - np.eye(2), ord="fro")
        ),
        "interpretation": [
            "Each vertex has one pentagon corner and two hexagon corners: 108 + 120 + 120 = 348 degrees, leaving a 12 degree intrinsic defect.",
            "The 60 vertex defects sum to 720 degrees = 4 pi, as required by Gauss-Bonnet for a sphere.",
            "The local Regge holonomy is an SO(2) rotation by the angle defect.",
            "This is intrinsic curvature of a two-dimensional polyhedral surface; it is not automatically the SO(3) gauge curvature or the six-dimensional Q6 curvature-action term.",
        ],
        "epistemic_limits": [
            "Face counts and topology are recovered from the explicit truncated-icosahedron coordinates.",
            "Angles and holonomy matrices are floating-point NUMERIC checks of exact regular-polyhedron values.",
            "A map from this surface connection to the Q6 cubical complex is not constructed.",
            "No equality between the soccer-ball defect and the Q6 interior residual is established.",
        ],
    }
