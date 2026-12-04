"""Coefficient-level feasibility audit for an IVM vector ansatz and FEEC codifferential."""
from __future__ import annotations
import numpy as np

def coefficient_intertwining_feasibility(codifferential_defect, coefficient_to_cochain, *, rtol=None):
    """Test whether a coefficient vector induces a nonzero cochain in ker(R)."""
    R = np.asarray(codifferential_defect, dtype=float)
    B = np.asarray(coefficient_to_cochain, dtype=float)
    if R.ndim != 2 or B.ndim != 2 or R.shape[1] != B.shape[0]:
        raise ValueError("R and B must be matrices with R.shape[1] == B.shape[0]")
    if not np.all(np.isfinite(R)) or not np.all(np.isfinite(B)):
        raise ValueError("R and B must contain only finite values")
    def rank_nullity(A):
        s = np.linalg.svd(A, compute_uv=False)
        if rtol is None:
            tol = max(A.shape, default=0) * np.finfo(float).eps * (s[0] if s.size else 1.0)
        else:
            if rtol < 0: raise ValueError("rtol must be nonnegative")
            tol = rtol * (s[0] if s.size else 1.0)
        rank = int(np.count_nonzero(s > tol))
        return rank, A.shape[1] - rank, float(tol)
    RB = R @ B
    rank_B, null_B, tol_B = rank_nullity(B)
    rank_RB, null_RB, tol_RB = rank_nullity(RB)
    return {
        "R_shape": list(R.shape), "B_shape": list(B.shape), "RB_shape": list(RB.shape),
        "rank_B": rank_B, "coefficient_nullity_mapping_to_zero_cochain": null_B,
        "rank_RB": rank_RB, "coefficient_nullity_satisfying_RB_zero": null_RB,
        "nonzero_cochain_solution_dimension": max(0, null_RB-null_B),
        "nonzero_cochain_solution_exists": null_RB > null_B,
        "rank_tolerances": [tol_B, tol_RB],
        "relative_commutator_frobenius": float(np.linalg.norm(RB)/max(np.linalg.norm(B),1e-30)),
    }

def q6_refinement_codifferential_baseline():
    from scripts.audit_q6_feec_pullback_hodge_energy import pullback_hodge_energy_audit
    row = pullback_hodge_energy_audit(n_values=(2,))["rows"][0]
    return {
        "refinement": "Q6 2-skeleton, 1 -> 2",
        "strong_R_relative_defect": row["strong_codifferential_intertwining_relative_defect"],
        "projected_R_relative_defect": row["projected_codifferential_intertwining_relative_defect"],
        "exact_energy_excess_frobenius": row["exact_energy_excess_frobenius"],
        "interpretation": "Strong codifferential fails on the full fine 0-form space; its M0-orthogonal projection onto im(I0) commutes to tolerance.",
    }

if __name__ == "__main__":
    import json
    print(json.dumps(q6_refinement_codifferential_baseline(), indent=2))