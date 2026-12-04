"""Measure the exact-energy refinement defect in the RGS-Q6 FEEC transport.

The diagnostic implements the finite-dimensional splitting
  ||delta_f I1 y||^2_M0f = ||I0 delta_c y||^2_M0f + ||R y||^2_M0f
when the cochain maps are mass-isometric and the codifferential remainder
R = delta_f I1 - I0 delta_c is orthogonal to the coarse 0-form image.
It reports finite-level quantities only; it is not a renormalization law.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import splu


def _sym(A):
    A = np.asarray(A, dtype=float)
    return 0.5 * (A + A.T)


def _invsqrt_spd(G, floor=1e-12):
    values, vectors = np.linalg.eigh(_sym(G))
    if values.min() <= floor:
        raise ValueError(f"non-positive metric Gram: {values.min()}")
    return (vectors / np.sqrt(values)[None, :]) @ vectors.T



def defect_structure_analysis(M0f, coarse_gram, remainder, tolerance=1e-10):
    """Analyze the triplet-restricted defect map in its natural mass metrics.

    The domain is the six-dimensional coarse triplet space with Gram G, and
    the codomain is the fine 0-cochain space with mass M0f. Thus the squared
    singular values are the eigenvalues of G^{-1/2} RY^T M0f RY G^{-1/2}.
    This is a restriction to span(Y_A,Y_B), not the rank of the full
    codifferential operator on every coarse 1-cochain.
    """
    G = _sym(coarse_gram)
    H = _sym(remainder.T @ (M0f @ remainder))
    W = _invsqrt_spd(G)
    Hwhite = _sym(W @ H @ W)
    eigenvalues, eigenvectors = np.linalg.eigh(Hwhite)
    eigenvalues = np.maximum(eigenvalues, 0.0)
    singular_values = np.sqrt(eigenvalues)
    rank_cutoff = float(tolerance * max(singular_values.max(initial=0.0), 1.0))
    rank = int(np.count_nonzero(singular_values > rank_cutoff))

    def sector_record(sl):
        Gs = _sym(G[sl, sl])
        Hs = _sym(H[sl, sl])
        Ws = _invsqrt_spd(Gs)
        Hw = _sym(Ws @ Hs @ Ws)
        vals, vecs = np.linalg.eigh(Hw)
        vals = np.maximum(vals, 0.0)
        tr = float(np.trace(Hw))
        D = Hw - (tr / 3.0) * np.eye(3)
        return {
            "defect_eigenvalues": vals.tolist(),
            "defect_singular_values": np.sqrt(vals).tolist(),
            "whitened_defect_matrix": Hw.tolist(),
            "principal_axes_columns": vecs.tolist(),
            "traceless_anisotropy_matrix": D.tolist(),
            "relative_anisotropy_frobenius_over_trace": float(
                np.linalg.norm(D, "fro") / max(abs(tr), 1e-30)),
            "tr_D2": float(np.trace(D @ D)),
            "det_D": float(np.linalg.det(D)),
            "trace": tr,
        }

    A, B = sector_record(slice(0, 3)), sector_record(slice(3, 6))
    WA = _invsqrt_spd(G[:3, :3])
    WB = _invsqrt_spd(G[3:, 3:])
    cross = WA @ H[:3, 3:] @ WB
    cross_norm = float(np.linalg.norm(cross, "fro"))
    denom = float(np.sqrt(max(A["trace"], 0.0) * max(B["trace"], 0.0)))
    return {
        "domain": "span(Y_A,Y_B), six coarse triplet columns",
        "rank_tolerance_relative": float(tolerance),
        "rank_cutoff_singular_value": rank_cutoff,
        "rank": rank,
        "singular_values_descending": singular_values[::-1].tolist(),
        "squared_singular_values_ascending": eigenvalues.tolist(),
        "joint_whitened_defect_matrix": Hwhite.tolist(),
        "joint_principal_axes_columns": eigenvectors.tolist(),
        "A": A,
        "B": B,
        "A_B_cross_block_whitened_frobenius": cross_norm,
        "A_B_cross_block_relative_geometric_mean_trace": float(
            cross_norm / max(denom, 1e-30)),
    }


def exact_defect_decomposition(M0c, M1c, M0f, M1f, d0c, d0f,
                               I0, I1, Yc, tolerance=1e-9):
    """Return coarse/fine exact energies and the codifferential defect.

    All matrices may be dense or scipy sparse. Yc contains coarse 1-cochains
    as columns. The metric-isometry and commuting hypotheses are measured,
    not silently assumed.
    """
    Yc = np.asarray(Yc, dtype=float)
    I0Y = I0
    I1Y = I1
    coarse_gram = _sym(Yc.T @ (M1c @ Yc))
    Yf = I1Y @ Yc
    fine_gram = _sym(Yf.T @ (M1f @ Yf))

    delta_c = splu(M0c.tocsc()).solve(np.asarray(d0c.T @ (M1c @ Yc)))
    delta_f = splu(M0f.tocsc()).solve(np.asarray(d0f.T @ (M1f @ Yf)))
    lifted_delta_c = I0Y @ delta_c
    remainder = delta_f - lifted_delta_c

    Hc = _sym(delta_c.T @ (M0c @ delta_c))
    Hf = _sym(delta_f.T @ (M0f @ delta_f))
    Hexcess = _sym(remainder.T @ (M0f @ remainder))
    cross = np.asarray(lifted_delta_c.T @ (M0f @ remainder))
    reconstructed = _sym(Hc + Hexcess)

    mass0_defect = I0Y.T @ (M0f @ I0Y) - M0c
    mass1_defect = I1Y.T @ (M1f @ I1Y) - M1c
    commuting_defect = d0f @ I0Y - I1Y @ d0c

    def dense(A):
        return A.toarray() if hasattr(A, "toarray") else np.asarray(A, dtype=float)

    def relnorm(A, B):
        A, B = dense(A), dense(B)
        return float(np.linalg.norm(A, "fro") /
                     max(np.linalg.norm(B, "fro"), 1e-30))

    gram_whitener = _invsqrt_spd(coarse_gram)
    defect_structure = defect_structure_analysis(M0f, coarse_gram, remainder)
    Hc_w = _sym(gram_whitener @ Hc @ gram_whitener)
    Hf_w = _sym(gram_whitener @ Hf @ gram_whitener)
    Hexcess_w = _sym(gram_whitener @ Hexcess @ gram_whitener)

    sectors = {}
    for name, sl in (("A", slice(0, 3)), ("B", slice(3, 6))):
        if Yc.shape[1] < 6:
            continue
        Gs = coarse_gram[sl, sl]
        W = _invsqrt_spd(Gs)
        sectors[name] = {
            "coarse_exact_eigenvalues": np.linalg.eigvalsh(W @ Hc[sl, sl] @ W).tolist(),
            "fine_exact_eigenvalues": np.linalg.eigvalsh(W @ Hf[sl, sl] @ W).tolist(),
            "defect_excess_eigenvalues": np.linalg.eigvalsh(
                W @ Hexcess[sl, sl] @ W).tolist(),
            "coarse_to_fine_trace_ratio": float(
                np.trace(W @ Hf[sl, sl] @ W) /
                max(np.trace(W @ Hc[sl, sl] @ W), 1e-30)),
            "defect_fraction_of_fine_trace": float(
                np.trace(W @ Hexcess[sl, sl] @ W) /
                max(np.trace(W @ Hf[sl, sl] @ W), 1e-30)),
        }

    return {
        "status": "FINITE_LEVEL_CODEGREE_DEFECT_DECOMPOSITION",
        "hypothesis_defects": {
            "M0_mass_isometry_relative_frobenius": relnorm(mass0_defect, M0c),
            "M1_mass_isometry_relative_frobenius": relnorm(mass1_defect, M1c),
            "d0_commuting_relative_frobenius": relnorm(
                commuting_defect, I1Y @ d0c),
        },
        "codifferential_remainder": {
            "frobenius_norm": float(np.linalg.norm(remainder, "fro")),
            "M0f_energy_frobenius": float(np.linalg.norm(Hexcess, "fro")),
            "coarse_image_orthogonality_relative": relnorm(cross, Hc),
            "exact_energy_factorization_relative": relnorm(Hf - reconstructed, Hf),
            "minimum_excess_eigenvalue": float(np.linalg.eigvalsh(Hexcess).min()),
        },
        "whitened_joint": {
            "coarse_exact_eigenvalues": np.linalg.eigvalsh(Hc_w).tolist(),
            "fine_exact_eigenvalues": np.linalg.eigvalsh(Hf_w).tolist(),
            "defect_excess_eigenvalues": np.linalg.eigvalsh(Hexcess_w).tolist(),
            "fine_over_coarse_trace": float(np.trace(Hf_w) /
                max(np.trace(Hc_w), 1e-30)),
            "defect_fraction_of_fine_trace": float(np.trace(Hexcess_w) /
                max(np.trace(Hf_w), 1e-30)),
        },
        "sectors": sectors,
        "defect_structure": defect_structure,
        "interpretation": (
            "The fine exact-energy increase is split into the lifted coarse "
            "exact energy and a positive-semidefinite codifferential-defect "
            "energy, up to measured mass-isometry/commuting/orthogonality "
            "defects. This is a geometric transport defect, not a scalar "
            "normalization factor or a continuum renormalization law."
        ),
        "raw": {
            "coarse_exact": Hc.tolist(),
            "fine_exact": Hf.tolist(),
            "defect_excess": Hexcess.tolist(),
            "coarse_metric_gram": coarse_gram.tolist(),
            "fine_metric_gram": fine_gram.tolist(),
        },
        "tolerance": float(tolerance),
        "checks_pass": bool(
            max(relnorm(mass0_defect, M0c),
                relnorm(mass1_defect, M1c),
                relnorm(commuting_defect, I1Y @ d0c),
                relnorm(cross, Hc),
                relnorm(Hf - reconstructed, Hf)) <= tolerance
            and np.linalg.eigvalsh(Hexcess).min() >= -tolerance
        ),
    }


def audit_archived_refinements(rgs_bundle, a13_bundle, n_values=(1, 2, 3, 4)):
    from scripts.audit_rgs_q6_anisotropic_triplets import _load_archives
    from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
    from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses

    archive, Q, _, _, hashes = _load_archives(rgs_bundle, a13_bundle)
    JA, JB = np.asarray(archive["J_A"], dtype=float), np.asarray(archive["J_B"], dtype=float)
    Yc = np.column_stack((Q @ JA, Q @ JB))
    coarse = build_commuting_prolongations(1)[0]
    M0c, M1c, _ = assemble_l2_masses(coarse)
    d0c = coarse.d0.astype(float)
    rows = []
    for n in n_values:
        _, fine, P0, P1, _ = build_commuting_prolongations(int(n))
        I0, I1 = P0.astype(float)/(n*n), P1.astype(float)/(n*n)
        M0f, M1f, _ = assemble_l2_masses(fine)
        row = exact_defect_decomposition(
            M0c, M1c, M0f, M1f, d0c, fine.d0.astype(float), I0, I1, Yc
        )
        row["n"] = int(n)
        row["cell_counts"] = list(fine.cell_counts)
        rows.append(row)
    return {
        "title": "RGS-Q6 exact Hodge energy: coarse lift plus codifferential defect",
        "status": "FINITE_LEVEL_ARCHIVE_REPLAY; CONTINUUM_RENORMALIZATION_OPEN",
        "archive_hashes": hashes,
        "levels": rows,
        "all_factorizations_pass": all(row["checks_pass"] for row in rows),
        "epistemic_limits": [
            "The result is conditional on the two hash-identified supplied archives.",
            "Only n=1,2,3,4 are evaluated; no asymptotic or continuum law is inferred.",
            "A defect fraction is a decomposition of the computed exact energy, not a fitted renormalization prescription.",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rgs-bundle", required=True)
    parser.add_argument("--a13-bundle", required=True)
    parser.add_argument("--n", nargs="+", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    report = audit_archived_refinements(args.rgs_bundle, args.a13_bundle, args.n)
    Path(args.output).write_text(json.dumps(report, indent=2, allow_nan=False)+"\n",
                                 encoding="utf-8")
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
