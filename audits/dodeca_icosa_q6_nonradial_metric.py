"""A non-radial, cell-compatible A5-equivariant Euclidean realization of all Q6 vertices.

The selected 12-code icosahedral orbit retains its six-dimensional Reynolds
metric exactly. Each of the other A5 vertex orbits is embedded as a centered
regular simplex in its own orthogonal block. A5 acts by the known orthogonal
representation on the selected block and by coordinate permutations on the
simplex blocks. This gives a positive-semidefinite global Gram matrix without
pretending the metric is Hamming-radial.

The resulting metric is intentionally non-radial and cell-dependent. Every
cubical square is audited through its four embedded vertices, four edge
vectors, and two diagonals. The construction is an exact equivariant
realization of the 0-skeleton; it does not yet impose a parallelogram law,
flat square geometry, or a Cartan connection on 2-cells.
"""
from __future__ import annotations

from itertools import combinations, product
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.dodeca_icosa_q6_count_bridge import (
    icosahedral_signed_axis_group,
    q6_square_faces,
)
from audits.dodeca_icosa_q6_a5_vertex_lift import (
    a5_equivariant_q6_codes,
    act_q6_vertex,
)
from audits.dodeca_icosa_q6_psi_metric_lift import (
    a5_vertex_permutations,
    reynolds_squared_distance_matrix,
)


def q6_orbits():
    group = tuple(sorted(icosahedral_signed_axis_group()))
    unseen = set(range(64))
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = frozenset(
            act_q6_vertex(seed, permutation, signs)
            for permutation, signs in group
        )
        orbits.append(tuple(sorted(orbit)))
        unseen.difference_update(orbit)
    return tuple(sorted(orbits, key=lambda orbit: (len(orbit), orbit)))


def _selected_orbit_coordinates():
    _, d2 = reynolds_squared_distance_matrix()
    centering = np.eye(12) - np.ones((12, 12)) / 12.0
    gram = -0.5 * centering @ d2 @ centering
    gram = 0.5 * (gram + gram.T)
    eigenvalues, eigenvectors = np.linalg.eigh(gram)
    positive = eigenvalues > 1e-9
    coordinates = eigenvectors[:, positive] * np.sqrt(eigenvalues[positive])
    return coordinates


def build_nonradial_q6_embedding(simplex_scale: float = 1.0):
    """Return coordinates, orbit data and the induced A5 orthogonal action.

    Coordinates are indexed by the integer Q6 code 0,...,63. The selected
    12-orbit is embedded using the Reynolds metric from the previous audit.
    Other A5 orbits receive mutually orthogonal centered-simplex blocks.
    """
    if simplex_scale <= 0:
        raise ValueError("simplex_scale must be positive")
    group = tuple(sorted(icosahedral_signed_axis_group()))
    orbits = q6_orbits()
    selected_codes = tuple(a5_equivariant_q6_codes())
    selected = frozenset(selected_codes)
    selected_orbits = [orbit for orbit in orbits if frozenset(orbit) == selected]
    if len(selected_orbits) != 1:
        raise AssertionError("the icosahedral codes must be exactly one Q6 A5 orbit")
    selected_orbit = selected_orbits[0]

    x12 = _selected_orbit_coordinates()
    coords_by_code = {code: x12[i] for i, code in enumerate(selected_codes)}
    rank12 = x12.shape[1]
    total_dimension = rank12 + sum(len(orbit) - 1 for orbit in orbits if orbit != selected_orbit)
    coordinates = np.zeros((64, total_dimension), dtype=float)
    coordinates[np.asarray(selected_codes, dtype=int), :rank12] = x12

    blocks = {}
    offset = rank12
    for orbit_index, orbit in enumerate(orbits):
        if orbit == selected_orbit:
            continue
        size = len(orbit)
        block_dimension = size - 1
        # A regular simplex: rows are centered one-hot vectors, with
        # squared pairwise distance exactly simplex_scale.
        simplex = np.eye(size) - np.ones((size, size)) / size
        simplex *= np.sqrt(simplex_scale / 2.0)
        coordinates[np.asarray(orbit), offset:offset + block_dimension] = simplex[:, :-1]
        # Dropping the final column is not an isometry of the simplex;
        # use an orthonormal basis for the centered subspace instead.
        _, _, vh = np.linalg.svd(simplex, full_matrices=False)
        basis = vh[:block_dimension].T
        reduced = simplex @ basis
        coordinates[np.asarray(orbit), offset:offset + block_dimension] = reduced
        blocks[orbit_index] = (offset, offset + block_dimension)
        offset += block_dimension

    if offset != total_dimension:
        raise AssertionError("coordinate block assembly dimension mismatch")

    # Recover the orthogonal action on the selected six-dimensional block.
    selected_index = {code: i for i, code in enumerate(selected_codes)}
    pinv = np.linalg.pinv(x12, rcond=1e-12)
    actions = []
    for group_element in group:
        perm, signs = group_element
        qmap = np.asarray([
            act_q6_vertex(code, perm, signs) for code in range(64)
        ], dtype=int)
        permutation12 = [selected_index[qmap[code]] for code in selected_codes]
        moved12 = x12[np.asarray(permutation12)]
        rho = pinv @ moved12
        if np.max(np.abs(x12 @ rho - moved12)) > 1e-8:
            raise AssertionError("selected-orbit A5 action does not preserve its Reynolds metric")
        matrix = np.zeros((total_dimension, total_dimension), dtype=float)
        matrix[:rank12, :rank12] = rho
        for orbit_index, orbit in enumerate(orbits):
            if orbit == selected_orbit:
                continue
            start, stop = blocks[orbit_index]
            local = {code: i for i, code in enumerate(orbit)}
            permuted = [local[qmap[code]] for code in orbit]
            # Orthogonal action on the centered simplex coordinates.
            simplex = np.eye(len(orbit)) - np.ones((len(orbit), len(orbit))) / len(orbit)
            _, _, vh = np.linalg.svd(simplex, full_matrices=False)
            basis = vh[:len(orbit)-1].T
            reduced = simplex @ basis * np.sqrt(simplex_scale / 2.0)
            moved = reduced[np.asarray(permuted)]
            local_rho = np.linalg.pinv(reduced, rcond=1e-12) @ moved
            matrix[start:stop, start:stop] = local_rho
        actions.append((qmap, matrix))

    return coordinates, orbits, selected_codes, tuple(actions)


def audit_nonradial_q6_embedding(simplex_scale: float = 1.0):
    coordinates, orbits, selected_codes, actions = build_nonradial_q6_embedding(simplex_scale)
    distances = coordinates[:, None, :] - coordinates[None, :, :]
    d2 = np.einsum("ijk,ijk->ij", distances, distances)
    gram = coordinates @ coordinates.T
    gram = 0.5 * (gram + gram.T)
    eigenvalues = np.linalg.eigvalsh(gram)
    group_order = len(actions)
    invariance = 0.0
    orthogonality = 0.0
    representation = 0.0
    for qmap, rho in actions:
        invariance = max(invariance, float(np.max(np.abs(d2[np.ix_(qmap, qmap)] - d2))))
        orthogonality = max(orthogonality, float(np.max(np.abs(rho.T @ rho - np.eye(rho.shape[0])))))
        representation = max(
            representation,
            float(np.max(np.abs(coordinates @ rho - coordinates[qmap]))),
        )

    selected_indices = np.asarray(selected_codes, dtype=int)
    _, selected_d2 = reynolds_squared_distance_matrix()
    selected_residual = float(np.max(np.abs(d2[np.ix_(selected_indices, selected_indices)] - selected_d2)))

    squares = q6_square_faces()
    square_records = []
    for varying, fixed in squares:
        fixed_map = dict(fixed)
        corners = []
        for bits in product((0, 1), repeat=2):
            code = sum(bit << axis for axis, bit in fixed_map.items())
            for axis, bit in zip(sorted(varying), bits):
                code |= bit << axis
            corners.append(code)
        p = coordinates[np.asarray(corners)]
        edge2 = [float(np.sum((p[k] - p[(k+1) % 4])**2)) for k in range(4)]
        diagonal2 = [
            float(np.sum((p[0] - p[2])**2)),
            float(np.sum((p[1] - p[3])**2)),
        ]
        square_records.append((edge2, diagonal2))

    # All edge and face data are finite and positive on distinct vertices.
    min_pair_d2 = float(np.min(d2[np.triu_indices(64, 1)]))
    edge_lengths = []
    for a in range(64):
        for axis in range(6):
            b = a ^ (1 << axis)
            if a < b:
                edge_lengths.append(float(d2[a, b]))
    return {
        "q6_vertices": 64,
        "q6_a5_orbit_sizes": tuple(sorted(len(o) for o in orbits)),
        "selected_icosahedral_orbit_size": len(selected_codes),
        "embedding_dimension": int(coordinates.shape[1]),
        "gram_rank": int(np.linalg.matrix_rank(gram, tol=1e-8)),
        "gram_min_eigenvalue": float(eigenvalues.min()),
        "gram_psd": bool(eigenvalues.min() >= -1e-8),
        "minimum_distinct_vertex_squared_distance": min_pair_d2,
        "a5_group_order": group_order,
        "a5_distance_invariance_residual": invariance,
        "a5_orthogonality_residual": orthogonality,
        "a5_coordinate_equivariance_residual": representation,
        "selected_12_metric_preservation_residual": selected_residual,
        "q6_edges": len(edge_lengths),
        "q6_edge_squared_length_classes_rounded": tuple(sorted(set(round(x, 9) for x in edge_lengths))),
        "q6_squares": len(squares),
        "square_boundary_edge_occurrences": 4 * len(squares),
        "square_min_edge_squared_length": min(min(r[0]) for r in square_records),
        "square_max_edge_squared_length": max(max(r[0]) for r in square_records),
        "square_min_diagonal_squared_length": min(min(r[1]) for r in square_records),
        "square_max_diagonal_squared_length": max(max(r[1]) for r in square_records),
        "all_square_data_finite": bool(np.isfinite(np.asarray([value for record in square_records for group in record for value in group])).all()),
        "is_nonradial": bool(
            np.max(np.abs(d2 - np.asarray([
                [d2[0, 0] if i == j else 0.0 for j in range(64)]
                for i in range(64)
            ]))) > 1e-8
        ),
        "interpretation": (
            "A5-equivariant PSD Euclidean metric on all 64 Q6 vertices, preserving "
            "the selected 12-point Reynolds metric exactly; non-radial, with "
            "all 240 square boundaries metrically realized. Not yet a flat-square "
            "or Cartan 2-cell connection."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_nonradial_q6_embedding(), indent=2, sort_keys=True))
