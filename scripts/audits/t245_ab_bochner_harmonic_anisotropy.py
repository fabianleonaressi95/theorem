#!/usr/bin/env python3
"""T245 Passaggi 2, 3, 4: Bochner-Forman curvature, harmonic-morphism coarse-graining,
and anisotropic Gremban dynamics comparing archive sectors A and B on Q6.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from scripts.audit_t245_fibonacci_q6_triplets import (
    EXPECTED_A13_SHA256,
    EXPECTED_RGS_SHA256,
)
from scripts.audits import rgs_q6_oh16_stabilizer_classification as base
from scripts.audits.t245_feec_ab_spectral_comparison import build_archive_hodge_operators
from src.q6_weitzenbock import block_bochner_weitzenboeck


def _fast_block_bochner(op: np.ndarray, block_size: int = 3) -> tuple[np.ndarray, np.ndarray]:
    """Exact fast block Bochner-Weitzenboeck A = B + F skipping zero off-diagonal blocks."""
    a = 0.5 * (op + op.T)
    n, d = a.shape[0] // block_size, block_size
    b = a.copy()
    for i in range(n):
        diag = np.zeros((d, d), dtype=float)
        for j in range(n):
            if i == j:
                continue
            blk = a[i * d:(i + 1) * d, j * d:(j + 1) * d]
            if not np.any(blk):
                continue
            gram = 0.5 * (blk @ blk.T + (blk @ blk.T).T)
            vals, vecs = np.linalg.eigh(gram)
            diag += (vecs * np.sqrt(np.clip(vals, 0.0, None))) @ vecs.T
        b[i * d:(i + 1) * d, i * d:(i + 1) * d] = diag
    f = np.zeros_like(a)
    for i in range(n):
        f[i * d:(i + 1) * d, i * d:(i + 1) * d] = (
            a[i * d:(i + 1) * d, i * d:(i + 1) * d]
            - b[i * d:(i + 1) * d, i * d:(i + 1) * d]
        )
    return b, f


def _sector_sheaf_operators(
    Y: np.ndarray,
    edges: np.ndarray,
    R_SO3: np.ndarray,
    D1_int: np.ndarray,
    eps_reg: float = 0.05,
) -> dict[str, object]:
    """Build degree-0 anisotropic Bochner Laplacian and degree-1 weighted Hodge Laplacian."""
    # Degree-0 anisotropic Bochner operator: M_{e} = y_e y_e^T + eps I_3, W_e = R_SO3[e]
    L0 = np.zeros((192, 192), dtype=float)
    M_edge: dict[tuple[int, int], np.ndarray] = {}
    W_edge: dict[tuple[int, int], np.ndarray] = {}
    D_list = [np.zeros((3, 3), dtype=float) for _ in range(64)]

    for eidx, (i, j) in enumerate(edges[:, :2]):
        ii, jj = int(i), int(j)
        ye = Y[eidx]
        Me = np.outer(ye, ye) + eps_reg * np.eye(3)
        ev, vec = np.linalg.eigh(Me)
        M_half = (vec * np.sqrt(ev)) @ vec.T
        Fu = M_half @ R_SO3[eidx]
        Fv = M_half

        L0[3 * ii:3 * ii + 3, 3 * ii:3 * ii + 3] += Fu.T @ Fu
        L0[3 * jj:3 * jj + 3, 3 * jj:3 * jj + 3] += Fv.T @ Fv
        L0[3 * ii:3 * ii + 3, 3 * jj:3 * jj + 3] -= Fu.T @ Fv
        L0[3 * jj:3 * jj + 3, 3 * ii:3 * ii + 3] -= Fv.T @ Fu

        M_edge[(ii, jj)] = R_SO3[eidx].T @ Me @ R_SO3[eidx]
        M_edge[(jj, ii)] = Me
        W_edge[(ii, jj)] = R_SO3[eidx]
        W_edge[(jj, ii)] = R_SO3[eidx].T
        D_list[ii] += M_edge[(ii, jj)]
        D_list[jj] += M_edge[(jj, ii)]

    sp0 = block_bochner_weitzenboeck(L0, block_size=3)
    ev_L0 = np.linalg.eigvalsh(L0)

    # Degree-1 weighted covariant Hodge Laplacian: Delta_1 = D0_w D0_w^T + D1_w^T D1_w
    w_e = np.sum(Y ** 2, axis=1) + eps_reg
    w_sqrt = np.repeat(np.sqrt(w_e), 3)
    D0_cov = np.zeros((576, 192), dtype=float)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        ii, jj = int(i), int(j)
        D0_cov[3 * eidx:3 * eidx + 3, 3 * ii:3 * ii + 3] = -R_SO3[eidx]
        D0_cov[3 * eidx:3 * eidx + 3, 3 * jj:3 * jj + 3] = np.eye(3)
    D0_w = w_sqrt[:, None] * D0_cov
    D1_w = np.kron(D1_int.astype(float), np.eye(3)) / w_sqrt[None, :]
    Delta1 = 0.5 * ((D0_w @ D0_w.T + D1_w.T @ D1_w) + (D0_w @ D0_w.T + D1_w.T @ D1_w).T)

    B1, F1 = _fast_block_bochner(Delta1, block_size=3)
    ev_B1 = np.linalg.eigvalsh(B1)
    ev_F1 = np.linalg.eigvalsh(F1)

    return {
        "L0": L0,
        "B0": sp0.bochner,
        "F0": sp0.forman,
        "L0_kernel_dim": int(np.sum(ev_L0 <= 1e-9)),
        "L0_min_eig": float(ev_L0.min()),
        "L0_max_eig": float(ev_L0.max()),
        "B0_min_eig": sp0.bochner_min_eigenvalue,
        "F0_fro": float(np.linalg.norm(sp0.forman, ord="fro")),
        "B1_min_eig": float(ev_B1.min()),
        "F1": F1,
        "F1_min_eig": float(ev_F1.min()),
        "F1_mean_eig": float(ev_F1.mean()),
        "F1_max_eig": float(ev_F1.max()),
        "F1_trace": float(np.trace(F1)),
        "F1_fro": float(np.linalg.norm(F1, ord="fro")),
        "M_edge": M_edge,
        "W_edge": W_edge,
        "D_list": D_list,
        "w_e": w_e,
    }


def _harmonic_coarse_graining(
    Z: np.ndarray,
    w_e: np.ndarray,
    edges: np.ndarray,
    kept_axes: tuple[int, int, int],
) -> dict[str, object]:
    """Project nodal signal Z (64x3) and edge-weighted walk onto Q3 macro-nodes."""
    def proj(v: int) -> int:
        out = 0
        for idx, ax in enumerate(kept_axes):
            if (v >> ax) & 1:
                out |= 1 << idx
        return out

    phi = np.array([proj(v) for v in range(64)], dtype=int)
    Z_blocks = Z.reshape(64, 9)
    macro_means = np.zeros((8, 9), dtype=float)
    intra_var = 0.0
    for y in range(8):
        mask = phi == y
        pts = Z_blocks[mask]
        macro_means[y] = np.mean(pts, axis=0)
        intra_var += float(np.sum((pts - macro_means[y]) ** 2))
    total_energy = float(np.sum(Z_blocks ** 2))

    # Weighted 64x64 scalar random walk P_fine[u, v] = w_uv / sum_w w_uw
    W64 = np.zeros((64, 64), dtype=float)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        ii, jj = int(i), int(j)
        W64[ii, jj] = float(w_e[eidx])
        W64[jj, ii] = float(w_e[eidx])
    deg = np.sum(W64, axis=1, keepdims=True)
    P_fine = W64 / deg

    # Lumped 8x8 macro-transition matrix (uniform intra-fiber average)
    P_macro = np.zeros((8, 8), dtype=float)
    for y in range(8):
        u_idx = np.nonzero(phi == y)[0]
        for yp in range(8):
            v_idx = np.nonzero(phi == yp)[0]
            P_macro[y, yp] = float(np.mean(np.sum(P_fine[np.ix_(u_idx, v_idx)], axis=1)))

    ev_macro = np.sort(np.real(np.linalg.eigvals(P_macro)))[::-1]
    return {
        "kept_axes": list(kept_axes),
        "inter_fiber_energy_fraction": 1.0 - (intra_var / total_energy),
        "P_macro_8x8": P_macro.tolist(),
        "P_macro_eigenvalues": [float(x) for x in ev_macro],
        "P_macro_spectral_gap": float(1.0 - ev_macro[1]),
    }


def _anisotropic_dynamics_audit(
    sec: dict[str, object],
    edges: np.ndarray,
    seed: int = 20261223,
) -> dict[str, object]:
    """Passaggio 4: normalized Bochner spectrum, sphere frustration, and anisotropic walk mixing."""
    B0 = sec["B0"]
    D_list = sec["D_list"]
    M_edge = sec["M_edge"]
    W_edge = sec["W_edge"]

    D_diag = np.zeros((192, 192), dtype=float)
    D_inv_sqrt_list = []
    for v in range(64):
        Dv = 0.5 * (D_list[v] + D_list[v].T)
        D_diag[3 * v:3 * v + 3, 3 * v:3 * v + 3] = Dv
        ev, vec = np.linalg.eigh(Dv)
        D_inv_sqrt_list.append((vec / np.sqrt(np.maximum(ev, 1e-12))) @ vec.T)

    ev_D, vec_D = np.linalg.eigh(D_diag)
    D_inv_sqrt = (vec_D / np.sqrt(np.maximum(ev_D, 1e-12))) @ vec_D.T
    Delta_B = 0.5 * (D_inv_sqrt @ B0 @ D_inv_sqrt + (D_inv_sqrt @ B0 @ D_inv_sqrt).T)
    ev_Delta = np.linalg.eigvalsh(Delta_B)
    nonzero_ev = ev_Delta[ev_Delta > 1e-9]

    # Sphere frustration eta_B over S^2
    rng = np.random.default_rng(seed)
    best_eta = float("inf")
    for _ in range(4):
        z0 = rng.normal(size=(64, 3))
        z0 /= np.linalg.norm(z0, axis=1, keepdims=True)

        def obj(zf: np.ndarray) -> float:
            z = zf.reshape(64, 3)
            z = z / np.linalg.norm(z, axis=1, keepdims=True)
            z1 = z.reshape(-1)
            return float((z1 @ (B0 @ z1)) / (z1 @ (D_diag @ z1) + 1e-15))

        res = minimize(obj, z0.reshape(-1), method="BFGS", options={"maxiter": 100})
        best_eta = min(best_eta, float(res.fun))

    # Anisotropic Gremban walk P_{vu} = D_v^{-1/2} M_{vu} D_v^{-1/2}
    adj: list[list[int]] = [[] for _ in range(64)]
    for i, j in edges[:, :2]:
        ii, jj = int(i), int(j)
        adj[ii].append(jj)
        adj[jj].append(ii)

    P_map = {
        (v, u): D_inv_sqrt_list[v] @ M_edge[(v, u)] @ D_inv_sqrt_list[v]
        for (v, u) in M_edge
    }

    # Simulate 60 walks from vertex 0 to antipodal vertex 63 (max 500 steps)
    hitting_times = []
    max_prob_err = 0.0
    for _ in range(60):
        v = 0
        xi = rng.normal(size=3)
        xi /= np.linalg.norm(xi)
        steps = 500
        for t in range(1, 501):
            nbrs = adj[v]
            probs = np.array([float(xi @ (P_map[(v, u)] @ xi)) for u in nbrs])
            max_prob_err = max(max_prob_err, abs(float(np.sum(probs)) - 1.0))
            probs = np.clip(probs, 0.0, None)
            probs /= np.sum(probs)
            u = nbrs[int(rng.choice(len(nbrs), p=probs))]
            xi = W_edge[(v, u)] @ xi
            v = u
            if v == 63:
                steps = t
                break
        hitting_times.append(steps)

    return {
        "normalized_B_min_eig": float(ev_Delta.min()),
        "normalized_B_spectral_gap": float(nonzero_ev[0]) if len(nonzero_ev) else 0.0,
        "normalized_B_max_eig": float(ev_Delta.max()),
        "sphere_frustration_eta_B": best_eta,
        "antipodal_mean_hitting_time": float(np.mean(hitting_times)),
        "antipodal_median_hitting_time": float(np.median(hitting_times)),
        "max_transition_prob_sum_error": max_prob_err,
    }


def run_passaggi_2_3_4(rgs_bundle: Path, a13_bundle: Path) -> dict[str, object]:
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

    _, D1_int = build_archive_hodge_operators(Adj, edges)
    B = np.zeros((192, 192), dtype=float)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        dx = X[j] - X[i]
        B[eidx, 3 * i:3 * i + 3] = dx
        B[eidx, 3 * j:3 * j + 3] = dx

    ZA = Q @ JA
    ZB = Q @ JB
    YA = B @ ZA
    YB = B @ ZB

    sec_A = _sector_sheaf_operators(YA, edges, R_SO3, D1_int)
    sec_B = _sector_sheaf_operators(YB, edges, R_SO3, D1_int)

    # Passaggio 2 summary
    passaggio2 = {
        "A": {
            k: sec_A[k]
            for k in (
                "L0_kernel_dim", "L0_min_eig", "L0_max_eig", "B0_min_eig", "F0_fro",
                "B1_min_eig", "F1_min_eig", "F1_mean_eig", "F1_max_eig", "F1_trace", "F1_fro",
            )
        },
        "B": {
            k: sec_B[k]
            for k in (
                "L0_kernel_dim", "L0_min_eig", "L0_max_eig", "B0_min_eig", "F0_fro",
                "B1_min_eig", "F1_min_eig", "F1_mean_eig", "F1_max_eig", "F1_trace", "F1_fro",
            )
        },
        "forman_F1_difference_fro": float(np.linalg.norm(sec_A["F1"] - sec_B["F1"], ord="fro")),
    }

    # Passaggio 3: harmonic coarse-graining Q6 -> Q3
    cg_A_left = _harmonic_coarse_graining(ZA, sec_A["w_e"], edges, (0, 1, 2))
    cg_B_left = _harmonic_coarse_graining(ZB, sec_B["w_e"], edges, (0, 1, 2))
    cg_A_right = _harmonic_coarse_graining(ZA, sec_A["w_e"], edges, (3, 4, 5))
    cg_B_right = _harmonic_coarse_graining(ZB, sec_B["w_e"], edges, (3, 4, 5))

    passaggio3 = {
        "Q6_to_Q3_axes_012": {
            "A": cg_A_left,
            "B": cg_B_left,
            "macro_transition_diff_fro": float(
                np.linalg.norm(np.array(cg_A_left["P_macro_8x8"]) - np.array(cg_B_left["P_macro_8x8"]), ord="fro")
            ),
        },
        "Q6_to_Q3_axes_345": {
            "A": cg_A_right,
            "B": cg_B_right,
            "macro_transition_diff_fro": float(
                np.linalg.norm(np.array(cg_A_right["P_macro_8x8"]) - np.array(cg_B_right["P_macro_8x8"]), ord="fro")
            ),
        },
    }

    # Passaggio 4: anisotropic dynamics
    dyn_A = _anisotropic_dynamics_audit(sec_A, edges)
    dyn_B = _anisotropic_dynamics_audit(sec_B, edges)
    passaggio4 = {"A": dyn_A, "B": dyn_B}

    return {
        "title": "T245 Passaggi 2, 3, 4: Bochner-Forman, Harmonic Coarse-Graining & Anisotropic Dynamics (A vs B)",
        "epistemic_classification": {
            "archive_sha256": "EXACT_CERTIFICATE",
            "bochner_forman_splitting_and_spectra": "NUMERIC",
            "harmonic_coarse_graining_Q3": "NUMERIC",
            "anisotropic_gremban_walk_and_frustration": "NUMERIC",
            "full_cheeger_theorems_4_2_to_4_4": "OPEN",
        },
        "archive_sha256": {
            "188D_FINAL_BUNDLE.zip": rgs_hash,
            "A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip": a13_hash,
        },
        "passaggio_2_bochner_forman": passaggio2,
        "passaggio_3_harmonic_coarse_graining": passaggio3,
        "passaggio_4_anisotropic_dynamics": passaggio4,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rgs-bundle", type=Path, required=True)
    ap.add_argument("--a13-bundle", type=Path, required=True)
    ap.add_argument("--output", type=Path, default=REPO / "reports" / "T245_AB_BOCHNER_HARMONIC_ANISOTROPY.json")
    args = ap.parse_args()
    res = run_passaggi_2_3_4(args.rgs_bundle, args.a13_bundle)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("Passaggio 2:", json.dumps(res["passaggio_2_bochner_forman"], indent=2))
    print("Passaggio 3 diff (012 / 345):",
          res["passaggio_3_harmonic_coarse_graining"]["Q6_to_Q3_axes_012"]["macro_transition_diff_fro"],
          res["passaggio_3_harmonic_coarse_graining"]["Q6_to_Q3_axes_345"]["macro_transition_diff_fro"])
    print("Passaggio 4:", json.dumps(res["passaggio_4_anisotropic_dynamics"], indent=2))
    print("wrote", args.output)


if __name__ == "__main__":
    main()
