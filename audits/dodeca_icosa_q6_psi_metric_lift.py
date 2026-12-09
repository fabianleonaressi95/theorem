"""A5-invariant Euclidean metric lift of the psi-deformed icosahedral 12-orbit.

The original 3D psi-deformed coordinates are not A5-isometric.  This module
constructs the Reynolds average of their squared-distance kernel over the
exact signed A5 action.  The averaged kernel is squared-Euclidean (it is the
Gram-distance kernel of the orbit-stacked embedding), A5-invariant, and has
rank six after centering.  It preserves the icosahedral edge/nonedge/
antipodal pair classes, but it is a new invariant metric, not the original
3D psi metric.
"""
from __future__ import annotations

from itertools import combinations
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.dodeca_icosa_q6_count_bridge import icosahedral_signed_axis_group
from audits.dodeca_icosa_q6_a5_vertex_lift import (
    VERTEX_AXIS_SIGNS,
    a5_equivariant_q6_codes,
    act_icosa_vertex,
)
from scripts.audit_t146_dodecahedron_q6_dual_barycentre import (
    PSI_SG,
    icosa_vertices,
)


def a5_vertex_permutations():
    """Return the 60 exact A5 permutations in T139/T146 vertex order."""
    group = sorted(icosahedral_signed_axis_group())
    permutations = []
    for permutation, signs in group:
        image = tuple(
            VERTEX_AXIS_SIGNS.index(
                act_icosa_vertex(vertex, permutation, signs)
            )
            for vertex in VERTEX_AXIS_SIGNS
        )
        permutations.append(image)
    if len(set(permutations)) != 60:
        raise AssertionError("signed A5 action must induce 60 distinct vertex permutations")
    return tuple(permutations)


def reynolds_squared_distance_matrix(t: float = PSI_SG):
    """Average squared Euclidean distances over the exact A5 vertex action."""
    points = icosa_vertices(float(t))
    actions = a5_vertex_permutations()
    distances = np.zeros((12, 12), dtype=float)
    for action in actions:
        moved = points[np.asarray(action, dtype=int)]
        delta = moved[:, None, :] - moved[None, :, :]
        distances += np.einsum("ijk,ijk->ij", delta, delta) / len(actions)
    return points, distances


def audit_a5_metric_lift(t: float = PSI_SG) -> dict:
    points, d2 = reynolds_squared_distance_matrix(t)
    actions = a5_vertex_permutations()
    codes = a5_equivariant_q6_codes()
    pairs = tuple(combinations(range(12), 2))
    edge_pairs = {
        pair for pair in pairs
        if (codes[pair[0]] ^ codes[pair[1]]).bit_count() == 2
    }
    antipodal_pairs = {
        pair for pair in pairs
        if (codes[pair[0]] ^ codes[pair[1]]) == 63
    }
    other_pairs = set(pairs) - edge_pairs - antipodal_pairs

    # Schoenberg centering: D^2 is squared-Euclidean iff this Gram matrix is PSD.
    centering = np.eye(12) - np.ones((12, 12)) / 12.0
    gram = -0.5 * centering @ d2 @ centering
    gram = 0.5 * (gram + gram.T)
    eigenvalues, eigenvectors = np.linalg.eigh(gram)
    positive = eigenvalues > 1e-9
    rank = int(np.count_nonzero(positive))
    # A concrete R^6 realization of the orbit-stacked metric.
    coordinates = eigenvectors[:, positive] * np.sqrt(eigenvalues[positive])
    representation_residual = 0.0
    orthogonality_residual = 0.0
    coordinate_pseudoinverse = np.linalg.pinv(coordinates, rcond=1e-12)
    for action in actions:
        orthogonal_action = coordinate_pseudoinverse @ coordinates[np.asarray(action)]
        representation_residual = max(
            representation_residual,
            float(np.max(np.abs(coordinates @ orthogonal_action - coordinates[np.asarray(action)]))),
        )
        orthogonality_residual = max(
            orthogonality_residual,
            float(np.max(np.abs(orthogonal_action.T @ orthogonal_action - np.eye(rank)))),
        )

    invariance_residual = max(
        float(np.max(np.abs(d2[np.ix_(action, action)] - d2)))
        for action in actions
    )
    original = np.linalg.norm(
        points[:, None, :] - points[None, :, :], axis=2
    )
    original_metric_distortion = max(
        float(np.max(np.abs(original[np.ix_(action, action)] - original)))
        for action in actions
    )

    def class_value(pair_set):
        values = [float(d2[i, j]) for i, j in sorted(pair_set)]
        return {
            "count": len(values),
            "min_squared_distance": min(values),
            "max_squared_distance": max(values),
            "mean_squared_distance": float(np.mean(values)),
        }

    distances = np.sqrt(np.maximum(d2, 0.0))
    triangle_excess = max(
        float(distances[i, j] - distances[i, k] - distances[k, j])
        for i in range(12) for j in range(12) for k in range(12)
    )
    expected = {
        "edge": (12.0 + 8.0*t*t - 8.0*t) / 5.0,
        "other_nonantipodal": (8.0 + 12.0*t*t + 8.0*t) / 5.0,
        "antipodal": 4.0 * (1.0 + t*t),
    }
    classes = {
        "edge": class_value(edge_pairs),
        "other_nonantipodal": class_value(other_pairs),
        "antipodal": class_value(antipodal_pairs),
    }
    formula_residual = max(
        abs(classes[name]["mean_squared_distance"] - expected[name])
        for name in expected
    )
    pair_orbit_sizes = {}
    for name, pair_set in (
        ("edge", edge_pairs),
        ("other_nonantipodal", other_pairs),
        ("antipodal", antipodal_pairs),
    ):
        representative = min(pair_set)
        orbit = {
            tuple(sorted((action[representative[0]], action[representative[1]])))
            for action in actions
        }
        pair_orbit_sizes[name] = len(orbit)
    return {
        "group_order": len(actions),
        "original_psi_metric_is_A5_invariant": original_metric_distortion < 1e-9,
        "original_psi_metric_max_A5_distortion": original_metric_distortion,
        "original_psi_edge_length_classes": sorted({
            round(float(original[i, j]), 12) for i, j in edge_pairs
        }),
        "reynolds_metric_A5_invariance_residual": invariance_residual,
        "reynolds_metric_pair_classes": classes,
        "a5_pair_orbit_sizes": pair_orbit_sizes,
        "closed_form_squared_distances": expected,
        "closed_form_residual": formula_residual,
        "centered_gram_min_eigenvalue": float(eigenvalues.min()),
        "centered_gram_rank": rank,
        "six_dimensional_coordinate_shape": tuple(coordinates.shape),
        "orthogonal_representation_residual": representation_residual,
        "orthogonality_residual": orthogonality_residual,
        "squared_euclidean_certificate": bool(eigenvalues.min() >= -1e-9),
        "metric_triangle_excess": triangle_excess,
        "is_metric": bool(
            invariance_residual < 1e-9
            and eigenvalues.min() >= -1e-9
            and triangle_excess <= 1e-9
            and representation_residual < 1e-8
            and orthogonality_residual < 1e-8
            and np.all(distances[np.triu_indices(12, 1)] > 0)
        ),
        "edge_class_matches_q6_hamming_two_graph": len(edge_pairs) == 30,
        "three_pair_classes_are_exact_a5_orbits": pair_orbit_sizes == {
            "edge": 30, "other_nonantipodal": 30, "antipodal": 6
        },
        "interpretation": (
            "A5-equivariant Euclidean lift in a six-dimensional centered "
            "representation; not an isometry of the original 3D psi embedding"
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_a5_metric_lift(), indent=2, sort_keys=True))
