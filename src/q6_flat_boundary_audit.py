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

        complex_ = build_covariant_complex(n, flat=True)
        _m0, m1, _m2, hodge = weighted_hodge_matrices(complex_)
        mass = m1.diagonal()

        rough_energy = build_independent_rough_matrix(complex_)
        rough = _symmetric_representation(
            diags(1.0 / mass, format="csr") @ rough_energy, mass
        )
        curvature = build_independent_curvature_matrix(complex_)
        curvature_sym = _symmetric_representation(curvature, mass)
        residual = (hodge - rough).tocsr()

        boundary_edges = []
        interior_edges = []
        for edge_index, (p, q, _direction) in enumerate(complex_.edges):
            # Both endpoints must lie strictly inside the open cube.
            # Transverse-only testing incorrectly includes edges touching a face.
            is_interior = all(
                0 < p[k] < n and 0 < q[k] < n for k in range(6)
        for edge_index, (p, _q, direction) in enumerate(complex_.edges):
            is_interior = all(
                0 < p[k] < n for k in range(6) if k != direction
            )
            (interior_edges if is_interior else boundary_edges).append(edge_index)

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

        # Normalize the bulk mismatch against the Hodge operator restricted
        # to exactly the same interior principal block. This avoids comparing
        # an interior residual with a global, boundary-dominated denominator.
        hodge_ii = hodge[interior_dofs, :][:, interior_dofs]
        rough_ii = rough[interior_dofs, :][:, interior_dofs]
        interior_hodge_fro = _fro(hodge_ii)
        interior_rough_fro = _fro(rough_ii)
        interior_relative_residual = (
            _fro(ii) / max(interior_hodge_fro, 1.0)
            if interior_dofs.size else None
        )

        residual_fro = _fro(residual)
        hodge_fro = _fro(hodge)
        hodge_norm = max(hodge_fro, 1.0)
        bb_fro, ii_fro = _fro(bb), _fro(ii)
        bi_fro, ib_fro = _fro(bi), _fro(ib)
        block_sq = bb_fro**2 + ii_fro**2 + bi_fro**2 + ib_fro**2

        rows.append({
            "n": n,
            "vertices": complex_.vertex_count,
            "edges": complex_.edge_count,
            "boundary_edges": len(boundary_edges),
            "interior_edges": len(interior_edges),
            "flat_curvature_fro": _fro(curvature_sym),
            "hodge_fro": hodge_fro,
            "rough_fro": _fro(rough),
            "flat_hodge_minus_rough_fro": residual_fro,
            "relative_flat_residual": residual_fro / hodge_norm,
            "boundary_boundary_fro": bb_fro,
            "interior_interior_fro": ii_fro,
            "interior_hodge_fro": interior_hodge_fro,
            "interior_rough_fro": interior_rough_fro,
            "interior_relative_residual": interior_relative_residual,
            "interior_dof_count": int(interior_dofs.size),
            "boundary_interior_fro": bi_fro,
            "interior_boundary_fro": ib_fro,
            "boundary_block_fraction_of_residual_sq":
                bb_fro**2 / block_sq if block_sq else 0.0,
            "interior_block_fraction_of_residual_sq":
                ii_fro**2 / block_sq if block_sq else 0.0,
            "mixed_block_fraction_of_residual_sq":
                (bi_fro**2 + ib_fro**2) / block_sq if block_sq else 0.0,
            "block_norm_square_closure_error":
                abs(block_sq - residual_fro**2),
        })

    return {
        "status": "NUMERIC_FLAT_BOUNDARY_COMPATIBILITY_DIAGNOSTIC",
        "domain": "non-periodic Euclidean [0,1]^6",
        "connection": "flat SO(3) connection; curvature action should vanish",
        "comparison": (
            "weighted cubical Hodge Laplacian versus independently assembled "
            "transported graph rough operator"
        ),
        "classification": (
            "an edge is interior only when both endpoints are strictly inside "
            "the open cube in all six coordinates"
            "an edge is interior only when every transverse fixed coordinate "
            "is strictly between boundary layers"
        ),
        "rows": rows,
        "interpretation": [
            "A nonzero flat residual cannot be attributed to bundle curvature.",
            "Boundary-block concentration supports a boundary-domain mismatch; "
            "interior residual indicates a bulk stencil or metric mismatch.",
            "Fractions refer to squared Frobenius norm, not fractions of matrix entries.",
            "The block decomposition is diagnostic and does not prove a discrete "
            "Weitzenboeck identity.",
        ],
        "epistemic_limits": [
            "Finite-dimensional matrix assembly follows the declared conventions.",
            "Residuals and block localization are NUMERIC.",
            "A compatible rough operator and boundary domain remain OPEN.",
            "No continuum operator convergence, Lorentzian, Spin(1,3), or TEGR "
            "conclusion follows.",
        ],
    }
