"""M1-principal-angle audit for low generalized Hodge-1 eigenspaces.

The coarse six-dimensional low eigenspace on Q6 is transported to each
refinement by the integrated Nedelec map. We compare it with the six lowest
fine generalized eigenvectors in the fine M1 metric. This is a finite-level
subspace diagnostic, not a spectral-convergence theorem.
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh, splu

from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations


def _hodge1_eigensystem(n: int, k: int = 6):
    complex_ = build_q6_two_skeleton_refinement(n)
    M0, M1, M2 = assemble_l2_masses(complex_)
    d0, d1 = complex_.d0.astype(float), complex_.d1.astype(float)

    # A1 = M1 d0 M0^{-1} d0^T M1 + d1^T M2 d1.
    rhs = (d0.T @ M1).toarray()
    solved = splu(M0.tocsc()).solve(rhs)
    A = (M1 @ d0 @ csr_matrix(solved) + d1.T @ M2 @ d1).tocsr()
    A = ((A + A.T) * 0.5).tocsr()

    count = min(int(k), A.shape[0] - 2)
    values, vectors = eigsh(
        A, k=count, M=M1, which="SM", tol=1e-9,
        maxiter=max(5000, 20 * A.shape[0]),
    )
    order = np.argsort(values)
    values, vectors = values[order], vectors[:, order]

    residuals = []
    for j, value in enumerate(values):
        Av = A @ vectors[:, j]
        Mv = M1 @ vectors[:, j]
        residuals.append(float(
            np.linalg.norm(Av - value * Mv)
            / max(np.linalg.norm(Av) + abs(value) * np.linalg.norm(Mv), 1e-30)
        ))
    return complex_, M1, values, vectors, residuals


def _m_orthonormalize(X: np.ndarray, M) -> np.ndarray:
    gram = np.asarray(X.T @ (M @ X), dtype=float)
    gram = (gram + gram.T) * 0.5
    values, vectors = np.linalg.eigh(gram)
    if values.min(initial=np.inf) <= 1e-12:
        raise ValueError("prolongated eigenspace is rank deficient in the M1 metric")
    return X @ (vectors / np.sqrt(values)[None, :]) @ vectors.T


def compare_low_eigenspaces(n_values=(2, 3, 4), k=6):
    """Compare each fine low-k eigenspace with the transported coarse one."""
    coarse, _, _, _, _ = _hodge1_eigensystem(1, k)
    _, M1_coarse, coarse_values, coarse_vectors, coarse_residuals = _hodge1_eigensystem(1, k)
    rows = []
    for n in n_values:
        _, fine, _, P1, _ = build_commuting_prolongations(int(n))
        fine_complex, M1_fine, fine_values, fine_vectors, fine_residuals = _hodge1_eigensystem(int(n), k)

        # P1 is stored as n^2 times the actual integrated Nedelec map.
        transported = (P1.astype(float) @ coarse_vectors) / (n * n)
        Uc = _m_orthonormalize(transported, M1_fine)
        Uf = _m_orthonormalize(fine_vectors, M1_fine)

        overlap = Uf.T @ (M1_fine @ Uc)
        singular_values = np.linalg.svd(overlap, compute_uv=False)
        singular_values = np.clip(singular_values, 0.0, 1.0)
        angles = np.degrees(np.arccos(singular_values))

        rows.append({
            "n": int(n),
            "fine_cell_counts": list(fine_complex.cell_counts),
            "coarse_low_eigenvalues": [float(x) for x in coarse_values],
            "fine_low_eigenvalues": [float(x) for x in fine_values],
            "principal_angle_degrees": [float(x) for x in np.sort(angles)],
            "minimum_cosine_principal_angle": float(singular_values.min()),
            "maximum_principal_angle_degrees": float(angles.max()),
            "fine_max_relative_residual": float(max(fine_residuals, default=0.0)),
            "coarse_max_relative_residual": float(max(coarse_residuals, default=0.0)),
            "transported_rank": int(np.linalg.matrix_rank(transported, tol=1e-10)),
            "subspace_dimension": int(k),
        })

    return {
        "operator": "intrinsic FEEC generalized Hodge 1-Laplacian",
        "comparison": "M1-principal angles between fine first-k eigenspace and integrated-Nedelec image of coarse first-k eigenspace",
        "coarse_level": 1,
        "metric": "assembled intrinsic Euclidean square-stratum M1",
        "status": "finite-level eigenspace transport diagnostic; spectral convergence OPEN",
        "rows": rows,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(compare_low_eigenspaces(), indent=2))
