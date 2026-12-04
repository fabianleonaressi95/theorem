"""Assembled intrinsic L2 masses and FEEC isometry checks on Q6 refinements.

Each square stratum carries its Euclidean unit-square metric scaled by h=1/n.
The local spaces are Q1 (0-forms), lowest-order tensor-product Nedelec
(1-forms), and constant 2-forms. Local Gram matrices are assembled over
all square strata, identifying shared trace DOFs globally.

This is an intrinsic stratified-complex metric model, not an embedding of
the singular Q6 2-skeleton as a smooth 6-manifold and not a convergence proof.
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import coo_matrix, csr_matrix

from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations


def assemble_l2_masses(complex_):
    n = complex_.n
    h = 1.0 / n
    nv, ne, nf = complex_.cell_counts
    vertex_id = {v: i for i, v in enumerate(complex_.vertices)}
    edge_id = {e: i for i, e in enumerate(complex_.edges)}

    m0_rows, m0_cols, m0_data = [], [], []
    m1_rows, m1_cols, m1_data = [], [], []
    m2_rows, m2_cols, m2_data = [], [], []

    local0 = (h*h/36.0) * np.array([
        [4, 2, 1, 2], [2, 4, 2, 1],
        [1, 2, 4, 2], [2, 1, 2, 4],
    ], dtype=float)
    local1 = np.array([
        [1/3, 1/6, 0, 0],
        [1/6, 1/3, 0, 0],
        [0, 0, 1/3, 1/6],
        [0, 0, 1/6, 1/3],
    ], dtype=float)
    local2 = 1.0/(h*h)

    for fid, (p00, p10, p11, p01) in enumerate(complex_.faces):
        vids = [vertex_id[p] for p in (p00, p10, p11, p01)]
        local_edges = [(p00, p10), (p01, p11), (p00, p01), (p10, p11)]
        eids, signs = [], []
        for a, b in local_edges:
            key = (a, b) if a < b else (b, a)
            eids.append(edge_id[key])
            signs.append(1.0 if (a, b) == key else -1.0)
        orient = np.asarray(signs)
        oriented1 = local1 * orient[:, None] * orient[None, :]

        for i, gi in enumerate(vids):
            for j, gj in enumerate(vids):
                val = local0[i, j]
                if val:
                    m0_rows.append(gi); m0_cols.append(gj); m0_data.append(val)
        for i, gi in enumerate(eids):
            for j, gj in enumerate(eids):
                val = oriented1[i, j]
                if val:
                    m1_rows.append(gi); m1_cols.append(gj); m1_data.append(val)
        m2_rows.append(fid); m2_cols.append(fid); m2_data.append(local2)

    M0 = coo_matrix((m0_data, (m0_rows, m0_cols)), shape=(nv, nv)).tocsr()
    M1 = coo_matrix((m1_data, (m1_rows, m1_cols)), shape=(ne, ne)).tocsr()
    M2 = coo_matrix((m2_data, (m2_rows, m2_cols)), shape=(nf, nf)).tocsr()
    return tuple(M.tocsr() for M in (M0, M1, M2))


def mass_isometry_audit(n_values=(2, 3, 4)):
    rows = []
    for n in n_values:
        coarse, fine, P0, P1, P2 = build_commuting_prolongations(int(n))
        Mc = assemble_l2_masses(coarse)
        Mf = assemble_l2_masses(fine)
        errors = []
        scales = []
        for P, m_coarse, m_fine in zip((P0, P1, P2), Mc, Mf):
            I = P.astype(float) / (n*n)
            defect = (I.T @ m_fine @ I - m_coarse).tocsr()
            errors.append(float(np.max(np.abs(defect.data))) if defect.nnz else 0.0)
            scales.append(float(np.max(np.abs(m_coarse.data))) if m_coarse.nnz else 0.0)
        rows.append({
            "n": int(n),
            "mass_shapes": [list(M.shape) for M in Mf],
            "pullback_mass_max_abs_error": errors,
            "coarse_mass_max_abs_scale": scales,
            "isometry_within_1e_10": all(e <= 1e-10 for e in errors),
        })
    return {
        "metric": "intrinsic Euclidean metric on each square stratum, h=1/n",
        "spaces": ["Q1 0-forms", "tensor-product Nedelec 1-forms", "constant 2-forms"],
        "identity_tested": "I_k.T @ M_k(fine) @ I_k = M_k(coarse), I_k=P_k/n^2",
        "status": "assembled finite-level mass isometry; global FEEC convergence open",
        "rows": rows,
        "all_isometry_checks_passed": all(r["isometry_within_1e_10"] for r in rows),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(mass_isometry_audit(), indent=2))
