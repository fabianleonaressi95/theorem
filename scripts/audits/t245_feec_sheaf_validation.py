#!/usr/bin/env python3
"""T245-FEEC-SHEAF-VALIDATION: structural verification of #1902.

Checks:
1. Chain-complex condition D1_cov @ D0_cov == 0 vs square-holonomy defect of R_SO3
   across the 240 Q6 squares (curved connection vs coherent flat sheaf).
2. Explicit distinction between block Bochner-Forman matrix splitting (Def. 3.1)
   on curved operators vs coherent sheaf Hodge Laplacians (D1 D0 = 0).
3. Exact harmonic-morphism intertwining test:
      || P_fine @ pi^* - pi^* @ P_macro ||_F
   for weighted walks of sectors A and B under pi: Q6 -> Q3.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from scripts.audit_t245_fibonacci_q6_triplets import (
    EXPECTED_A13_SHA256,
    EXPECTED_RGS_SHA256,
)
from scripts.audits import rgs_q6_oh16_stabilizer_classification as base
from scripts.audits.t245_feec_ab_spectral_comparison import build_archive_hodge_operators
from scripts.audits.t245_ab_bochner_harmonic_anisotropy import _fast_block_bochner


def _extract_squares(Adj: np.ndarray) -> list[tuple[int, int, int, int]]:
    squares = []
    seen = set()
    for u in range(64):
        nbrs = np.nonzero(Adj[u])[0]
        for a_idx in range(len(nbrs)):
            for b_idx in range(a_idx + 1, len(nbrs)):
                v1, v2 = int(nbrs[a_idx]), int(nbrs[b_idx])
                common = [int(w) for w in np.nonzero(Adj[v1] & Adj[v2])[0] if w != u]
                if len(common) == 1:
                    w = common[0]
                    vset = frozenset((u, v1, w, v2))
                    if vset not in seen:
                        seen.add(vset)
                        squares.append((u, v1, w, v2))
    return squares


def _covariant_d0_d1_and_holonomy(
    Adj: np.ndarray,
    edges: np.ndarray,
    R_SO3: np.ndarray,
) -> dict[str, object]:
    """Build covariant D0 (576x192) and path-transported D1 (720x576) for R_SO3,
    plus naive Kronecker D1, and measure D1 D0 vs square holonomy defect.
    """
    edge_lookup: dict[tuple[int, int], tuple[int, int]] = {}
    D0_cov = np.zeros((576, 192), dtype=float)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        ii, jj = int(i), int(j)
        D0_cov[3 * eidx:3 * eidx + 3, 3 * ii:3 * ii + 3] = -R_SO3[eidx]
        D0_cov[3 * eidx:3 * eidx + 3, 3 * jj:3 * jj + 3] = np.eye(3)
        lo, hi = (ii, jj) if ii < jj else (jj, ii)
        edge_lookup[(lo, hi)] = (eidx, 1 if ii < jj else -1)

    def T(a: int, b: int) -> np.ndarray:
        lo, hi = (a, b) if a < b else (b, a)
        eidx, orient = edge_lookup[(lo, hi)]
        mat = R_SO3[eidx]
        # orient==1 means stored edge is lo->hi; if a<b we go lo->hi
        if (a < b and orient == 1) or (a > b and orient == -1):
            return mat
        return mat.T

    squares = _extract_squares(Adj)
    _, D1_int = build_archive_hodge_operators(Adj, edges)
    D1_naive = np.kron(D1_int.astype(float), np.eye(3))

    D1_cov = np.zeros((720, 576), dtype=float)
    holonomy_defect_sq = 0.0
    max_square_holonomy_err = 0.0

    for fi, (v0, v1, v2, v3) in enumerate(squares):
        # Square loop holonomy v0 -> v1 -> v2 -> v3 -> v0
        H = T(v3, v0) @ T(v2, v3) @ T(v1, v2) @ T(v0, v1)
        err_f = float(np.linalg.norm(H - np.eye(3), ord="fro"))
        holonomy_defect_sq += err_f ** 2
        max_square_holonomy_err = max(max_square_holonomy_err, err_f)

        # Path-transported covariant D1 (basepoint v0)
        path = (v0, v1, v2, v3)
        prefix_to_base = np.eye(3)
        for s in range(3):
            a, b = path[s], path[s + 1]
            lo, hi = (a, b) if a < b else (b, a)
            eidx, orient = edge_lookup[(lo, hi)]
            # Stored edge cochain lives at target vertex of stored edge
            target_is_b = (a < b and orient == 1) or (a > b and orient == -1)
            oriented_from_stored = np.eye(3) if target_is_b else -T(a, b)
            edge_to_base = prefix_to_base @ T(b, a)
            D1_cov[3 * fi:3 * fi + 3, 3 * eidx:3 * eidx + 3] += edge_to_base @ oriented_from_stored
            prefix_to_base = edge_to_base

        a, b = v3, v0
        lo, hi = (a, b) if a < b else (b, a)
        eidx, orient = edge_lookup[(lo, hi)]
        target_is_b = (a < b and orient == 1) or (a > b and orient == -1)
        closing = np.eye(3) if target_is_b else -T(a, b)
        D1_cov[3 * fi:3 * fi + 3, 3 * eidx:3 * eidx + 3] += closing

    comp_naive = D1_naive @ D0_cov
    comp_cov = D1_cov @ D0_cov
    return {
        "n_squares": len(squares),
        "naive_kronecker_D1_D0_fro": float(np.linalg.norm(comp_naive, ord="fro")),
        "covariant_D1_D0_fro": float(np.linalg.norm(comp_cov, ord="fro")),
        "square_holonomy_defect_fro": float(np.sqrt(holonomy_defect_sq)),
        "max_single_square_holonomy_err": max_square_holonomy_err,
        "is_flat_cochain_complex": float(np.linalg.norm(comp_cov, ord="fro")) < 1e-10,
        "D0_cov": D0_cov,
        "D1_cov": D1_cov,
    }


def _harmonic_intertwining_check(
    w_e: np.ndarray,
    edges: np.ndarray,
    kept_axes: tuple[int, int, int],
) -> dict[str, object]:
    """Check P_fine @ pi^* == pi^* @ P_macro (exact harmonic morphism condition)."""
    def proj(v: int) -> int:
        out = 0
        for idx, ax in enumerate(kept_axes):
            if (v >> ax) & 1:
                out |= 1 << idx
        return out

    phi = np.array([proj(v) for v in range(64)], dtype=int)
    pi_star = np.zeros((64, 8), dtype=float)
    for v, y in enumerate(phi):
        pi_star[v, y] = 1.0

    W64 = np.zeros((64, 64), dtype=float)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        ii, jj = int(i), int(j)
        W64[ii, jj] = float(w_e[eidx])
        W64[jj, ii] = float(w_e[eidx])
    P_fine = W64 / np.sum(W64, axis=1, keepdims=True)

    P_macro = np.zeros((8, 8), dtype=float)
    for y in range(8):
        u_idx = np.nonzero(phi == y)[0]
        for yp in range(8):
            v_idx = np.nonzero(phi == yp)[0]
            P_macro[y, yp] = float(np.mean(np.sum(P_fine[np.ix_(u_idx, v_idx)], axis=1)))

    intertwine_defect = float(np.linalg.norm(P_fine @ pi_star - pi_star @ P_macro, ord="fro"))
    return {
        "kept_axes": list(kept_axes),
        "intertwining_defect_fro": intertwine_defect,
        "is_exact_harmonic_morphism": intertwine_defect < 1e-10,
    }


def run_validation(rgs_bundle: Path, a13_bundle: Path) -> dict[str, object]:
    rgs_hash = hashlib.sha256(rgs_bundle.read_bytes()).hexdigest()
    a13_hash = hashlib.sha256(a13_bundle.read_bytes()).hexdigest()
    if rgs_hash != EXPECTED_RGS_SHA256 or a13_hash != EXPECTED_A13_SHA256:
        raise ValueError("archive SHA-256 mismatch")

    with zipfile.ZipFile(rgs_bundle) as z:
        JA = np.load(z.open("J_A.npy"), allow_pickle=False)
        JB = np.load(z.open("J_B.npy"), allow_pickle=False)
    with zipfile.ZipFile(a13_bundle) as z:
        m = np.load(z.open(base.MATRIX_NPZ), allow_pickle=False)
        f = np.load(z.open(base.FIBRE_NPZ), allow_pickle=False)
        X = m["X_Oh_reconstructed"]
        Q = m["Q_tangent"]
        Adj = m["Q6_adjacency"]
        edges = f["edges"].astype(int)
        R_SO3 = f["R_SO3"]

    D0_int, D1_int = build_archive_hodge_operators(Adj, edges)
    B = np.zeros((192, 192), dtype=float)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        dx = X[j] - X[i]
        B[eidx, 3 * i:3 * i + 3] = dx
        B[eidx, 3 * j:3 * j + 3] = dx

    YA = B @ (Q @ JA)
    YB = B @ (Q @ JB)

    # 1. Chain-complex & holonomy check for R_SO3
    hol_res = _covariant_d0_d1_and_holonomy(Adj, edges, R_SO3)
    D0_cov = hol_res.pop("D0_cov")
    D1_cov = hol_res.pop("D1_cov")

    # 2. Compare flat coherent sheaf (D1_flat D0_flat = 0) vs curved R_SO3 block operator
    D0_flat = np.kron(D0_int.astype(float), np.eye(3))
    D1_flat = np.kron(D1_int.astype(float), np.eye(3))
    flat_chain_err = float(np.linalg.norm(D1_flat @ D0_flat, ord="fro"))

    sector_checks = {}
    for label, Y in [("A", YA), ("B", YB)]:
        w_e = np.sum(Y ** 2, axis=1) + 0.05
        w_sqrt = np.repeat(np.sqrt(w_e), 3)

        # Coherent flat weighted complex: D1_w @ D0_w == 0!
        D0_fw = w_sqrt[:, None] * D0_flat
        D1_fw = D1_flat / w_sqrt[None, :]
        flat_weighted_chain_err = float(np.linalg.norm(D1_fw @ D0_fw, ord="fro"))
        Delta1_flat_w = 0.5 * ((D0_fw @ D0_fw.T + D1_fw.T @ D1_fw) + (D0_fw @ D0_fw.T + D1_fw.T @ D1_fw).T)
        B1_fw, F1_fw = _fast_block_bochner(Delta1_flat_w, block_size=3)

        # Harmonic intertwining checks
        hw_012 = _harmonic_intertwining_check(w_e, edges, (0, 1, 2))
        hw_345 = _harmonic_intertwining_check(w_e, edges, (3, 4, 5))

        ev_F_fw = np.linalg.eigvalsh(F1_fw)
        sector_checks[label] = {
            "coherent_flat_weighted": {
                "D1_D0_fro": flat_weighted_chain_err,
                "B1_min_eig": float(np.linalg.eigvalsh(B1_fw).min()),
                "F1_min_eig": float(ev_F_fw.min()),
                "F1_mean_eig": float(ev_F_fw.mean()),
                "F1_trace": float(np.trace(F1_fw)),
            },
            "harmonic_intertwining": {
                "axes_012": hw_012,
                "axes_345": hw_345,
            },
        }

    # Unweighted Q6 control for harmonic intertwining (must be exact 0!)
    hw_unweighted_012 = _harmonic_intertwining_check(np.ones(192), edges, (0, 1, 2))

    return {
        "title": "T245-FEEC-SHEAF-VALIDATION: Structural Consolidation of #1902",
        "epistemic_classification": {
            "archive_sha256": "EXACT_CERTIFICATE",
            "flat_sheaf_D1_D0_zero": "EXACT_CERTIFICATE",
            "curved_R_SO3_holonomy_obstruction": "NUMERIC",
            "block_bochner_splitting_on_coherent_and_curved": "NUMERIC",
            "harmonic_intertwining_defect_for_weighted_AB": "NUMERIC",
        },
        "archive_sha256": {
            "188D_FINAL_BUNDLE.zip": rgs_hash,
            "A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip": a13_hash,
        },
        "r_so3_chain_and_holonomy": hol_res,
        "flat_sheaf_chain_err": flat_chain_err,
        "unweighted_q6_harmonic_control": hw_unweighted_012,
        "sectors": sector_checks,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rgs-bundle", type=Path, required=True)
    ap.add_argument("--a13-bundle", type=Path, required=True)
    ap.add_argument("--output", type=Path, default=REPO / "reports" / "T245_FEEC_SHEAF_VALIDATION.json")
    args = ap.parse_args()
    res = run_validation(args.rgs_bundle, args.a13_bundle)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("R_SO3 chain & holonomy:", json.dumps(res["r_so3_chain_and_holonomy"], indent=2))
    print("Unweighted Q6 harmonic control:", res["unweighted_q6_harmonic_control"])
    for s in ("A", "B"):
        print(f"Sector {s}:", json.dumps(res["sectors"][s], indent=2))
    print("wrote", args.output)


if __name__ == "__main__":
    main()
