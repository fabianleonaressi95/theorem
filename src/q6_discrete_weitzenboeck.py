"""Independent discrete rough-plus-curvature Weitzenboeck diagnostic on Q6.

This module constructs three operators independently on the rank-three
edge-cochain space:
  (1) the weighted cubical Hodge Laplacian from D0,D1 and the diagonal DEC star;
  (2) a graph covariant rough Laplacian on edge-centred 1-form components,
      using parallel transport between neighbouring edge targets;
  (3) a curvature action from logarithms of oriented plaquette holonomies.

The rough and curvature terms are NOT defined by subtracting the Hodge
operator. The comparison is deliberately a diagnostic: the graph rough
stencil and face-holonomy curvature action are a first DEC-style choice,
not yet a proved compatible discrete Weitzenboeck pair. In particular,
natural boundary treatment and edge-centre transport may require refinement.

All matrix comparisons are made in the M1-symmetric representation.
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import logm
from scipy.sparse import coo_matrix, csr_matrix, diags
from scipy.sparse.linalg import eigsh

from src.q6_six_dimensional_covariant import build_covariant_complex
from src.q6_six_dimensional_hodge_star import (
    hodge_star_weights, weighted_hodge_matrices,
)


def _block_entries(rows, cols, vals, block_row, block_col, block):
    for a in range(3):
        for b in range(3):
            value = float(block[a, b])
            if value != 0.0:
                rows.append(3*block_row+a)
                cols.append(3*block_col+b)
                vals.append(value)


def build_independent_rough_matrix(c):
    """Build B >= 0 from transported differences between parallel i-edges.

    For fixed 1-form direction i, neighbouring edge samples are connected
    along each lattice direction j by the sampled SO(3) link at the common
    target vertex. Each pair contributes conductance times
    ||v_f - U v_e||^2. The operator is M1^{-1} B.
    """
    n, h = c.n, 1.0/c.n
    w0, w1, w2 = hodge_star_weights(c)
    rows, cols, vals = [], [], []
    for ei, (p, q, i) in enumerate(c.edges):
        for j in range(6):
            # Positive neighbour of this i-oriented edge, shifted in j.
            if q[j] >= n:
                continue
            p2 = list(p)
            p2[j] += 1
            p2 = tuple(p2)
            fj = c.edge_index.get((p2, i))
            if fj is None:
                continue
            # U maps the current edge target q to the shifted target q+e_j.
            U = c.links[(q, j)]
            conductance = np.sqrt(w1[ei]*w1[fj])/(h*h)
            I = np.eye(3)
            _block_entries(rows, cols, vals, ei, ei, conductance*I)
            _block_entries(rows, cols, vals, fj, fj, conductance*I)
            _block_entries(rows, cols, vals, fj, ei, -conductance*U)
            _block_entries(rows, cols, vals, ei, fj, -conductance*U.T)
    size = 3*c.edge_count
    return coo_matrix((vals, (rows, cols)), shape=(size, size)).tocsr()


def build_independent_curvature_matrix(c):
    """Build the 1-form curvature action from plaquette holonomy logarithms.

    For each base vertex p and ordered pair (i,j), the positively oriented
    j-then-i plaquette holonomy is logged and divided by h^2. The input
    j-edge is transported back to p, the curvature acts in the R^3 fibre,
    and the output is transported to the target of the i-edge. A square-root
    mass ratio makes the endomorphism self-adjoint in the diagonal M1 metric.
    """
    n, h = c.n, 1.0/c.n
    _w0, w1, _w2 = hodge_star_weights(c)
    rows, cols, vals = [], [], []
    I = np.eye(3)
    for ei, (p, qi, i) in enumerate(c.edges):
        for j in range(6):
            if j == i or p[j] >= n:
                continue
            qj = list(p)
            qj[j] += 1
            qj = tuple(qj)
            ej = c.edge_index.get((p, j))
            if ej is None:
                continue
            # Holonomy based at p: p --j--> p+ej --i--> p+ei+ej
            # --(-j)--> p+ei --(-i)--> p.
            Uj_p = c.links[(p, j)]
            Ui_p = c.links[(p, i)]
            Ui_pj = c.links[(qj, i)]
            Uj_pi = c.links[(qi, j)]
            hol = Ui_pj @ Uj_p @ Uj_pi.T @ Ui_p.T
            omega_ji = logm(hol)/(h*h)
            omega_ji = np.real_if_close(omega_ji, tol=1000).real
            omega_ji = 0.5*(omega_ji-omega_ji.T)
            # Map input edge-j target -> base p, apply Omega_ji, then
            # map base p -> output edge-i target.
            block = Ui_p @ omega_ji @ Uj_p.T
            block *= np.sqrt(w1[ej]/w1[ei])
            _block_entries(rows, cols, vals, ei, ej, block)
    size = 3*c.edge_count
    return coo_matrix((vals, (rows, cols)), shape=(size, size)).tocsr()


def _symmetric_representation(operator, mass_diag):
    root = diags(np.sqrt(mass_diag), format="csr")
    invroot = diags(1.0/np.sqrt(mass_diag), format="csr")
    return (root @ operator @ invroot).tocsr()


def _fro_norm(matrix):
    return float(np.linalg.norm(matrix.data))


def _smallest_eigenvalue(matrix):
    if matrix.shape[0] <= 1800:
        return float(np.linalg.eigvalsh(matrix.toarray())[0])
    return float(eigsh(matrix, k=1, which="SA", return_eigenvectors=False,
                        tol=1e-6, maxiter=10000)[0])


def discrete_weitzenboeck_report(levels=(1, 2)):
    """Compare independently assembled Hodge, rough, and curvature matrices."""
    rows = []
    for n in levels:
        c = build_covariant_complex(int(n))
        _m0, m1, _m2, hodge_sym = weighted_hodge_matrices(c)
        mass = m1.diagonal()
        rough_energy = build_independent_rough_matrix(c)
        rough_sym = _symmetric_representation(
            diags(1.0/mass, format="csr") @ rough_energy, mass
        )
        curvature = build_independent_curvature_matrix(c)
        curvature_sym = _symmetric_representation(curvature, mass)
        split_sym = (rough_sym + curvature_sym).tocsr()
        residual = (hodge_sym - split_sym).tocsr()
        scale = max(_fro_norm(hodge_sym), _fro_norm(split_sym), 1.0)
        rows.append({
            "n": int(n), "h": 1.0/int(n),
            "vertices": c.vertex_count, "edges": c.edge_count,
            "squares": c.face_count,
            "hodge_symmetry_fro": _fro_norm(hodge_sym-hodge_sym.T),
            "rough_symmetry_fro": _fro_norm(rough_sym-rough_sym.T),
            "curvature_symmetry_fro": _fro_norm(curvature_sym-curvature_sym.T),
            "rough_min_eigenvalue": _smallest_eigenvalue(rough_sym),
            "curvature_fro": _fro_norm(curvature_sym),
            "hodge_fro": _fro_norm(hodge_sym),
            "rough_plus_curvature_fro": _fro_norm(split_sym),
            "full_relative_split_residual": _fro_norm(residual)/scale,
            "full_absolute_split_residual": _fro_norm(residual),
        })
    return {
        "status": "NUMERIC_EXPLORATORY_DISCRETE_WEITZENBOECK_SPLIT",
        "domain": "non-periodic Euclidean [0,1]^6",
        "fiber": "R^3 with sampled smooth non-Abelian SO(3) links",
        "hodge_side": "weighted D0 delta0 + delta1 D1 from primal/dual volume Hodge star",
        "rough_side": "independent transported edge-direction graph energy B; operator M1^-1 B",
        "curvature_side": "independent oriented plaquette log holonomy divided by h^2, acting on 1-form direction and fibre",
        "mass_metric": "diagonal M1 from the weighted cubical Hodge star; all comparisons in M1-symmetric coordinates",
        "boundary_policy": "graph Neumann omission of missing neighbour pairs; curvature action only where the corresponding plaquette exists",
        "rows": rows,
        "interpretation": [
            "The rough and curvature matrices are assembled independently, not defined as the Hodge residual.",
            "A small split residual would be evidence for this particular discretization only; it would not prove operator convergence.",
            "A large split residual is a useful diagnostic of incompatibility in the current stencil, transport, or boundary conventions.",
            "The current implementation is exploratory and does not claim an exact discrete Weitzenboeck identity.",
        ],
        "epistemic_limits": [
            "Finite-dimensional matrix assembly is exact for the declared conventions.",
            "The comparison and eigenvalues are NUMERIC.",
            "A compatible discrete rough operator and curvature endomorphism remain OPEN.",
            "Operator-norm, strong-resolvent, Mosco, and spectral convergence remain OPEN.",
            "No Lorentzian, Spin(1,3), or TEGR conclusion follows.",
        ],
    }
