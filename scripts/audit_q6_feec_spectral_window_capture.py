"""Spectral-window capture audit for transported coarse Q6 FEEC low modes.

The fixed six-dimensional coarse eigenspace is compared with nested fine
spectral windows (k=6,12,24). This distinguishes a genuine loss of low-mode
capture from a too-small six-mode cutoff. The transported subspace's fine
Rayleigh-Ritz matrix and invariance residual are also reported.
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import splu

from scripts.audit_q6_feec_eigenspace_transport import (
    _hodge1_eigensystem,
    _m_orthonormalize,
)
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses


def _fine_stiffness(n: int):
    complex_ = build_q6_two_skeleton_refinement(n)
    M0, M1, M2 = assemble_l2_masses(complex_)
    d0, d1 = complex_.d0.astype(float), complex_.d1.astype(float)
    rhs = (d0.T @ M1).toarray()
    solved = splu(M0.tocsc()).solve(rhs)
    A = (M1 @ d0 @ csr_matrix(solved) + d1.T @ M2 @ d1).tocsr()
    return complex_, M1, ((A + A.T) * 0.5).tocsr()


def spectral_window_capture(n_values=(2, 3, 4), windows=(6, 12, 24), coarse_k=6):
    windows = tuple(sorted(set(int(k) for k in windows)))
    if not windows or windows[0] < coarse_k:
        raise ValueError("all fine spectral windows must be >= coarse_k")
    _, _, coarse_values, coarse_vectors, coarse_residuals = _hodge1_eigensystem(1, coarse_k)
    rows = []

    for n in n_values:
        _, _, _, P1, _ = build_commuting_prolongations(int(n))
        transported = (P1.astype(float) @ coarse_vectors) / (int(n) ** 2)
        complex_, M1, A = _fine_stiffness(int(n))
        Uc = _m_orthonormalize(transported, M1)

        max_window = min(windows[-1], A.shape[0] - 2)
        _, _, fine_values, fine_vectors, fine_residuals = _hodge1_eigensystem(int(n), max_window)
        window_rows = []
        previous_max_angle = 180.0
        monotone = True
        for k in windows:
            if k > len(fine_values):
                continue
            Uf = _m_orthonormalize(fine_vectors[:, :k], M1)
            singular = np.linalg.svd(Uf.T @ (M1 @ Uc), compute_uv=False)
            angles = np.degrees(np.arccos(np.clip(singular, 0.0, 1.0)))
            max_angle = float(np.max(angles))
            monotone = monotone and max_angle <= previous_max_angle + 1e-6
            previous_max_angle = max_angle
            window_rows.append({
                "k_fine": int(k),
                "principal_angles_degrees": [float(x) for x in np.sort(angles)],
                "maximum_principal_angle_degrees": max_angle,
                "captured_squared_norm_fraction": float(np.sum(singular**2) / coarse_k),
            })

        # Rayleigh-Ritz compression of the fine operator to the transported
        # coarse subspace. Uc is M1-orthonormal, so H is symmetric.
        H = np.asarray(Uc.T @ (A @ Uc), dtype=float)
        H = (H + H.T) * 0.5
        ritz = np.linalg.eigvalsh(H)
        residual = A @ Uc - M1 @ (Uc @ H)
        relative_invariance_residual = float(
            np.linalg.norm(residual)
            / max(np.linalg.norm(A @ Uc) + np.linalg.norm(M1 @ (Uc @ H)), 1e-30)
        )

        rows.append({
            "n": int(n),
            "fine_cell_counts": list(complex_.cell_counts),
            "coarse_eigenvalues": [float(x) for x in coarse_values],
            "fine_window_eigenvalues": [float(x) for x in fine_values],
            "windows": window_rows,
            "nested_window_max_angle_monotone": bool(monotone),
            "transported_rank": int(np.linalg.matrix_rank(transported, tol=1e-10)),
            "rayleigh_ritz_eigenvalues": [float(x) for x in ritz],
            "relative_invariance_residual": relative_invariance_residual,
            "fine_max_relative_eigen_residual": float(max(fine_residuals, default=0.0)),
            "coarse_max_relative_eigen_residual": float(max(coarse_residuals, default=0.0)),
        })

    return {
        "operator": "intrinsic FEEC generalized Hodge 1-Laplacian",
        "question": "does the transported coarse six-space enter a larger nested fine low-spectrum window?",
        "metric": "assembled intrinsic Euclidean square-stratum M1",
        "status": "finite-level spectral-window diagnostic; spectral convergence OPEN",
        "rows": rows,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(spectral_window_capture(), indent=2))
