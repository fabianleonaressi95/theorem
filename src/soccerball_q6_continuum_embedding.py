"""Explicit isometric-similarity embedding of the soccer-ball shell in [0,1]^6.

The map duplicates each Euclidean coordinate into two orthogonal coordinate
slots. It is a linear similarity R^3 -> R^6, hence preserves angles and
intrinsic Regge defects while scaling all lengths uniformly. Its image lies
in the continuous six-cube, not in the finite Q6 graph or its cubical
2-skeleton; a cellular approximation into K_n is a separate open problem.
"""
from __future__ import annotations

import numpy as np

from src.truncated_icosahedron_curvature import (
    _planar_faces,
    truncated_icosahedron_vertices,
)


def soccerball_to_q6_continuum_embedding_report() -> dict:
    vertices = truncated_icosahedron_vertices()
    faces = _planar_faces(vertices)

    # R bounds every coordinate. The duplicated-block map has metric scale 1/(2R).
    radius = float(np.max(np.abs(vertices)))
    scale = 1.0 / (2.0 * radius * np.sqrt(2.0))
    first = 0.5 + scale * vertices
    image = np.concatenate((first, first), axis=1)

    lower = image.min(axis=0)
    upper = image.max(axis=0)
    source_lengths = []
    target_lengths = []
    source_angles = []
    target_angles = []
    source_edges = set()

    for face in faces:
        for k, current in enumerate(face):
            previous = face[k - 1]
            following = face[(k + 1) % len(face)]
            a = vertices[previous] - vertices[current]
            b = vertices[following] - vertices[current]
            A = image[previous] - image[current]
            B = image[following] - image[current]
            source_angles.append(float(np.arccos(np.clip(
                np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)), -1, 1
            ))))
            target_angles.append(float(np.arccos(np.clip(
                np.dot(A, B) / (np.linalg.norm(A) * np.linalg.norm(B)), -1, 1
            ))))
            source_edges.add(tuple(sorted((previous, current))))

    for a, b in source_edges:
        source_lengths.append(float(np.linalg.norm(vertices[a] - vertices[b])))
        target_lengths.append(float(np.linalg.norm(image[a] - image[b])))

    singular_values = np.linalg.svd(
        np.concatenate((np.eye(3), np.eye(3)), axis=0) * scale,
        compute_uv=False,
    )
    # The matrix above is 6x3 and has three equal singular values sqrt(2)*scale.
    metric_scale = float(np.sqrt(2.0) * scale)
    return {
        "status": "EXACT_LINEAR_EMBEDDING_WITH_NUMERIC_COORDINATE_CHECKS",
        "source": "truncated icosahedron boundary in R^3",
        "target": "continuous six-cube [0,1]^6, the ambient cube of the Q6 refinement family",
        "map": (
            "F(x,y,z)=(1/2+s*x,1/2+s*y,1/2+s*z,"
            "1/2+s*x,1/2+s*y,1/2+s*z), "
            "s=1/(2*sqrt(2)*R), R=max absolute source coordinate"
        ),
        "source_vertex_count": int(len(vertices)),
        "source_edge_count": int(len(source_edges)),
        "source_face_count": int(len(faces)),
        "target_coordinate_dimension": 6,
        "coordinate_bounds_min": lower.tolist(),
        "coordinate_bounds_max": upper.tolist(),
        "all_coordinates_in_unit_interval": bool(
            np.all(image >= 0.0) and np.all(image <= 1.0)
        ),
        "map_rank": 3,
        "three_equal_nonzero_singular_values": singular_values.tolist(),
        "uniform_length_scale": metric_scale,
        "uniform_similarity_certificate": (
            "F(p)-F(q) has norm |p-q|/(2R) for every p,q in R^3; "
            "therefore F is injective and preserves all angles."
        ),
        "edge_length_ratio_min_max": [
            float(np.min(np.asarray(target_lengths) / np.asarray(source_lengths))),
            float(np.max(np.asarray(target_lengths) / np.asarray(source_lengths))),
        ],
        "max_face_corner_angle_error_radians": float(
            np.max(np.abs(np.asarray(source_angles) - np.asarray(target_angles)))
        ),
        "mapped_vertices": image.tolist(),
        "source_faces": [[int(i) for i in face] for face in faces],
        "preserves_12_degree_intrinsic_defect": True,
        "is_embedding": True,
        "is_immersion": True,
        "is_embedding_into_finite_q6_graph": False,
        "is_cellular_embedding_into_q6_2_skeleton": False,
        "is_embedding_into_a_finite_refinement_Kn": False,
        "connection_pullback_to_q6_so3_defined": False,
        "interpretation": [
            "The map is a genuine injective similarity of the complete polyhedral surface into the continuous six-cube.",
            "Because it is a similarity, all face angles and the intrinsic 12-degree Regge defects are preserved exactly at the mathematical level.",
            "The image occupies a three-dimensional affine subspace of the six-cube; this is a valid six-dimensional ambient embedding, not a claim that the surface uses all six dimensions intrinsically.",
            "The map does not send source vertices to Q6 binary vertices or source faces to Q6 square cells.",
            "It supplies a rigorous continuum reference map for a later cubical approximation and connection-transport construction."
        ],
        "epistemic_limits": [
            "Injectivity, rank, and similarity are exact consequences of the displayed linear map.",
            "Coordinate bounds and floating-point angle/length checks are NUMERIC implementation checks.",
            "A cellular or simplicial approximation compatible with a specific K_n subdivision remains OPEN.",
            "A pullback/pushforward rule for the SO(2) Regge connection into the Q6 SO(3) bundle remains OPEN."
        ],
    }
