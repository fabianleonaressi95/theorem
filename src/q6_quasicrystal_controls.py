"""Four-way matched-budget controls for hierarchical quasiperiodic Q6."""
from __future__ import annotations

import numpy as np
from scipy.sparse.linalg import eigsh, ArpackNoConvergence

from src.q6_quasiperiodic import (
    _weighted_laplacian,
    octagonal_cut_project_patch,
)
from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


CONDITIONS = (
    "periodic",
    "hierarchical",
    "quasiperiodic",
    "hierarchical_quasiperiodic",
)


def _periodic_cycle_edges(n: int) -> np.ndarray:
    """A translationally invariant cycle on n sites (periodic boundary)."""
    if n < 3:
        raise ValueError("periodic control requires at least three sites")
    return np.asarray([(i, (i + 1) % n) for i in range(n)], dtype=np.int64)


def _assemble_condition(patches, q6_edges, lateral_weight, scale_weight,
                        condition):
    use_quasiperiodic = condition in (
        "quasiperiodic", "hierarchical_quasiperiodic"
    )
    use_hierarchy = condition in ("hierarchical", "hierarchical_quasiperiodic")
    cell_index = {}
    labels_by_level = []
    cell_levels = []
    cell_labels = []
    physical = []
    internal = []

    for level, patch in enumerate(patches):
        labels = patch["integer_labels"]
        labels_by_level.append(set(labels))
        for site, label in enumerate(labels):
            cell_index[(level, label)] = len(cell_levels)
            cell_levels.append(level)
            cell_labels.append(label)
            physical.append(patch["physical_coordinates"][site])
            internal.append(patch["internal_coordinates"][site])

    n_cells = len(cell_levels)
    n_vertices = 64 * n_cells
    pairs, weights, kinds = [], [], []

    def add(a, b, weight, kind):
        if a == b:
            raise ArithmeticError("self-loop generated")
        if a > b:
            a, b = b, a
        pairs.append((a, b))
        weights.append(float(weight))
        kinds.append(kind)

    for cell in range(n_cells):
        offset = 64 * cell
        for u, v, _axis in q6_edges:
            add(offset + int(u), offset + int(v), 1.0, "q6_fibre")

    # Both external-support conditions receive the same total lateral
    # coupling weight at each level. The periodic control is a cycle; it is
    # not claimed to match the quasiperiodic degree sequence.
    for level, patch in enumerate(patches):
        n_sites = len(patch["integer_labels"])
        qp_edges = np.asarray(
            [(i, j) for i, j, _axis in patch["site_edges"]],
            dtype=np.int64,
        ).reshape((-1, 2))
        if use_quasiperiodic:
            support_edges = qp_edges
            edge_kind = "quasiperiodic_lateral"
            per_edge_weight = lateral_weight
        else:
            support_edges = _periodic_cycle_edges(n_sites)
            edge_kind = "periodic_lateral"
            total_budget = len(qp_edges) * lateral_weight
            per_edge_weight = total_budget / len(support_edges)

        for i, j in support_edges:
            left = cell_index[(level, patch["integer_labels"][int(i)])]
            right = cell_index[(level, patch["integer_labels"][int(j)])]
            for q in range(64):
                add(64 * left + q, 64 * right + q,
                    per_edge_weight, edge_kind)

    if use_hierarchy:
        for level in range(len(patches) - 1):
            for label in sorted(labels_by_level[level]):
                inner = cell_index[(level, label)]
                outer = cell_index[(level + 1, label)]
                for q in range(64):
                    add(64 * inner + q, 64 * outer + q,
                        scale_weight, "inter_scale")

    edges = np.asarray(pairs, dtype=np.int64).reshape((-1, 2))
    edge_weights = np.asarray(weights, dtype=float)
    if len({tuple(e) for e in edges.tolist()}) != len(edges):
        raise ArithmeticError(f"duplicate edge in {condition} condition")
    L = _weighted_laplacian(n_vertices, edges, edge_weights)

    return {
        "condition": condition,
        "n_cells": n_cells,
        "n_vertices": n_vertices,
        "n_edges": len(edges),
        "edges": edges,
        "weights": edge_weights,
        "edge_types": tuple(kinds),
        "laplacian": L,
        "cell_levels": np.asarray(cell_levels, dtype=np.int64),
        "cell_labels": tuple(cell_labels),
        "physical_coordinates": np.asarray(physical),
        "internal_coordinates": np.asarray(internal),
        "lateral_weight_budget_by_level": tuple(
            len(p["site_edges"]) * lateral_weight for p in patches
        ),
        "hierarchy_enabled": use_hierarchy,
        "quasiperiodic_support": use_quasiperiodic,
    }


def build_four_way_q6_controls(
    radii=(1.5, 2.0),
    window_radius: float = 1.0,
    integer_bound: int = 4,
    lateral_weight: float = 0.15,
    scale_weight: float = 0.10,
) -> dict:
    """Build periodic, hierarchical, quasiperiodic, and HQP controls.

    All conditions have exactly the same Q6 fibre count and vertex count.
    Periodic and quasiperiodic conditions are matched in total lateral
    coupling weight per level, not in degree sequence or lateral edge count.
    Hierarchical conditions share exactly the same inter-scale edges.
    """
    radii = tuple(float(r) for r in radii)
    if not radii or any(not np.isfinite(r) or r <= 0 for r in radii):
        raise ValueError("radii must be a nonempty sequence of positive values")
    if any(b <= a for a, b in zip(radii, radii[1:])):
        raise ValueError("radii must be strictly increasing")
    if not np.isfinite(lateral_weight) or lateral_weight < 0:
        raise ValueError("lateral_weight must be finite and nonnegative")
    if not np.isfinite(scale_weight) or scale_weight < 0:
        raise ValueError("scale_weight must be finite and nonnegative")

    patches = [
        octagonal_cut_project_patch(r, window_radius, integer_bound)
        for r in radii
    ]
    label_sets = [set(p["integer_labels"]) for p in patches]
    if any(not a.issubset(b) for a, b in zip(label_sets, label_sets[1:])):
        raise ArithmeticError("scale patches are not nested")

    q6_edges = build_q6_cochain_complex()["edges"]
    models = {
        name: _assemble_condition(
            patches, q6_edges, lateral_weight, scale_weight, name
        )
        for name in CONDITIONS
    }

    reference = models["periodic"]
    for name, model in models.items():
        if model["n_vertices"] != reference["n_vertices"]:
            raise ArithmeticError(f"vertex-count mismatch in {name}")
        if model["n_cells"] != reference["n_cells"]:
            raise ArithmeticError(f"fibre-count mismatch in {name}")
        if not np.allclose(
            model["lateral_weight_budget_by_level"],
            reference["lateral_weight_budget_by_level"],
        ):
            raise ArithmeticError(f"lateral coupling budget mismatch in {name}")

    return {
        "radii": radii,
        "n_cells_by_level": tuple(len(p["integer_labels"]) for p in patches),
        "n_cells": reference["n_cells"],
        "n_vertices": reference["n_vertices"],
        "models": models,
        "matching": {
            "same_q6_fibre_count": True,
            "same_vertex_count": True,
            "same_lateral_weight_budget_per_level": True,
            "same_degree_sequence": False,
            "same_lateral_edge_count": False,
            "same_inter_scale_edges_when_enabled": True,
        },
        "periodic_control": (
            "translationally invariant cycle support; matched total lateral "
            "weight, not degree sequence"
        ),
    }


def spectral_summary(model: dict, k: int = 12) -> dict:
    """Return low-spectrum diagnostics; exact full spectra are not claimed."""
    L = model["laplacian"]
    n = L.shape[0]
    if not isinstance(k, int) or k < 2 or k >= n:
        raise ValueError("k must satisfy 2 <= k < number of vertices")
    try:
        values = eigsh(L, k=k, which="SM", return_eigenvectors=False,
                       tol=1e-8, maxiter=max(1000, 20 * n))
        values = np.sort(np.real(values))
        converged = True
    except ArpackNoConvergence as exc:
        values = np.sort(np.real(exc.eigenvalues)) if exc.eigenvalues is not None else np.array([])
        converged = False
    return {
        "condition": model["condition"],
        "requested_eigenvalues": k,
        "returned_eigenvalues": values.tolist(),
        "converged": converged,
        "zero_mode_count_in_returned_values": int(np.sum(np.abs(values) < 1e-7)),
        "spectral_gap_estimate": (
            float(values[1]) if len(values) > 1 and abs(values[0]) < 1e-7
            else None
        ),
        "full_spectrum_computed": False,
    }
