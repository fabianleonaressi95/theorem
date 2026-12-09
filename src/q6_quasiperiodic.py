"""Hierarchical octagonal cut-and-project networks with Q6 fibres.

This is a finite, deterministic classical graph construction. It is not a
quantum model and does not encode biological data.
"""
from __future__ import annotations

from itertools import product

import numpy as np
from scipy.sparse import coo_matrix, diags

from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


def octagonal_cut_project_patch(
    radius: float = 2.0,
    window_radius: float = 1.0,
    integer_bound: int = 6,
) -> dict:
    """Return a finite patch of the 8-fold Z^4 cut-and-project set.

    The physical and perpendicular projections use complementary 2-planes
    with directions j*pi/4 and 3*j*pi/4, j=0,...,3. The acceptance window
    is a regular octagon in perpendicular space. Edges are inherited from
    unit steps in Z^4, not inferred from rounded Euclidean distances.
    """
    if not np.isfinite(radius) or radius <= 0:
        raise ValueError("radius must be finite and positive")
    if not np.isfinite(window_radius) or window_radius <= 0:
        raise ValueError("window_radius must be finite and positive")
    if not isinstance(integer_bound, int) or integer_bound < 1:
        raise ValueError("integer_bound must be a positive integer")

    angles = np.arange(4, dtype=float) * np.pi / 4.0
    physical = np.vstack((np.cos(angles), np.sin(angles)))
    internal = np.vstack((np.cos(3.0 * angles), np.sin(3.0 * angles)))
    normals = np.column_stack((
        np.cos(np.arange(8) * np.pi / 4.0),
        np.sin(np.arange(8) * np.pi / 4.0),
    ))

    labels = []
    physical_points = []
    internal_points = []
    for integer_point in product(
        range(-integer_bound, integer_bound + 1), repeat=4
    ):
        n = np.asarray(integer_point, dtype=float)
        x = physical @ n
        y = internal @ n
        if np.linalg.norm(x) > radius + 1e-12:
            continue
        if np.max(np.abs(normals @ y)) > window_radius + 1e-12:
            continue
        labels.append(tuple(int(v) for v in integer_point))
        physical_points.append(x)
        internal_points.append(y)

    if not labels:
        raise ValueError("cut-and-project parameters produced an empty patch")
    if any(max(abs(v) for v in label) == integer_bound for label in labels):
        raise ValueError(
            "integer_bound truncates the selected patch; increase integer_bound"
        )

    order = sorted(range(len(labels)), key=lambda i: labels[i])
    labels = [labels[i] for i in order]
    physical_points = np.asarray([physical_points[i] for i in order])
    internal_points = np.asarray([internal_points[i] for i in order])
    index = {label: i for i, label in enumerate(labels)}

    site_edges = []
    for i, label in enumerate(labels):
        for axis in range(4):
            neighbour = list(label)
            neighbour[axis] += 1
            j = index.get(tuple(neighbour))
            if j is not None:
                site_edges.append((i, j, axis))

    return {
        "integer_labels": tuple(labels),
        "physical_coordinates": physical_points,
        "internal_coordinates": internal_points,
        "site_edges": tuple(site_edges),
        "window": "regular octagon in the perpendicular projection plane",
        "symmetry_target": "eightfold cut-and-project construction",
    }


def _weighted_laplacian(n_vertices: int, edges: np.ndarray,
                        weights: np.ndarray):
    if len(edges) == 0:
        return coo_matrix((n_vertices, n_vertices), dtype=float).tocsr()
    u, v = edges[:, 0], edges[:, 1]
    degree = np.zeros(n_vertices, dtype=float)
    np.add.at(degree, u, weights)
    np.add.at(degree, v, weights)
    rows = np.concatenate((u, v))
    cols = np.concatenate((v, u))
    data = np.concatenate((-weights, -weights))
    adjacency_offdiag = coo_matrix(
        (data, (rows, cols)), shape=(n_vertices, n_vertices)
    ).tocsr()
    return (diags(degree, format="csr") + adjacency_offdiag).tocsr()


def build_hierarchical_quasiperiodic_q6(
    radii=(2.0, 3.0, 4.0),
    window_radius: float = 1.0,
    integer_bound: int = 8,
    intra_weight: float = 1.0,
    lateral_weight: float = 0.15,
    scale_weight: float = 0.10,
) -> dict:
    """Lift nested octagonal cut-and-project patches to Q6 fibres.

    Each selected quasiperiodic site carries one 64-vertex Q6 graph. Edges
    are of three disjoint types: within-fibre Q6 edges, between neighbouring
    cut-and-project sites at the same scale (matching Q6 labels), and
    between copies of the same cut-and-project site at adjacent scales.
    """
    radii = tuple(float(r) for r in radii)
    if not radii or any(not np.isfinite(r) or r <= 0 for r in radii):
        raise ValueError("radii must be a nonempty sequence of positive values")
    if any(b <= a for a, b in zip(radii, radii[1:])):
        raise ValueError("radii must be strictly increasing")
    for name, value in (
        ("intra_weight", intra_weight),
        ("lateral_weight", lateral_weight),
        ("scale_weight", scale_weight),
    ):
        if not np.isfinite(value) or value < 0:
            raise ValueError(f"{name} must be finite and nonnegative")
    if intra_weight <= 0:
        raise ValueError("intra_weight must be strictly positive")

    patches = [
        octagonal_cut_project_patch(r, window_radius, integer_bound)
        for r in radii
    ]
    label_sets = [set(p["integer_labels"]) for p in patches]
    if any(not a.issubset(b) for a, b in zip(label_sets, label_sets[1:])):
        raise ArithmeticError("inflation patches are not nested")

    q6_edges = build_q6_cochain_complex()["edges"]
    cell_records = []
    cell_index = {}
    for level, patch in enumerate(patches):
        for site_index, label in enumerate(patch["integer_labels"]):
            cell_index[(level, label)] = len(cell_records)
            cell_records.append((level, label, patch["physical_coordinates"][site_index],
                                 patch["internal_coordinates"][site_index]))

    n_cells = len(cell_records)
    n_vertices = 64 * n_cells
    edge_pairs = []
    edge_weights = []
    edge_types = []

    def add_edge(a, b, weight, kind):
        if a == b:
            raise ArithmeticError("self-loop generated")
        if a > b:
            a, b = b, a
        edge_pairs.append((a, b))
        edge_weights.append(float(weight))
        edge_types.append(kind)

    # Q6 graph inside every local fibre.
    for cell in range(n_cells):
        offset = 64 * cell
        for u, v, _axis in q6_edges:
            add_edge(offset + u, offset + v, intra_weight, "q6_fibre")

    # Quasiperiodic lateral links, preserving the Q6 state label.
    for level, patch in enumerate(patches):
        for i, j, _axis in patch["site_edges"]:
            left = cell_index[(level, patch["integer_labels"][i])]
            right = cell_index[(level, patch["integer_labels"][j])]
            for q in range(64):
                add_edge(64 * left + q, 64 * right + q,
                         lateral_weight, "quasiperiodic_lateral")

    # Matryoshka links: the same Q6 fibre is coupled across adjacent scales.
    for level in range(len(patches) - 1):
        common = label_sets[level]
        for label in sorted(common):
            inner = cell_index[(level, label)]
            outer = cell_index[(level + 1, label)]
            for q in range(64):
                add_edge(64 * inner + q, 64 * outer + q,
                         scale_weight, "inter_scale")

    edges = np.asarray(edge_pairs, dtype=np.int64).reshape((-1, 2))
    weights = np.asarray(edge_weights, dtype=float)
    if len({tuple(e) for e in edges.tolist()}) != len(edges):
        raise ArithmeticError("duplicate lifted edge generated")
    laplacian = _weighted_laplacian(n_vertices, edges, weights)

    return {
        "radii": radii,
        "n_cells_by_level": tuple(len(p["integer_labels"]) for p in patches),
        "n_cells": n_cells,
        "n_vertices": n_vertices,
        "cell_levels": np.asarray([r[0] for r in cell_records], dtype=np.int64),
        "cell_labels": tuple(r[1] for r in cell_records),
        "physical_coordinates": np.asarray([r[2] for r in cell_records]),
        "internal_coordinates": np.asarray([r[3] for r in cell_records]),
        "edges": edges,
        "weights": weights,
        "edge_types": tuple(edge_types),
        "laplacian": laplacian,
        "q6_fibre_edges_per_cell": len(q6_edges),
        "construction": "Z4 -> R2 physical/internal cut-and-project with octagonal window",
    }
