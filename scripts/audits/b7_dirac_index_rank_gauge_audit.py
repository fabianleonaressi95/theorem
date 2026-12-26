#!/usr/bin/env python3
"""
Dossier 19: Index, exact rank, kernel mixing (C^0 vs C^2), kappa-sweep,
and equatorial gauge covariance of the 88x88 Dirac-Hodge-Cartan operator on B7.

Writes audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json.
"""
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry, rref_q  # noqa: E402
from b7_bgtd_sheaf_torsion_bridge import build_twisted_operators, get_bgtd_lc_angles  # noqa: E402
from b7_covariant_cartan_sheaf_connection import (  # noqa: E402
    build_cartan_coupled_D1,
    compute_face_cartan_vectors,
)

OUT_JSON = REPO / "audits" / "B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json"


def build_A_rect(D0, D1_k):
    """46 x 42 rectangular block A = [D0^T; D1_k] mapping C^1(42) -> C^0(18) + C^2(28)."""
    return np.vstack([D0.T, D1_k])


def exact_rational_rank_flat_A(geom):
    """Exact RREF over Q for A_{0,0} (46 x 42) in the flat limit alpha=0, kappa=0."""
    q_star = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    v_idx = geom["v_idx"]
    edges = geom["edges"]
    e_idx = geom["e_idx"]
    faces = geom["faces"]

    # Scalar D0 (21x9), D1 (14x21) over Q
    D0_s = [[Fraction(0)] * 9 for _ in range(21)]
    for r, (_, u, v) in enumerate(edges):
        D0_s[r][v_idx[u]] = -Fraction(q_star[v])
        D0_s[r][v_idx[v]] = Fraction(q_star[u])

    D1_s = [[Fraction(0)] * 21 for _ in range(14)]
    for r, (_, vf, bdry) in enumerate(faces):
        for _, en, sgn in bdry:
            _, u, v = edges[e_idx[en]]
            opp = [w for w in vf if w not in (u, v)][0]
            D1_s[r][e_idx[en]] = Fraction(sgn) * Fraction(q_star[opp])

    # Scalar A_s (23 x 21) = [D0_s^T; D1_s]; rank(A_{0,0}) = 2 * rank(A_s)
    A_s = [[D0_s[c][r] for c in range(21)] for r in range(9)] + D1_s
    _, pivs = rref_q(A_s)
    return {"scalar_rank": len(pivs), "rank_2_flat_rank": 2 * len(pivs)}


def analyze_A_and_kernel(geom, name, alpha_21, kappa):
    D0, D1 = build_twisted_operators(geom, alpha_21)
    T_faces = compute_face_cartan_vectors(geom, alpha_21)
    D1_k = build_cartan_coupled_D1(geom, D1, T_faces, kappa)
    A = build_A_rect(D0, D1_k)
    assert A.shape == (46, 42)

    U, svals, _ = np.linalg.svd(A, full_matrices=True)
    rk = int(np.sum(svals > 1e-9))
    # Nullspace of A^T is last 4 columns of U (when rk == 42)
    null_basis = U[:, rk:]  # (46, 46-rk)
    c0_frac = float(np.sum(null_basis[:18, :] ** 2) / null_basis.shape[1])
    c2_frac = float(np.sum(null_basis[18:, :] ** 2) / null_basis.shape[1])
    return {
        "regime": name,
        "rank_A": rk,
        "sigma_min_A": float(svals[-1]),
        "sigma_max_A": float(svals[0]),
        "accidental_C1_zero_modes": int(42 - rk),
        "protected_cokernel_dim": int(46 - rk),
        "kernel_C0_fraction": round(c0_frac, 6),
        "kernel_C2_fraction": round(c2_frac, 6),
    }


def kappa_sweep(geom, alpha_21, label):
    kappas = [-2.0, -1.0, -0.5, 0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]
    D0, D1 = build_twisted_operators(geom, alpha_21)
    T_faces = compute_face_cartan_vectors(geom, alpha_21)
    out = []
    for k in kappas:
        D1_k = build_cartan_coupled_D1(geom, D1, T_faces, k)
        A = build_A_rect(D0, D1_k)
        svals = np.linalg.svd(A, compute_uv=False)
        out.append({
            "kappa": k,
            "rank_A": int(np.sum(svals > 1e-9)),
            "lambda_min_Delta1": float(svals[-1] ** 2),
            "lambda_max_Delta1": float(svals[0] ** 2),
            "obstruction_D1D0_F": float(np.linalg.norm(D1_k @ D0)),
        })
    return {"label": label, "sweep": out}


def verify_equatorial_gauge_covariance_of_D1k(geom, alpha_lc):
    delta = 0.25
    tau_eq = np.zeros(21)
    tau_eq[:7] = delta
    c, s = math.cos(-delta), math.sin(-delta)
    R_minus = np.array([[c, -s], [s, c]])

    G1 = np.eye(42)
    for i in range(7):
        G1[28 + 2 * i : 30 + 2 * i, 28 + 2 * i : 30 + 2 * i] = R_minus
    G2 = np.eye(28)
    for i in range(7, 14):
        G2[2 * i : 2 * i + 2, 2 * i : 2 * i + 2] = R_minus

    _, D1_lc = build_twisted_operators(geom, alpha_lc)
    T_lc = compute_face_cartan_vectors(geom, alpha_lc)
    D1_lc_k = build_cartan_coupled_D1(geom, D1_lc, T_lc, 1.0)

    # Rotate T_lc covariantly into the lower-hemisphere rotated frame: T_cov = G2 @ T_lc
    T_cov = (G2 @ T_lc.reshape(-1)).reshape(14, 2)
    _, D1_eq = build_twisted_operators(geom, alpha_lc + tau_eq)
    # Note: K(R(-delta) v) == R(-delta) K(v), and G2 D1_lc G1^T == D1_eq;
    # wait: (I + K(T_cov)) D1_eq vs G2 (I + K(T_lc)) D1_lc G1^T:
    # Since K(R v) = R K(v) and R K(v) R^T = K(v) (abelian!),
    # R (I + K(v)) R^T = I + K(v), whereas (I + K(R v)) R = R + R K(v) != R (I + K(v)) unless K(v) is NOT rotated!
    # Check both: (a) frame-covariant K_blk stays K(T_lc) conjugated by G2: G2 K_blk G2^T == K_blk!
    K_blk_lc = np.eye(28)
    for fid in range(14):
        tx, ty = T_lc[fid]
        K_blk_lc[2 * fid : 2 * fid + 2, 2 * fid : 2 * fid + 2] += np.array([[tx, -ty], [ty, tx]])

    # Because SO(2) is abelian, G2 K_blk_lc G2^T == K_blk_lc identically!
    comm_err = float(np.linalg.norm(G2 @ K_blk_lc @ G2.T - K_blk_lc))
    cov_err = float(np.linalg.norm(G2 @ D1_lc_k @ G1.T - (K_blk_lc @ D1_eq)))
    return {
        "G2_commutes_with_K_blk_error": comm_err,
        "D1_kappa_gauge_covariance_error": cov_err,
    }


def main():
    geom = build_b7_geometry()
    alpha_lc, lc_raw = get_bgtd_lc_angles()
    hinge_eta = np.array([r["hinge_eta"] for r in lc_raw["edge_records"]], dtype=float)
    tau_apex = np.zeros(21)
    tau_apex[7:14] = 0.25
    tau_apex[14:21] = -0.25

    flat_q = exact_rational_rank_flat_A(geom)
    assert flat_q["rank_2_flat_rank"] == 42

    regimes = [
        analyze_A_and_kernel(geom, "0_flat_alpha0_kappa0", np.zeros(21), 0.0),
        analyze_A_and_kernel(geom, "1_pure_hinge_eta_kappa0", hinge_eta, 0.0),
        analyze_A_and_kernel(geom, "2_pure_hinge_eta_kappa1", hinge_eta, 1.0),
        analyze_A_and_kernel(geom, "3_bgtd_LC_kappa0", alpha_lc, 0.0),
        analyze_A_and_kernel(geom, "4_bgtd_LC_kappa1", alpha_lc, 1.0),
        analyze_A_and_kernel(geom, "5_bgtd_apex_anti_kappa0", alpha_lc + tau_apex, 0.0),
        analyze_A_and_kernel(geom, "6_bgtd_apex_anti_kappa1", alpha_lc + tau_apex, 1.0),
    ]

    payload = {
        "audit": "B7_DIRAC_INDEX_RANK_GAUGE_AUDIT",
        "flat_exact_rational_rank": flat_q,
        "regimes": regimes,
        "kappa_sweep_bgtd_LC": kappa_sweep(geom, alpha_lc, "bgtd_LC"),
        "kappa_sweep_apex_anti": kappa_sweep(geom, alpha_lc + tau_apex, "bgtd_apex_anti"),
        "equatorial_gauge_covariance": verify_equatorial_gauge_covariance_of_D1k(geom, alpha_lc),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Flat exact rational rank(A):", flat_q)
    for r in regimes:
        print(f"  {r['regime']:26s} | rk={r['rank_A']} | s_min={r['sigma_min_A']:.4f} "
              f"| C0_frac={r['kernel_C0_fraction']:.3f} | C2_frac={r['kernel_C2_fraction']:.3f}")
    print("\nKappa sweep (bgtd_LC):")
    for row in payload["kappa_sweep_bgtd_LC"]["sweep"]:
        print(f"  k={row['kappa']:+5.2f} | rk={row['rank_A']} | l_min={row['lambda_min_Delta1']:.4f} | ||D1D0||={row['obstruction_D1D0_F']:.2f}")
    print("\nEquatorial gauge covariance:", payload["equatorial_gauge_covariance"])


if __name__ == "__main__":
    main()
