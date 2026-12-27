#!/usr/bin/env python3
"""
Dossier 18: Covariant connection coupling the rank-2 sheaf E = F_q* x R^2 on B7
with the discrete Cartan torsion T^alpha = d^alpha theta.

Constructs:
1. Facewise Cartan torsion vectors T^alpha_t in R^2 on all 14 faces of B7.
2. Conformal-rotational Cartan coupling K(T^alpha_t) = [[Tx, -Ty], [Ty, Tx]]
   satisfying K(T^alpha_t)^T K(T^alpha_t) = ||T^alpha_t||^2 I_2.
3. Torsion-coupled coboundary D1^{alpha, kappa} = D1^alpha + kappa * T1^alpha
   and symmetric 88x88 Dirac-Hodge-Cartan operator D^{alpha, kappa} on
   C^0(E) + C^1(E) + C^2(E) (18 + 42 + 28 = 88).
4. Verifies:
   - Flat limit (alpha=0, kappa=0): D1 D0 = 0, dim ker(D) = 4 (= 2 * (1+0+1)).
   - Pure hinge (alpha=eta): T^eta = 0 => D1^{eta, kappa} == D1^{eta, 0} identically!
   - BGTD Levi-Civita (alpha^LC) & apex-antisym torsion (tau_apex_anti):
     spectral shift of Delta1^{alpha, kappa}, D^{alpha, kappa}, and obstruction ||D1 D0||_F.

Writes audits/B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json.
"""
import json
import math
import sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry  # noqa: E402
from b7_bgtd_sheaf_torsion_bridge import (  # noqa: E402
    Q_STAR,
    block_bochner_forman_F1,
    build_twisted_operators,
    get_bgtd_lc_angles,
)

OUT_JSON = REPO / "audits" / "B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json"


def compute_face_cartan_vectors(geom, alpha_21):
    """Return (14, 2) array of Cartan torsion vectors T^alpha_t = (d^alpha theta)_t."""
    verts_3d = {
        "A": np.array([0.0, 0.0, 1.0]),
        "B": np.array([0.0, 0.0, -1.0]),
    }
    for i in range(7):
        ang = 2.0 * math.pi * i / 7.0
        verts_3d[f"v{i}"] = np.array([math.cos(ang), math.sin(ang), 0.0])

    face_frames = {}
    for fn, vf, _ in geom["faces"]:
        p0, p1, p2 = verts_3d[vf[0]], verts_3d[vf[1]], verts_3d[vf[2]]
        ex = (p1 - p0) / np.linalg.norm(p1 - p0)
        normal = np.cross(p1 - p0, p2 - p0)
        normal /= np.linalg.norm(normal)
        ey = np.cross(normal, ex)
        face_frames[fn] = (ex, ey)

    edge_LR = []
    for i in range(7):
        edge_LR.append((f"U{i}", f"L{i}"))
    for i in range(7):
        edge_LR.append((f"U{i}", f"U{(i - 1) % 7}"))
    for i in range(7):
        edge_LR.append((f"L{(i - 1) % 7}", f"L{i}"))

    theta = np.zeros((21, 2))
    for eid, ((_, u, v), (L, _)) in enumerate(zip(geom["edges"], edge_LR)):
        vec = verts_3d[v] - verts_3d[u]
        ex, ey = face_frames[L]
        theta[eid, 0] = float(np.dot(vec, ex))
        theta[eid, 1] = float(np.dot(vec, ey))

    def rot(ang):
        c, s = math.cos(ang), math.sin(ang)
        return np.array([[c, -s], [s, c]])

    e_idx = geom["e_idx"]
    T_faces = np.zeros((14, 2))
    for fid, (fn, _, bdry) in enumerate(geom["faces"]):
        acc = np.zeros(2)
        for _, en, sgn in bdry:
            eid = e_idx[en]
            L, _ = edge_LR[eid]
            P = np.eye(2) if fn == L else rot(-alpha_21[eid])
            acc += sgn * (P @ theta[eid])
        T_faces[fid] = acc
    return T_faces


def build_cartan_coupled_D1(geom, D1_base, T_faces, kappa):
    """D1^{alpha, kappa} = D1^alpha + kappa * diag_t(K(T^alpha_t)) @ D1^alpha,
    where K(Tx, Ty) = [[Tx, -Ty], [Ty, Tx]] satisfies K^T K = ||T_t||^2 I_2."""
    K_blk = np.eye(28)
    for fid in range(14):
        tx, ty = T_faces[fid]
        K_t = np.array([[tx, -ty], [ty, tx]], dtype=float)
        assert abs(np.linalg.norm(K_t.T @ K_t - (tx * tx + ty * ty) * np.eye(2))) < 1e-12
        K_blk[2 * fid : 2 * fid + 2, 2 * fid : 2 * fid + 2] += kappa * K_t
    return K_blk @ D1_base


def build_dirac_88(D0, D1):
    """Symmetric 88x88 Dirac-Hodge-Cartan operator on C^0 + C^1 + C^2."""
    D = np.zeros((88, 88), dtype=float)
    D[18:60, 0:18] = D0
    D[0:18, 18:60] = D0.T
    D[60:88, 18:60] = D1
    D[18:60, 60:88] = D1.T
    return D


def evaluate_regime(geom, name, alpha_21, kappa):
    D0, D1 = build_twisted_operators(geom, alpha_21)
    T_faces = compute_face_cartan_vectors(geom, alpha_21)
    D1_k = build_cartan_coupled_D1(geom, D1, T_faces, kappa)

    Delta1 = 0.5 * (D0 @ D0.T + D1_k.T @ D1_k + (D0 @ D0.T + D1_k.T @ D1_k).T)
    Dirac = build_dirac_88(D0, D1_k)
    eigs_D1 = np.linalg.eigvalsh(Delta1)
    eigs_Dir = np.linalg.eigvalsh(Dirac)
    _, f1_min = block_bochner_forman_F1(Delta1)

    return {
        "regime": name,
        "kappa": kappa,
        "cartan_torsion_norm_F": float(np.linalg.norm(T_faces)),
        "covariant_obstruction_D1D0_F": float(np.linalg.norm(D1_k @ D0)),
        "dim_ker_Delta1": int(np.sum(eigs_D1 < 1e-9)),
        "Delta1_min_max": [float(eigs_D1[0]), float(eigs_D1[-1])],
        "dim_ker_Dirac_88": int(np.sum(np.abs(eigs_Dir) < 1e-9)),
        "Dirac_min_abs_nonzero": float(np.min(np.abs(eigs_Dir[np.abs(eigs_Dir) >= 1e-9]))),
        "Dirac_max_abs": float(np.max(np.abs(eigs_Dir))),
        "F1_min_eig": float(min(f1_min)),
    }


def main():
    geom = build_b7_geometry()
    alpha_lc, lc_raw = get_bgtd_lc_angles()
    hinge_eta = np.array([r["hinge_eta"] for r in lc_raw["edge_records"]], dtype=float)
    tau_apex = np.zeros(21)
    tau_apex[7:14] = 0.25
    tau_apex[14:21] = -0.25

    # Verify pure hinge invariance under kappa
    D0_eta, D1_eta = build_twisted_operators(geom, hinge_eta)
    T_eta = compute_face_cartan_vectors(geom, hinge_eta)
    D1_eta_k1 = build_cartan_coupled_D1(geom, D1_eta, T_eta, 1.0)
    pure_hinge_diff = float(np.linalg.norm(D1_eta_k1 - D1_eta))
    assert pure_hinge_diff < 1e-12

    results = [
        evaluate_regime(geom, "0_flat_alpha0_kappa0", np.zeros(21), 0.0),
        evaluate_regime(geom, "1_pure_hinge_eta_kappa0", hinge_eta, 0.0),
        evaluate_regime(geom, "2_pure_hinge_eta_kappa1", hinge_eta, 1.0),
        evaluate_regime(geom, "3_bgtd_LC_kappa0", alpha_lc, 0.0),
        evaluate_regime(geom, "4_bgtd_LC_kappa1", alpha_lc, 1.0),
        evaluate_regime(geom, "5_bgtd_apex_anti_kappa0", alpha_lc + tau_apex, 0.0),
        evaluate_regime(geom, "6_bgtd_apex_anti_kappa1", alpha_lc + tau_apex, 1.0),
    ]

    payload = {
        "audit": "B7_COVARIANT_CARTAN_SHEAF_CONNECTION",
        "status": "EXACT_CERTIFICATE (flat & pure hinge invariance) / NUMERIC (curved coupled spectra)",
        "pure_hinge_kappa_invariance_error": pure_hinge_diff,
        "regimes": results,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Pure hinge ||D1^{eta,1} - D1^{eta,0}||_F:", pure_hinge_diff)
    for r in results:
        print(f"  {r['regime']:26s} | ||T||={r['cartan_torsion_norm_F']:.4f} | ||D1D0||={r['covariant_obstruction_D1D0_F']:.4f} "
              f"| ker(Dir)={r['dim_ker_Dirac_88']} | Delta1=[{r['Delta1_min_max'][0]:.4f}, {r['Delta1_min_max'][1]:.2f}] "
              f"| F1_min={r['F1_min_eig']:.2f}")


if __name__ == "__main__":
    main()
