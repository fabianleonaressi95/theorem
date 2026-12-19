#!/usr/bin/env python3
"""Audit the vertex link of the regular 600-cell as a discrete S^2 section.

The 600-cell vertex graph is not itself a throat mesh.  In a simplicial
3-sphere, the link of one vertex is a triangulated 2-sphere; for the 600-cell
this link is the icosahedral sphere (12 vertices, 30 edges, 20 triangles).
Coordinate adjacency is reconstructed from the standard quaternionic model;
all subsequent graph and characteristic-polynomial checks are integer exact.
"""
from __future__ import annotations

import itertools
import json
from collections import Counter

import numpy as np

from scripts.audits.frolov_600cell_gap_bridge import vertices


def integer_characteristic_polynomial(adjacency: np.ndarray) -> list[int]:
    """Return descending coefficients using exact-integer Faddeev–LeVerrier."""
    n = adjacency.shape[0]
    a = np.asarray(adjacency, dtype=object)
    b = np.eye(n, dtype=object)
    coeffs = [1]
    for k in range(1, n + 1):
        ab = a @ b
        trace = sum(int(ab[i, i]) for i in range(n))
        if (-trace) % k:
            raise AssertionError("non-integral characteristic coefficient")
        coefficient = -trace // k
        coeffs.append(coefficient)
        b = ab + coefficient * np.eye(n, dtype=object)
    return coeffs


def audit_vertex_link(vertex_index: int = 0) -> dict:
    phi = (1.0 + 5.0**0.5) / 2.0
    points = vertices()
    if points.shape != (120, 4):
        raise AssertionError("expected the 120 standard 600-cell vertices")
    gram = points @ points.T
    adjacency = np.isclose(gram, phi / 2.0, atol=2e-12, rtol=0.0)
    np.fill_diagonal(adjacency, False)
    if not np.all(adjacency.sum(axis=1) == 12):
        raise AssertionError("600-cell vertex graph must be 12-regular")
    if not 0 <= vertex_index < 120:
        raise ValueError("vertex_index must lie in [0, 119]")

    neighbours = np.flatnonzero(adjacency[vertex_index])
    link = adjacency[np.ix_(neighbours, neighbours)].astype(int)
    n = len(neighbours)
    edges = [(i, j) for i, j in itertools.combinations(range(n), 2)
             if link[i, j] == 1]
    triangles = [t for t in itertools.combinations(range(n), 3)
                 if all(link[i, j] == 1 for i, j in itertools.combinations(t, 2))]
    edge_face_incidence = Counter(
        tuple(sorted((i, j)))
        for tri in triangles
        for i, j in itertools.combinations(tri, 2)
    )
    degree_counts = Counter(int(x) for x in link.sum(axis=1))
    if (n, len(edges), len(triangles)) != (12, 30, 20):
        raise AssertionError("vertex link is not the expected icosahedral complex")
    if degree_counts != Counter({5: 12}):
        raise AssertionError(f"link graph is not 5-regular: {degree_counts}")
    if set(edge_face_incidence.values()) != {2}:
        raise AssertionError("every link edge must belong to exactly two triangles")
    if n - len(edges) + len(triangles) != 2:
        raise AssertionError("link Euler characteristic is not 2")

    # Project the 12 neighbours to the tangent S^2 at the chosen S^3 vertex.
    # For adjacent 600-cell vertices q_i,q_j, q_0.q_i=q_0.q_j=c=phi/2
    # and q_i.q_j=c. Their normalized tangent projections therefore have
    # dot product (c-c^2)/(1-c^2)=c/(1+c)=1/sqrt(5).
    q0 = points[vertex_index]
    c = phi / 2.0
    tangent_scale = np.sqrt(1.0 - c * c)
    tangent_vertices = (points[neighbours] - c * q0[None, :]) / tangent_scale
    tangent_gram = tangent_vertices @ tangent_vertices.T
    edge_dots = np.array([tangent_gram[i, j] for i, j in edges])
    expected_edge_dot = 1.0 / np.sqrt(5.0)
    if not np.allclose(edge_dots, expected_edge_dot, atol=3e-12, rtol=0.0):
        raise AssertionError("link edges do not project to regular icosahedral S2 edges")
    if not np.allclose(np.linalg.norm(tangent_vertices, axis=1), 1.0, atol=3e-12):
        raise AssertionError("tangent projections are not unit S2 vectors")
    angular_edge_chord = np.sqrt(2.0 - 2.0 / np.sqrt(5.0))
    angular_edge_angle = np.arccos(1.0 / np.sqrt(5.0))

    charpoly = integer_characteristic_polynomial(link)
    expected_charpoly = [
        1, 0, -30, -40, 255, 576, -580,
        -2640, -1425, 3200, 5250, 3000, 625,
    ]
    if charpoly != expected_charpoly:
        raise AssertionError(f"unexpected exact link characteristic polynomial: {charpoly}")

    return {
        "status": "NUMERIC_COORDINATE_RECONSTRUCTION_EXACT_INTEGER_LINK_CERTIFICATE",
        "source_vertex_index": int(vertex_index),
        "link_vertices": n,
        "link_edges": len(edges),
        "link_triangles": len(triangles),
        "link_degree_min": min(degree_counts),
        "link_degree_max": max(degree_counts),
        "euler_characteristic": n - len(edges) + len(triangles),
        "each_edge_in_exactly_two_triangles": True,
        "adjacency_characteristic_polynomial_descending": charpoly,
        "adjacency_spectrum": [
            {"eigenvalue": "5", "multiplicity": 1},
            {"eigenvalue": "sqrt(5)", "multiplicity": 3},
            {"eigenvalue": "-sqrt(5)", "multiplicity": 3},
            {"eigenvalue": "-1", "multiplicity": 5},
        ],
        "combinatorial_laplacian_gap": "5 - sqrt(5)",
        "combinatorial_laplacian_gap_numeric": 5.0 - 5.0**0.5,
        "continuum_s2_first_scalar_eigenvalue": 2,
        "tangent_link_embedding": {
            "ambient_tangent_space": "T_q0 S3, identified with R3",
            "all_12_projected_vertices_unit_norm": True,
            "adjacent_projected_vertex_dot_product": "1/sqrt(5)",
            "angular_edge_angle_radians": float(angular_edge_angle),
            "unit_sphere_edge_chord": "sqrt(2 - 2/sqrt(5))",
            "unit_sphere_edge_chord_numeric": float(angular_edge_chord),
            "physical_shell_edge_chord": "r(l)*sqrt(2 - 2/sqrt(5))",
            "status": "NUMERICALLY_CHECKED_EXACT_FORM_FROM_600_CELL_INNER_PRODUCTS"
        },
        "warning": (
            "This is a coarse icosahedral graph on a vertex link, not a "
            "convergent S2 discretization and not the full Frolov radial spectrum."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit_vertex_link(), indent=2, sort_keys=True))
