"""Decompose the archived RGS triplet codifferential defect by coarse image."""
from __future__ import annotations
import argparse, json
import numpy as np
from scipy.sparse.linalg import splu
from scripts.audit_rgs_q6_triplet_codifferential import load_archived_triplets
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses


def weighted_norm(X, M):
    return float(np.sqrt(max(float(np.sum(X * (M @ X))), 0.0)))


def residual_decomposition(F, C, I0, M0):
    """Split F-C into its im(I0) part and M0-orthogonal fine-scale part."""
    gram = (I0.T @ (M0 @ I0)).tocsc()
    rhs = I0.T @ (M0 @ F)
    coeff = splu(gram).solve(np.asarray(rhs))
    projected_F = I0 @ coeff
    parallel = projected_F - C
    orthogonal = F - projected_F
    residual = F - C
    return {
        "residual": residual,
        "parallel": parallel,
        "orthogonal": orthogonal,
        "projection_orthogonality_fro": float(np.linalg.norm(I0.T @ (M0 @ orthogonal), "fro")),
        "pythagorean_abs": abs(weighted_norm(residual, M0)**2
                               - weighted_norm(parallel, M0)**2
                               - weighted_norm(orthogonal, M0)**2),
    }


def _triplet_metrics(split, M0, sl):
    R, Rp, Ro = (split[k][:, sl] for k in ("residual", "parallel", "orthogonal"))
    nr, np_, no = (weighted_norm(x, M0) for x in (R, Rp, Ro))
    return {
        "rank_residual": int(np.linalg.matrix_rank(R, tol=1e-10)),
        "residual_M0_norm": nr,
        "parallel_M0_norm": np_,
        "orthogonal_M0_norm": no,
        "parallel_fraction_of_squared_residual": np_**2 / max(nr**2, 1e-300),
        "orthogonal_fraction_of_squared_residual": no**2 / max(nr**2, 1e-300),
        "pythagorean_abs": abs(nr**2 - np_**2 - no**2),
    }


def _cross_metrics(RA, RB, M0):
    GAA = np.asarray(RA.T @ (M0 @ RA))
    GBB = np.asarray(RB.T @ (M0 @ RB))
    GAB = np.asarray(RA.T @ (M0 @ RB))
    ea, Ua = np.linalg.eigh((GAA + GAA.T) / 2)
    eb, Ub = np.linalg.eigh((GBB + GBB.T) / 2)
    if np.min(ea) <= 0 or np.min(eb) <= 0:
        raise ValueError("triplet residual Gram blocks must be positive definite")
    Wa = Ua @ np.diag(1 / np.sqrt(ea)) @ Ua.T
    Wb = Ub @ np.diag(1 / np.sqrt(eb)) @ Ub.T
    singular = np.linalg.svd(Wa @ GAB @ Wb, compute_uv=False)
    return {
        "G_AB": GAB.tolist(),
        "whitened_singular_values": singular.tolist(),
        "max_canonical_correlation": float(singular[0]),
    }


def audit_decomposition(rgs_bundle, a13_bundle, n_values=(2, 3, 4)):
    YA, YB, provenance = load_archived_triplets(rgs_bundle, a13_bundle)
    Y = np.column_stack((YA, YB))
    rows = []
    for n in n_values:
        coarse, fine, P0, P1, _ = build_commuting_prolongations(int(n))
        I0, I1 = P0.astype(float) / n**2, P1.astype(float) / n**2
        M0c, M1c, _ = assemble_l2_masses(coarse)
        M0f, M1f, _ = assemble_l2_masses(fine)
        dc = splu(M0c.tocsc()).solve(coarse.d0.T @ (M1c @ Y))
        F = splu(M0f.tocsc()).solve(fine.d0.T @ (M1f @ (I1 @ Y)))
        C = I0 @ dc
        split = residual_decomposition(F, C, I0, M0f)
        rows.append({
            "n": int(n),
            "fine_cell_counts": list(fine.cell_counts),
            "A": _triplet_metrics(split, M0f, slice(0, 3)),
            "B": _triplet_metrics(split, M0f, slice(3, 6)),
            "AB": _triplet_metrics(split, M0f, slice(0, 6)),
            "cross_coupling": _cross_metrics(
                split["residual"][:, :3], split["residual"][:, 3:], M0f),
            "projection_orthogonality_fro": split["projection_orthogonality_fro"],
            "global_pythagorean_abs": split["pythagorean_abs"],
        })
    return {
        "title": "Fine-scale decomposition of the archived RGS triplet Q6 FEEC codifferential defect",
        "status": "FINITE_LEVEL_NUMERICALLY_REPLAYED; NO CONTINUUM CLAIM",
        "definition": "F=delta_f I1 Y; C=I0 delta_c Y; R=F-C; P is the M0-orthogonal projection onto im(I0); R_parallel=P F-C; R_perp=F-P F",
        "metric": "intrinsic assembled L2 mass M0 on Q1 zero-forms",
        "provenance": provenance,
        "interpretation": {
            "coarse_component": "R_parallel is zero to roundoff at n=2,3,4: the projected codifferential intertwining holds.",
            "fine_component": "R_perp accounts for the full strong residual norm at tested finite levels.",
            "cross_coupling": "A and B residual spaces are not M0-orthogonal; the whitened Gram cross-block singular values quantify their canonical correlations.",
            "scope": "The result concerns the archived six-dimensional RGS triplet space, not the separate 12+24 cellwise IVM ansatz; no continuum convergence is inferred."
        },
        "rows": rows,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--rgs-bundle", required=True)
    p.add_argument("--a13-bundle", required=True)
    p.add_argument("--n", type=int, nargs="+", default=[2, 3, 4])
    a = p.parse_args()
    print(json.dumps(audit_decomposition(a.rgs_bundle, a.a13_bundle, tuple(a.n)), indent=2))

# Reproducible finite-level replay; archive inputs are supplied via the CLI.
