"""Non-tautological contract checks for finite Weitzenboeck decompositions.

The residual is always computed as L - B - R. Numerical metadata cannot prove
provenance: independence is an explicit, reviewable attestation supported by
separate builders and inputs.
"""
from __future__ import annotations
import numpy as np
from scipy.sparse import csr_matrix, issparse
from scipy.sparse.csgraph import shortest_path

_REQUIRED_PROVENANCE = (
    "connection_independent", "rough_independent", "curvature_independent",
    "assembled_before_residual", "no_residual_fit",
)

def _dense(matrix):
    return matrix.toarray() if issparse(matrix) else np.asarray(matrix, dtype=float)

def _relative_norm(a, b, floor=1.0):
    return float(np.linalg.norm(a - b) / max(np.linalg.norm(b), floor))

def assess_weitzenboeck_split(
    laplacian, rough, curvature, *, provenance, cell_adjacency=None,
    block_size=1, locality_radius=1, tolerance=1e-10,
    gauge_transform=None, gauge_transformed_operators=None,
):
    """Compute E=L-B-R and assess declared structural conditions.

    cell_adjacency is the undirected adjacency of cells/stalk blocks.
    Gauge-transformed operators are an optional (L', B', R') triple.
    """
    L, B, R = map(_dense, (laplacian, rough, curvature))
    if L.ndim != 2 or L.shape[0] != L.shape[1] or B.shape != L.shape or R.shape != L.shape:
        raise ValueError("L, B and R must be square matrices of identical shape")
    if not all(np.isfinite(x).all() for x in (L, B, R)):
        raise ValueError("operators must contain only finite entries")
    if block_size < 1 or L.shape[0] % block_size:
        raise ValueError("block_size must divide the operator dimension")

    E = L - B - R
    scale = max(np.linalg.norm(L), np.linalg.norm(B + R), 1.0)
    symmetry = float(np.linalg.norm(E - E.T) / scale)
    min_eigenvalue = None
    if E.shape[0] <= 1024 and symmetry <= tolerance:
        min_eigenvalue = float(np.linalg.eigvalsh(0.5 * (E + E.T))[0])

    provenance_checks = {key: provenance.get(key) is True for key in _REQUIRED_PROVENANCE}
    provenance_pass = all(provenance_checks.values())

    locality = None
    if cell_adjacency is not None:
        A = csr_matrix(cell_adjacency, dtype=float)
        nblocks = L.shape[0] // block_size
        if A.shape != (nblocks, nblocks):
            raise ValueError("cell_adjacency shape must match the number of blocks")
        graph = A.copy()
        graph.setdiag(0)
        graph.eliminate_zeros()
        graph = ((graph + graph.T) != 0).astype(np.int8)
        distances = shortest_path(graph, directed=False, unweighted=True)
        outside = []
        for i in range(nblocks):
            for j in range(nblocks):
                block = E[i*block_size:(i+1)*block_size, j*block_size:(j+1)*block_size]
                if np.linalg.norm(block) > tolerance:
                    d = distances[i, j]
                    if not np.isfinite(d) or d > locality_radius:
                        outside.append((i, j, None if not np.isfinite(d) else int(d)))
        locality = {"radius": int(locality_radius), "violating_block_pairs": outside, "pass": not outside}

    gauge = None
    if gauge_transform is not None or gauge_transformed_operators is not None:
        if gauge_transform is None or gauge_transformed_operators is None:
            raise ValueError("gauge transform and transformed operator triple are required together")
        G = _dense(gauge_transform)
        Lg, Bg, Rg = map(_dense, gauge_transformed_operators)
        if G.shape != L.shape or any(x.shape != L.shape for x in (Lg, Bg, Rg)):
            raise ValueError("gauge matrices must match operator dimensions")
        Eg = Lg - Bg - Rg
        gauge = {
            "orthogonality_error": _relative_norm(G.T @ G, np.eye(G.shape[0])),
            "laplacian_covariance_error": _relative_norm(Lg, G @ L @ G.T),
            "rough_covariance_error": _relative_norm(Bg, G @ B @ G.T),
            "curvature_covariance_error": _relative_norm(Rg, G @ R @ G.T),
            "residual_covariance_error": _relative_norm(Eg, G @ E @ G.T),
        }
        gauge["pass"] = all(v <= tolerance for v in gauge.values())

    return {
        "residual_definition": "E = L - B - R; computed internally, never fitted",
        "dimension": int(L.shape[0]), "block_size": int(block_size),
        "residual_frobenius": float(np.linalg.norm(E)),
        "relative_residual": float(np.linalg.norm(E) / scale),
        "residual_symmetry_relative_error": symmetry,
        "residual_symmetric": symmetry <= tolerance,
        "residual_min_eigenvalue_diagnostic": min_eigenvalue,
        "positivity_required": False,
        "provenance_checks": provenance_checks, "provenance_pass": provenance_pass,
        "locality": locality, "gauge_covariance": gauge, "tolerance": float(tolerance),
        "epistemic_warning": (
            "Passing finite-matrix checks does not prove continuum convergence, physical "
            "interpretation, or provenance; independence requires review of separate builders."
        ),
    }
