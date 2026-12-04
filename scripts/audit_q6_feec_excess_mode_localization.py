"""Localize the FEEC fine-scale exact-energy excess on coarse low modes.

The excess Gramian G_n = R.T M0_f R is pulled back to the six-dimensional
coarse low eigenspace. Since the two coarse eigenvalue clusters are triply
degenerate, report invariant block spectra and inter-triplet coupling rather
than basis-dependent individual mode weights.
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import splu

from scripts.audit_q6_feec_eigenspace_transport import _hodge1_eigensystem
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_feec_pullback_hodge_energy import _hodge_parts


def excess_mode_localization(n_values=(2, 3, 4), coarse_k=6, cluster_size=3):
    coarse, M1c, coarse_values, X, _ = _hodge1_eigensystem(1, coarse_k)
    Mc = assemble_l2_masses(coarse)
    delta_c, exact_c, _ = _hodge_parts(coarse, Mc)
    rows = []

    for n in n_values:
        coarse_n, fine, P0, P1, _ = build_commuting_prolongations(int(n))
        if coarse_n.cell_counts != coarse.cell_counts:
            raise RuntimeError("coarse complex mismatch")
        M0c, _, _ = Mc
        M0f, M1f, _ = assemble_l2_masses(fine)
        I0 = P0.astype(float) / (n * n)
        I1 = P1.astype(float) / (n * n)

        delta_f, _, _ = _hodge_parts(fine, (M0f, M1f, assemble_l2_masses(fine)[2]))
        R = (delta_f @ I1 - I0 @ delta_c).tocsr()
        G = (R.T @ M0f @ R).toarray()
        G = (G + G.T) * 0.5

        # X is M1c-orthonormal and I1 is an M1 isometry.
        B = np.asarray(X.T @ G @ X, dtype=float)
        B = (B + B.T) * 0.5
        all_eigs = np.linalg.eigvalsh(B)
        blocks = []
        for start in range(0, coarse_k, cluster_size):
            stop = min(start + cluster_size, coarse_k)
            block = B[start:stop, start:stop]
            blocks.append({
                "mode_indices_zero_based": list(range(start, stop)),
                "coarse_eigenvalue_cluster": [
                    float(v) for v in coarse_values[start:stop]
                ],
                "excess_block_eigenvalues": [
                    float(v) for v in np.linalg.eigvalsh(block)
                ],
                "excess_block_trace": float(np.trace(block)),
                "coarse_exact_energy_block_trace": float(
                    np.trace(X[:, start:stop].T @ (exact_c @ X[:, start:stop]))
                ),
            })

        coupling = B[:cluster_size, cluster_size:]
        total_excess = float(np.trace(B))
        rows.append({
            "n": int(n),
            "excess_gram_eigenvalues": [float(v) for v in all_eigs],
            "excess_gram_min_eigenvalue": float(all_eigs.min(initial=0.0)),
            "total_excess_trace_on_coarse_low6": total_excess,
            "excess_trace_fraction_of_coarse_exact_energy": (
                total_excess / max(float(np.trace(X.T @ (exact_c @ X))), 1e-30)
            ),
            "triplet_blocks": blocks,
            "inter_triplet_coupling_frobenius": float(np.linalg.norm(coupling)),
            "inter_triplet_coupling_relative": float(
                np.linalg.norm(coupling) / max(np.linalg.norm(B), 1e-30)
            ),
        })

    return {
        "operator": "Q6 intrinsic FEEC Hodge-1 exact-energy fine-scale excess",
        "definition": "B_n = X_c.T (R_n.T M0_f R_n) X_c, R_n=delta_f I1-I0 delta_c",
        "coarse_basis": "six M1-orthonormal modes; first and second eigenvalue triplets treated as degenerate clusters",
        "status": "finite-level mode-localization diagnostic; continuum spectral convergence OPEN",
        "rows": rows,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(excess_mode_localization(), indent=2))
