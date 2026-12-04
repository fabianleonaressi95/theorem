"""Pullback consistency audit for the Q6 FEEC Hodge-1 stiffness.

The de Rham prolongations commute and the assembled L2 masses are
isometric. This audit asks whether the two Hodge-energy summands also pull
back under the 1-form inclusion. The coexact term should commute from
d1 I1 = I2 d1 and the 2-form mass isometry. The exact/codifferential term
need not commute automatically; its defect is measured explicitly.
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import norm as sparse_norm, splu

from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses


def _hodge_parts(complex_, masses):
    M0, M1, M2 = masses
    d0, d1 = complex_.d0.astype(float), complex_.d1.astype(float)
    rhs = (d0.T @ M1).toarray()
    solved = splu(M0.tocsc()).solve(rhs)
    delta = csr_matrix(solved)
    exact = (M1 @ d0 @ delta @ d0.T @ M1).tocsr()
    coexact = (d1.T @ M2 @ d1).tocsr()
    return delta, exact, coexact


def _relative_frobenius(defect, reference):
    return float(sparse_norm(defect) / max(float(sparse_norm(reference)), 1e-30))


def pullback_hodge_energy_audit(n_values=(2, 3, 4)):
    rows = []
    for n in n_values:
        coarse, fine, P0, P1, P2 = build_commuting_prolongations(int(n))
        Mc = assemble_l2_masses(coarse)
        Mf = assemble_l2_masses(fine)
        M0c, M1c, M2c = Mc
        M0f, M1f, M2f = Mf

        I0 = P0.astype(float) / (n * n)
        I1 = P1.astype(float) / (n * n)
        I2 = P2.astype(float) / (n * n)

        delta_c, exact_c, coexact_c = _hodge_parts(coarse, Mc)
        delta_f, exact_f, coexact_f = _hodge_parts(fine, Mf)

        exact_pullback = (I1.T @ exact_f @ I1).tocsr()
        coexact_pullback = (I1.T @ coexact_f @ I1).tocsr()
        total_c = (exact_c + coexact_c).tocsr()
        total_pullback = (exact_pullback + coexact_pullback).tocsr()

        codifferential_defect = (delta_f @ I1 - I0 @ delta_c).tocsr()
        rows.append({
            "n": int(n),
            "coexact_energy_pullback_relative_defect": _relative_frobenius(
                coexact_pullback - coexact_c, coexact_c
            ),
            "exact_energy_pullback_relative_defect": _relative_frobenius(
                exact_pullback - exact_c, exact_c
            ),
            "full_hodge_energy_pullback_relative_defect": _relative_frobenius(
                total_pullback - total_c, total_c
            ),
            "codifferential_intertwining_relative_defect": _relative_frobenius(
                codifferential_defect, I0 @ delta_c
            ),
            "coarse_exact_energy_frobenius": float(sparse_norm(exact_c)),
            "coarse_coexact_energy_frobenius": float(sparse_norm(coexact_c)),
        })

    return {
        "operator": "intrinsic FEEC generalized Hodge-1 stiffness",
        "identity": "I1.T A1_fine I1 versus A1_coarse, split into exact and coexact energies",
        "expected_exact_structure": "coexact pullback follows from d1 I1=I2 d1 and I2.T M2_f I2=M2_c; codifferential intertwining is separately tested",
        "status": "finite-level variational consistency audit; global spectral convergence OPEN",
        "rows": rows,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(pullback_hodge_energy_audit(), indent=2))
