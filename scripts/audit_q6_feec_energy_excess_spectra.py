#!/usr/bin/env python3
"""Q6 FEEC energy-excess spectra on FULL Hodge eigenspaces.

Answers the open question left by the "two triplets" observation:
is the refinement energy excess G_n an anisotropy of the WHOLE
exact/coexact sectors, or only of the numerically selected 3-dim
samples?

Construction (all finite, n=1 coarse -> n fine):
    delta_X = M_{0,X}^{-1} d_{0,X}^T M_{1,X}      (codifferential)
    I_0 = P_0/n^2,  I_1 = P_1/n^2                (FEEC prolongations)
    R_n = delta_f I_1 - I_0 delta_c              (commutation defect,
                                                coarse edges -> fine verts)
    G_n = R_n^T M_{0,f} R_n                      (192x192 Gram excess)
    B_S = E_S^T G_n E_S                          for sector S

where E_S are the M1-orthonormal edge eigenvectors of the Hodge
operator A1 at lambda = 12/7 (exact sector, dim 6) and lambda = 24/13
(coexact sector, dim 15) -- the FULL eigenspaces, not the eigsh(k=6)
sample.

Outputs per refinement n: eigenvalues of B_ex (6), B_coex (15),
cross-block Frobenius norm ||E_ex^T G_n E_coex||_F, and sector totals
Tr(B_S).  Interpretation guide is in the module docstring of
T-card; numbers are NUMERICALLY VERIFIED finite computations.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import splu

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_feec_commuting_prolongation import (
    build_commuting_prolongations)


def _codifferential(complex_):
    """delta = M0^{-1} d0^T M1 as a dense (nv x ne) array."""
    M0, M1, _ = assemble_l2_masses(complex_)
    M0d = M0.toarray()
    M1d = M1.toarray()
    d0 = complex_.d0.toarray().astype(float)
    W = d0.T @ M1d                     # (nv, ne)
    lu = splu(csr_matrix(M0d).tocsc())
    return lu.solve(W)                 # (nv, ne)


def _hodge_eigenspaces(complex_):
    """M1-orthonormal eigenvectors at lambda=12/7 and 24/13."""
    M0, M1, M2 = assemble_l2_masses(complex_)
    M1d = M1.toarray()
    d0 = complex_.d0.astype(float)
    d1 = complex_.d1.astype(float)
    rhs = (d0.T @ M1).toarray()
    lu = splu(M0.tocsc())
    solved = lu.solve(rhs)
    A = (M1 @ d0 @ csr_matrix(solved)
         + d1.T @ M2 @ d1).tocsr()
    A = ((A + A.T) * 0.5).tocsr()
    Aw, XV = eigh(A.toarray(), M1d)
    out = {}
    for target in (12.0 / 7.0, 24.0 / 13.0):
        idx = [i for i in range(len(Aw)) if abs(Aw[i] - target) < 1e-6]
        E = XV[:, idx]
        # M1-orthonormalize for safety
        Gm = E.T @ M1d @ E
        w_, V_ = eigh(Gm)
        E = E @ (V_ / np.sqrt(w_))
        out[target] = E
    return out


def energy_excess(complex_c, complex_f, n):
    """G_n = R_n^T M0_f R_n on coarse edge space."""
    P0, P1, _P2 = build_commuting_prolongations(n)[2:]
    # prolongations are integer-scaled by n^2
    I0 = P0.astype(float) / (n * n)
    I1 = P1.astype(float) / (n * n)
    dc = _codifferential(complex_c)          # (64, 192)
    df = _codifferential(complex_f)          # (nv_f, ne_f)
    R = df @ I1 - I0 @ dc                    # (nv_f, 192)
    M0f, _, _ = assemble_l2_masses(complex_f)
    G = R.T @ M0f.toarray() @ R              # (192, 192)
    G = 0.5 * (G + G.T)
    return G


def run(n_values=(2, 3)):
    coarse = build_q6_two_skeleton_refinement(1)
    eig = _hodge_eigenspaces(coarse)
    Eex = eig[12.0 / 7.0]     # (192, 6)
    Eco = eig[24.0 / 13.0]    # (192, 15)
    results = []
    for n in n_values:
        fine = build_q6_two_skeleton_refinement(n)
        G = energy_excess(coarse, fine, n)
        B_ex = Eex.T @ G @ Eex
        B_co = Eco.T @ G @ Eco
        w_ex = eigh(B_ex, eigvals_only=True)
        w_co = eigh(B_co, eigvals_only=True)
        cross = float(np.linalg.norm(Eex.T @ G @ Eco, "fro"))
        results.append({
            "n": n,
            "fine_cell_counts": list(fine.cell_counts),
            "B_ex_eigenvalues": [float(x) for x in w_ex],
            "B_coexact_eigenvalues": [float(x) for x in w_co],
            "B_ex_trace": float(np.trace(B_ex)),
            "B_coexact_trace": float(np.trace(B_co)),
            "cross_block_frobenius": cross,
            "G_frobenius": float(np.linalg.norm(G, "fro")),
        })
    return {
        "eigenspace_dims": {"exact_12_7": int(Eex.shape[1]),
                            "coexact_24_13": int(Eco.shape[1])},
        "refinements": results,
        "status": ("energy-excess spectra on FULL eigenspaces; "
                   "anisotropy localization diagnostic only -- "
                   "no symmetry or Vesica identification claimed"),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
