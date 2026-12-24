"""Geometrically weighted diagonal Hodge star for 6D cubical Q6 refinements.

For an orthogonal uniform cubical mesh, use the primal/dual volume ratio
(*_k)_c = |c^*|/|c|. Boundary dual cells are truncated by one half in
each transverse boundary direction. The fibre metric is Euclidean.

The degree-one Hodge Laplacian is assembled from weighted adjoints and
unitarily symmetrized in the M1 inner product before spectral computation.
This is a finite-mesh DEC-style diagonal-star model, not a proof of
continuum spectral convergence.
"""
from __future__ import annotations

from math import pi, sin
import numpy as np
from scipy.sparse import diags, csr_matrix
from scipy.sparse.linalg import eigsh

from src.q6_six_dimensional_covariant import build_covariant_complex


def _dual_to_primal_weights(cells, axes, n: int, h: float, degree: int):
    """Return |dual cell|/|primal cell| for each oriented k-cell.

    axes gives the coordinate directions spanned by each cell. Every
    transverse coordinate fixed at 0 or n contributes a half dual width.
    """
    d = 6
    out = []
    for cell, span in zip(cells, axes):
        p = cell[0]
        transverse_boundary = sum(
            1 for mu in range(d) if mu not in span and p[mu] in (0, n)
        )
        out.append((h ** (d - 2 * degree)) * (0.5 ** transverse_boundary))
    return np.asarray(out, dtype=float)


def hodge_star_weights(c):
    """Scalar diagonal Hodge-star weights for degrees 0, 1, 2."""
    n = c.n
    h = 1.0 / n
    vertices, edges, faces = c.vertices, c.edges, c.faces
    w0 = _dual_to_primal_weights(
        [(p,) for p in vertices], [()] * len(vertices), n, h, 0
    )
    w1 = _dual_to_primal_weights(
        edges, [(mu,) for _p, _q, mu in edges], n, h, 1
    )
    w2 = _dual_to_primal_weights(
        faces, [(mu, nu) for _p, _p1, _p2, _p3, mu, nu in faces],
        n, h, 2
    )
    return w0, w1, w2


def weighted_hodge_matrices(c):
    """Return (M0,M1,M2,Lsym), with Lsym symmetric in ordinary l2.

    Cochain inner products are <u,v>_k = u.T M_k v. The weighted
    codifferentials are M0^-1 D0.T M1 and M1^-1 D1.T M2.
    """
    w0, w1, w2 = hodge_star_weights(c)
    m0 = diags(np.repeat(w0, 3), format="csr")
    m1 = diags(np.repeat(w1, 3), format="csr")
    m2 = diags(np.repeat(w2, 3), format="csr")
    inv0 = diags(1.0 / m0.diagonal(), format="csr")
    invsqrt1 = diags(1.0 / np.sqrt(m1.diagonal()), format="csr")
    sqrt1 = diags(np.sqrt(m1.diagonal()), format="csr")
    lower = sqrt1 @ c.d0 @ inv0 @ c.d0.T @ sqrt1
    upper = invsqrt1 @ c.d1.T @ m2 @ c.d1 @ invsqrt1
    sym = (lower + upper).tocsr()
    sym = (0.5 * (sym + sym.T)).tocsr()
    return m0, m1, m2, sym


def weighted_low_spectrum(sym: csr_matrix, k: int = 6):
    if sym.shape[0] <= 3 * k:
        vals = np.linalg.eigvalsh(sym.toarray())[:k]
    else:
        vals = np.sort(eigsh(
            sym, k=k, which="SM", return_eigenvectors=False,
            tol=2e-7, maxiter=8000,
        ))
    return [float(max(0.0, x)) for x in vals]


def weighted_refinement_report(levels=(1, 2, 3)):
    rows = []
    for n in levels:
        c = build_covariant_complex(n)
        m0, m1, m2, sym = weighted_hodge_matrices(c)
        vals = weighted_low_spectrum(sym)
        flat_complex = build_covariant_complex(n, flat=True)
        _, _, _, flat_sym = weighted_hodge_matrices(flat_complex)
        flat_vals = weighted_low_spectrum(flat_sym)
        rows.append({
            "n": n, "h": 1.0 / n,
            "vertices": c.vertex_count, "edges": c.edge_count,
            "squares": c.face_count,
            "m0_min_max": [float(m0.diagonal().min()), float(m0.diagonal().max())],
            "m1_min_max": [float(m1.diagonal().min()), float(m1.diagonal().max())],
            "m2_min_max": [float(m2.diagonal().min()), float(m2.diagonal().max())],
            "symmetry_fro": float(np.linalg.norm((sym - sym.T).data)),
            "lowest_six_weighted_eigenvalues": vals,
            "flat_connection_lowest_six_eigenvalues": flat_vals,
            "flat_expected_min_eigenvalue": float(4.0 * n*n * sin(pi/(2.0*n))**2),
            "flat_min_abs_error": float(abs(flat_vals[0] - 4.0*n*n*sin(pi/(2.0*n))**2)),
            "curved_min_shift_from_flat_min": float(vals[0] - flat_vals[0]),
            "curved_min_gap_to_pi2": float(vals[0] - pi*pi),
        })
    return {
        "status": "NUMERIC_WEIGHTED_6D_CUBICAL_HODGE_STAR",
        "star": "diagonal primal/dual volume ratio with truncated boundary dual cells",
        "inner_products": "<u,v>_k = u^T M_k v",
        "codifferentials": [
            "delta_0 = M_0^{-1} D_0^T M_1",
            "delta_1 = M_1^{-1} D_1^T M_2",
        ],
        "degree_one_laplacian": "Delta_1 = D_0 delta_0 + delta_1 D_1",
        "spectrum": "M1-self-adjoint operator via symmetric similarity transform",
        "rows": rows,
        "limits": [
            "The diagonal primal/dual volume ratio is an explicit cubical DEC choice, not a unique discretization.",
            "The boundary truncation convention is encoded cellwise and tested by weight ranges.",
            "The flat-connection lowest eigenvalue is compared with the exact product-grid value 4 n^2 sin^2(pi/(2n)); this is a mesh/boundary calibration, not a curved-field theorem.",
            "Only the lowest eigenvalue is compared between curved and flat cases; rankwise subtraction of sorted eigenvalue lists is not mode matching and is intentionally not reported.",
            "The reported eigenvalues are NUMERIC on only the stated mesh levels.",
            "No operator-norm, strong-resolvent, Mosco, or spectral convergence theorem is established.",
            "A discrete rough-Laplacian plus independent curvature-action decomposition remains OPEN.",
        ],
    }
