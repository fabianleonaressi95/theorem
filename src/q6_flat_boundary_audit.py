"""Flat-connection boundary compatibility audit for the Q6 Weitzenboeck split.

This isolates the weighted Hodge-versus-rough mismatch with zero curvature.
The residual is decomposed into boundary/boundary, interior/interior and
mixed blocks; it is not used to tune either operator.
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import diags

from src.q6_six_dimensional_covariant import build_covariant_complex
from src.q6_six_dimensional_hodge_star import weighted_hodge_matrices
from src.q6_discrete_weitzenboeck import (
    build_independent_curvature_matrix,
    build_independent_rough_matrix,
)


def _fro(matrix):
    return float(np.linalg.norm(matrix.data))


def _symmetric_representation(operator, mass):
    root = diags(np.sqrt(mass), format="csr")
    invroot = diags(1.0 / np.sqrt(mass), format="csr")
    return (root @ operator @ invroot).tocsr()


def flat_boundary_compatibility_report(levels=(1, 2, 3)):
    """Compare flat weighted Hodge and rough operators by edge location."""
    rows = []
    for n in levels:
        n = int(n)
        if n < 1:
            raise ValueError("refinement levels must be positive integers")
        c = build_covariant_complex(n, flat=True)
def flat_boundary_compatibility_report(levels=(1, 2)):
    """Compare flat weighted Hodge and rough operators by edge location."""
    rows = []
    for n in levels:
        c = build_covariant_complex(int(n), flat=True)
        _m0, m1, _m2, hodge = weighted_hodge_matrices(c)
        mass = m1.diagonal()
        energy = build_independent_rough_matrix(c)
        rough = _symmetric_representation(
            diags(1.0 / mass, format="csr") @ energy, mass
        )
        curvature = build_independent_curvature_matrix(c)
        curvature_sym = _symmetric_representation(curvature, mass)
        residual = (hodge - rough).tocsr()

        boundary_edges, interior_edges = [], []
        for ei, (p, _q, direction) in enumerate(c.edges):
            if all(0 < p[k] < n for k in range(6) if k != direction):
            if all(0 < p[k] < int(n) for k in range(6) if k != direction):
                interior_edges.append(ei)
            else:
                boundary_edges.append(ei)
        boundary_dofs = np.asarray(
            [3 * e + a for e in boundary_edges for a in range(3)], dtype=int
        )
        interior_dofs = np.asarray(
            [3 * e + a for e in interior_edges for a in range(3)], dtype=int
        )

        bb = residual[boundary_dofs, :][:, boundary_dofs]
        ii = residual[interior_dofs, :][:, interior_dofs]
        bi = residual[boundary_dofs, :][:, interior_dofs]
        ib = residual[interior_dofs, :][:, boundary_dofs]
        residual_fro = _fro(residual)
        hodge_norm = max(_fro(hodge), 1.0)
        block_sq = _fro(bb)**2 + _fro(ii)**2 + _fro(bi)**2 + _fro(ib)**2
        rows.append({
            "n": n,
        hodge_norm = max(_fro(hodge), 1.0)
        block_sq = _fro(bb)**2 + _fro(ii)**2 + _fro(bi)**2 + _fro(ib)**2
        rows.append({
            "n": int(n),
            "vertices": c.vertex_count,
            "edges": c.edge_count,
            "boundary_edges": len(boundary_edges),
            "interior_edges": len(interior_edges),
            "flat_curvature_fro": _fro(curvature_sym),
            "hodge_fro": _fro(hodge),
            "rough_fro": _fro(rough),
            "flat_hodge_minus_rough_fro": residual_fro,
            "relative_flat_residual": residual_fro / hodge_norm,
            "flat_hodge_minus_rough_fro": _fro(residual),
            "relative_flat_residual": _fro(residual) / hodge_norm,
            "boundary_boundary_fro": _fro(bb),
            "interior_interior_fro": _fro(ii),
            "boundary_interior_fro": _fro(bi),
            "interior_boundary_fro": _fro(ib),
            "boundary_block_fraction_of_residual_sq":
                (_fro(bb)**2 / block_sq) if block_sq else 0.0,
            "interior_block_fraction_of_residual_sq":
                (_fro(ii)**2 / block_sq) if block_sq else 0.0,
            "mixed_block_fraction_of_residual_sq":
                ((_fro(bi)**2 + _fro(ib)**2) / block_sq) if block_sq else 0.0,
            "block_norm_square_closure_error": abs(block_sq - residual_fro**2),
            "block_norm_square_closure_error": abs(block_sq - _fro(residual)**2),
        })
    return {
        "status": "NUMERIC_FLAT_BOUNDARY_COMPATIBILITY_DIAGNOSTIC",
        "domain": "non-periodic Euclidean [0,1]^6",
        "connection": "flat SO(3) connection; curvature action should vanish",
        "comparison": "weighted cubical Hodge Laplacian versus independently assembled transported graph rough operator",
        "classification": "an edge is interior only when every transverse fixed coordinate is strictly between boundary layers",
        "rows": rows,
        "interpretation": [
            "A nonzero flat residual cannot be attributed to bundle curvature.",
            "Boundary-block concentration supports a boundary-domain mismatch; interior residual indicates a bulk stencil or metric mismatch.",
            "Fractions refer to squared Frobenius norm, not fractions of matrix entries.",
            "The block decomposition is diagnostic and does not prove a discrete Weitzenboeck identity.",
        ],
        "epistemic_limits": [
            "Finite-dimensional matrix assembly follows the declared conventions.",
            "Residuals and block localization are NUMERIC.",
            "A compatible rough operator and boundary domain remain OPEN.",
            "No continuum operator convergence, Lorentzian, Spin(1,3), or TEGR conclusion follows.",
        ],
    }
