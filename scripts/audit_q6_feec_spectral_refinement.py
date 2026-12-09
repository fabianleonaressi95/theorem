"""Low-lying generalized Hodge-1 spectrum on intrinsic Q6 square-stratum refinements.

This is a numerical diagnostic for the assembled intrinsic FEEC masses.
It does not prove spectral convergence; it reports the first eigenvalues at
successive mesh levels and records the solver residuals.
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh, splu

from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses


def generalized_hodge1_spectrum(n: int, k: int = 6):
    complex_ = build_q6_two_skeleton_refinement(n)
    M0, M1, M2 = assemble_l2_masses(complex_)
    d0, d1 = complex_.d0.astype(float), complex_.d1.astype(float)

    # Symmetric stiffness for the M1-inner-product Hodge Laplacian:
    # A = M1 d0 M0^{-1} d0^T M1 + d1^T M2 d1.
    rhs = (d0.T @ M1).toarray()
    solved = splu(M0.tocsc()).solve(rhs)
    A = (M1 @ d0 @ csr_matrix(solved) + d1.T @ M2 @ d1).tocsr()
    A = ((A + A.T) * 0.5).tocsr()

    count = min(int(k), A.shape[0] - 2)
    values, vectors = eigsh(A, k=count, M=M1, which="SM", tol=1e-9,
                            maxiter=max(5000, 20*A.shape[0]))
    order = np.argsort(values)
    values, vectors = values[order], vectors[:, order]

    residuals = []
    for j, value in enumerate(values):
        r = A @ vectors[:, j] - value * (M1 @ vectors[:, j])
        denom = np.linalg.norm(A @ vectors[:, j]) + abs(value)*np.linalg.norm(M1 @ vectors[:, j])
        residuals.append(float(np.linalg.norm(r) / max(denom, 1e-30)))

    return {
        "n": int(n),
        "cell_counts": list(complex_.cell_counts),
        "eigenvalues": [float(x) for x in values],
        "relative_generalized_residuals": residuals,
        "smallest_eigenvalue_positive": bool(values[0] > 1e-9),
        "max_relative_residual": float(max(residuals, default=0.0)),
    }


def spectral_refinement_audit(n_values=(1, 2, 3), k=6):
    rows = [generalized_hodge1_spectrum(int(n), int(k)) for n in n_values]
    return {
        "operator": "intrinsic FEEC Hodge 1-Laplacian with assembled M0,M1,M2",
        "metric": "Euclidean metric on each square stratum, h=1/n",
        "status": "finite-level generalized eigenvalue diagnostic; spectral convergence OPEN",
        "rows": rows,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(spectral_refinement_audit(), indent=2))
