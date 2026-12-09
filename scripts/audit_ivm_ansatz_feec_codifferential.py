"""Coefficient-level feasibility audit for an IVM vector ansatz and FEEC codifferential."""
from __future__ import annotations
import numpy as np


def coefficient_intertwining_feasibility(codifferential_defect, coefficient_to_cochain, *, rtol=None):
    """Test whether coefficients induce a nonzero Q6 cochain in ker(R).

    The local matrix is C to avoid confusing it with the repository's
    established Hodge energy operator B_k = M_k Delta_k.
    """
    R = np.asarray(codifferential_defect, dtype=float)
    C = np.asarray(coefficient_to_cochain, dtype=float)
    if R.ndim != 2 or C.ndim != 2 or R.shape[1] != C.shape[0]:
        raise ValueError("R and C must be matrices with R.shape[1] == C.shape[0]")
    if not np.all(np.isfinite(R)) or not np.all(np.isfinite(C)):
        raise ValueError("R and C must contain only finite values")

    def rank_nullity(A):
        s = np.linalg.svd(A, compute_uv=False)
        if rtol is None:
            tol = max(A.shape, default=0) * np.finfo(float).eps * (s[0] if s.size else 1.0)
        else:
            if rtol < 0:
                raise ValueError("rtol must be nonnegative")
            tol = rtol * (s[0] if s.size else 1.0)
        rank = int(np.count_nonzero(s > tol))
        return rank, A.shape[1] - rank, float(tol)

    RC = R @ C
    rank_C, null_C, tol_C = rank_nullity(C)
    rank_RC, null_RC, tol_RC = rank_nullity(RC)
    return {
        "R_shape": list(R.shape), "coefficient_to_cochain_shape": list(C.shape),
        "RC_shape": list(RC.shape), "rank_C": rank_C,
        "coefficient_nullity_mapping_to_zero_cochain": null_C,
        "rank_RC": rank_RC, "coefficient_nullity_satisfying_RC_zero": null_RC,
        "nonzero_cochain_solution_dimension": max(0, null_RC-null_C),
        "nonzero_cochain_solution_exists": null_RC > null_C,
        "rank_tolerances": [tol_C, tol_RC],
        "relative_commutator_frobenius": float(np.linalg.norm(RC)/max(np.linalg.norm(C),1e-30)),
    }


def q6_refinement_codifferential_baseline():
    from scripts.audit_q6_feec_pullback_hodge_energy import pullback_hodge_energy_audit
    row = pullback_hodge_energy_audit(n_values=(2,))["rows"][0]
    return {
        "refinement": "Q6 2-skeleton, 1 -> 2",
        "strong_R_relative_defect": row["strong_codifferential_intertwining_relative_defect"],
        "projected_R_relative_defect": row["projected_codifferential_intertwining_relative_defect"],
        "exact_energy_excess_frobenius": row["exact_energy_excess_frobenius"],
        "existing_hodge_operator": "B1 = M1 D0 M0^{-1} D0.T M1 + D1.T M2 D1",
        "interpretation": (
            "B1 is the existing symmetric Hodge energy operator on edge cochains; "
            "it is distinct from a coefficient-to-cochain map. Strong codifferential "
            "intertwining fails on the full fine space; its M0-orthogonal projection "
            "onto im(I0) commutes to tolerance."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(q6_refinement_codifferential_baseline(), indent=2))
