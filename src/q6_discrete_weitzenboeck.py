"""Independent discrete rough-plus-curvature Weitzenboeck diagnostic on Q6.

The weighted Hodge Laplacian, a transported graph rough energy, and a
plaquette-log curvature action are assembled independently. The latter two
are a first DEC-style proposal; boundary compatibility and an exact discrete
Weitzenboeck identity remain OPEN.
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import logm
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh

from src.q6_six_dimensional_covariant import build_covariant_complex
from src.q6_six_dimensional_hodge_star import hodge_star_weights, weighted_hodge_matrices


def _block_entries(rows, cols, vals, block_row, block_col, block):
    for a in range(3):
        for b in range(3):
            value = float(block[a, b])
            if value != 0.0:
                rows.append(3*block_row+a)
                cols.append(3*block_col+b)
                vals.append(value)


def build_independent_rough_matrix(c):
    """Positive graph energy for parallel edge-direction components."""
    h = 1.0/c.n
    _w0, w1, _w2 = hodge_star_weights(c)
    rows, cols, vals = [], [], []
    I = np.eye(3)
    for ei, (p, q, i) in enumerate(c.edges):
        for j in range(6):
            if q[j] >= c.n:
                continue
            p2 = list(p)
            p2[j] += 1
            fj = c.edge_index.get((tuple(p2), i))
            if fj is None:
                continue
            U = c.links[(q, j)]  # target(q) -> target(q)+e_j
            conductance = np.sqrt(w1[ei]*w1[fj])/(h*h)
            _block_entries(rows, cols, vals, ei, ei, conductance*I)
            _block_entries(rows, cols, vals, fj, fj, conductance*I)
            _block_entries(rows, cols, vals, fj, ei, -conductance*U)
            _block_entries(rows, cols, vals, ei, fj, -conductance*U.T)
    size = 3*c.edge_count
    return coo_matrix((vals, (rows, cols)), shape=(size, size)).tocsr()


def build_independent_curvature_matrix(c):
    """Plaquette-log curvature action, mass-self-adjoint by construction."""
    h = 1.0/c.n
    _w0, w1, _w2 = hodge_star_weights(c)
    rows, cols, vals = [], [], []
    for ei, (p, qi, i) in enumerate(c.edges):
        for j in range(6):
            if j == i or p[j] >= c.n:
                continue
            qj = list(p)
            qj[j] += 1
            qj = tuple(qj)
            ej = c.edge_index.get((p, j))
            if ej is None:
                continue
            Uj_p = c.links[(p, j)]
            Ui_p = c.links[(p, i)]
            Ui_pj = c.links[(qj, i)]
            Uj_pi = c.links[(qi, j)]
            # Column-vector composition for the path
            # p -> p+e_j -> p+e_j+e_i -> p+e_i -> p.
            hol = Ui_p.T @ Uj_pi.T @ Ui_pj @ Uj_p
            omega_ji = logm(hol)/(h*h)
            omega_ji = np.real_if_close(omega_ji, tol=1000).real
            omega_ji = 0.5*(omega_ji-omega_ji.T)
            # Input component j: target(p+e_j) -> p; apply Omega_ji;
            # output component i: p -> target(p+e_i).
            block = c.links[(p, i)] @ omega_ji @ c.links[(p, j)].T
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
    """Compare Hodge, independently assembled rough, and curvature matrices."""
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
        residual = (hodge_sym-split_sym).tocsr()
        scale = max(_fro_norm(hodge_sym), _fro_norm(split_sym), 1.0)
        # Flat-connection control: isolates rough/Hodge and boundary mismatch
        # without any bundle curvature contribution.
        flat = build_covariant_complex(int(n), flat=True)
        _fm0, fm1, _fm2, flat_hodge = weighted_hodge_matrices(flat)
        flat_mass = fm1.diagonal()
        flat_rough_energy = build_independent_rough_matrix(flat)
        flat_rough = _symmetric_representation(
            diags(1.0/flat_mass, format="csr") @ flat_rough_energy, flat_mass
        )
        flat_curvature = build_independent_curvature_matrix(flat)
        flat_curvature_sym = _symmetric_representation(flat_curvature, flat_mass)
        flat_split = (flat_rough + flat_curvature_sym).tocsr()
        flat_scale = max(_fro_norm(flat_hodge), _fro_norm(flat_split), 1.0)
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
            "flat_curvature_fro": _fro_norm(flat_curvature_sym),
            "flat_hodge_fro": _fro_norm(flat_hodge),
            "flat_rough_fro": _fro_norm(flat_rough),
            "flat_relative_split_residual": _fro_norm(flat_hodge-flat_split)/flat_scale,
            "flat_absolute_split_residual": _fro_norm(flat_hodge-flat_split),
        })
    return {
        "status": "NUMERIC_EXPLORATORY_DISCRETE_WEITZENBOECK_SPLIT",
        "domain": "non-periodic Euclidean [0,1]^6",
        "fiber": "R^3 with sampled smooth non-Abelian SO(3) links",
        "hodge_side": "weighted D0 delta0 + delta1 D1 from primal/dual volume Hodge star",
        "rough_side": "independent transported edge-direction graph energy B; operator M1^-1 B",
        "curvature_side": "independent oriented plaquette log holonomy divided by h^2, acting on 1-form direction and fibre",
        "mass_metric": "diagonal M1; all comparisons in M1-symmetric coordinates",
        "boundary_policy": "graph Neumann omission of missing neighbour pairs; curvature only where the corresponding plaquette exists",
        "rows": rows,
        "interpretation": [
            "The rough and curvature matrices are assembled independently, not defined as the Hodge residual.",
            "A small split residual would be evidence for this discretization only, not operator convergence.",
            "A large residual diagnoses incompatibility in the stencil, transport, or boundary conventions.",
            "This is exploratory and does not claim an exact discrete Weitzenboeck identity.",
        ],
        "epistemic_limits": [
            "Finite-dimensional matrix assembly is exact for the declared conventions.",
            "The comparison and eigenvalues are NUMERIC.",
            "A compatible discrete rough operator and curvature endomorphism remain OPEN.",
            "Operator-norm, strong-resolvent, Mosco, and spectral convergence remain OPEN.",
            "No Lorentzian, Spin(1,3), or TEGR conclusion follows.",
        ],
    }
