"""Finite-level anisotropic RGS triplet transport into Q6 FEEC.

Archives are user-supplied research artifacts: internal consistency is tested,
but historical provenance of their producers is not certified.
"""
from __future__ import annotations
import hashlib, io, zipfile
import numpy as np
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_feec_pullback_hodge_energy import _hodge_parts
from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement


def _sym(A):
    A = np.asarray(A, dtype=float)
    return (A + A.T) * 0.5


def _invsqrt_spd(G, floor=1e-12):
    w, V = np.linalg.eigh(_sym(G))
    if w.min() <= floor:
        raise ValueError(f"non-positive metric Gram: {w.min()}")
    return (V / np.sqrt(w)[None, :]) @ V.T


def anisotropy_summary(H):
    H = _sym(H)
    if H.shape != (3, 3):
        raise ValueError("expected a 3x3 quadratic form")
    mean = float(np.trace(H) / 3)
    D = H - mean * np.eye(3)
    w, V = np.linalg.eigh(H)
    return {
        "eigenvalues_ascending": w.tolist(),
        "mean_eigenvalue": mean,
        "traceless_tensor": D.tolist(),
        "tr_D2": float(np.trace(D @ D)),
        "det_D": float(np.linalg.det(D)),
        "relative_anisotropy": float(np.linalg.norm(D, "fro") /
                                     max(np.linalg.norm(H, "fro"), 1e-30)),
        "principal_axes_columns": V.tolist(),
    }


def _zip_npy(z, name):
    return np.load(io.BytesIO(z.read(name)), allow_pickle=False)


def _load_archives(rgs_path, a13_path):
    with zipfile.ZipFile(rgs_path) as z:
        A = {k: _zip_npy(z, k + ".npy") for k in ("K0", "J_A", "J_B", "J", "P_G")}
        hja = hashlib.sha256(z.read("J_A.npy")).hexdigest()
        hjb = hashlib.sha256(z.read("J_B.npy")).hexdigest()
    with zipfile.ZipFile(a13_path) as z:
        m = np.load(io.BytesIO(z.read(
            "A13_RGS_PSU_QLG_KAGGLE/RGS_PSU_all_matrices.npz")), allow_pickle=False)
        e = np.load(io.BytesIO(z.read(
            "A13_RGS_PSU_QLG_KAGGLE/RGS_PSU_fiber_connection_audit/"
            "psu_fibre_connection_matrices.npz")), allow_pickle=False)
        Q, K0b, edges = m["Q_tangent"], m["K0"], e["edges"]
        hq = hashlib.sha256(np.ascontiguousarray(Q).tobytes()).hexdigest()
    return A, Q, K0b, edges, {"J_A_sha256": hja, "J_B_sha256": hjb,
                              "Q_tangent_array_sha256": hq}


def _edge_order_matches(complex_, archived_edges):
    idx = {v: i for i, v in enumerate(complex_.vertices)}
    rows = []
    for a, b in complex_.edges:
        ia, ib = idx[a], idx[b]
        axis = next(k for k, (x, y) in enumerate(zip(a, b)) if x != y)
        rows.append((ia, ib, 5-axis))
    return np.array_equal(np.asarray(rows, dtype=int), archived_edges)


def _triplet(Y, M1, Aex, Aco, K0, J):
    G = _sym(Y.T @ (M1 @ Y))
    W = _invsqrt_spd(G)
    Hex0, Hco0 = _sym(Y.T @ (Aex @ Y)), _sym(Y.T @ (Aco @ Y))
    Hex, Hco = _sym(W @ Hex0 @ W), _sym(W @ Hco0 @ W)
    H = _sym(Hex + Hco)
    Hk0 = _sym(W @ (J.T @ K0 @ J) @ W)
    _, Vk = np.linalg.eigh(Hk0)
    _, Vf = np.linalg.eigh(H)
    return {
        "metric_gram": G.tolist(),
        "exact": anisotropy_summary(Hex),
        "coexact": anisotropy_summary(Hco),
        "total_hodge": anisotropy_summary(H),
        "K0_in_same_whitened_frame": anisotropy_summary(Hk0),
        "absolute_axis_overlap_K0_vs_FEEC": np.abs(Vk.T @ Vf).tolist(),
        "raw_exact_form": Hex0.tolist(),
        "raw_coexact_form": Hco0.tolist(),
    }


def audit_rgs_q6_anisotropic_triplets(rgs_bundle, a13_bundle, n_values=(1,2,3,4)):
    A, Q, K0b, archived_edges, hashes = _load_archives(rgs_bundle, a13_bundle)
    K0, JA, JB, J, PG = (np.asarray(A[k], dtype=float)
                          for k in ("K0", "J_A", "J_B", "J", "P_G"))
    if K0.shape != (188,188) or Q.shape != (192,188):
        raise ValueError("unexpected tangent-to-edge bridge dimensions")
    if JA.shape != (188,3) or JB.shape != (188,3) or J.shape != (188,6):
        raise ValueError("unexpected archived triplet shapes")
    if not np.allclose(K0, K0b, atol=1e-12, rtol=1e-12):
        raise ValueError("K0 differs between archives")
    if not np.allclose(J, np.column_stack((JA,JB)), atol=1e-12, rtol=1e-12):
        raise ValueError("J != [J_A | J_B]")
    coarse = build_q6_two_skeleton_refinement(1)
    edge_match = _edge_order_matches(coarse, archived_edges)
    if not edge_match:
        raise ValueError("archived edge ordering does not match FEEC")
    q_defect = float(np.linalg.norm(Q.T @ Q - np.eye(188), "fro"))
    YA, YB = Q @ JA, Q @ JB
    source = {
        "Q_column_isometry_defect": q_defect,
        "edge_order_matches_FEEC": edge_match,
        "J_A_J_B_cross_norm": float(np.linalg.norm(JA.T @ JB, "fro")),
        "P_G_J_A_norm": float(np.linalg.norm(PG @ JA, "fro")),
        "P_G_J_B_norm": float(np.linalg.norm(PG @ JB, "fro")),
        "K0_A": (JA.T @ K0 @ JA).tolist(),
        "K0_B": (JB.T @ K0 @ JB).tolist(),
        "K0_AB": (JA.T @ K0 @ JB).tolist(),
        "K0_invariance_A": float(np.linalg.norm(K0@JA-JA@(JA.T@K0@JA),"fro")),
        "K0_invariance_B": float(np.linalg.norm(K0@JB-JB@(JB.T@K0@JB),"fro")),
        "input_array_hashes": hashes,
    }
    rows = []
    for n in n_values:
        c, f, _, P1, _ = build_commuting_prolongations(int(n))
        if c.cell_counts != coarse.cell_counts:
            raise RuntimeError("coarse FEEC complex mismatch")
        I1 = P1.astype(float)/(int(n)**2)
        M0, M1, M2 = assemble_l2_masses(f)
        _, Aex, Aco = _hodge_parts(f, (M0,M1,M2))
        YA_f, YB_f = I1@YA, I1@YB
        ba = _triplet(YA_f,M1,Aex,Aco,K0,JA)
        bb = _triplet(YB_f,M1,Aex,Aco,K0,JB)
        Y6 = np.column_stack((YA_f,YB_f))
        G6 = _sym(Y6.T@(M1@Y6))
        W6 = _invsqrt_spd(G6)
        H6 = _sym(Y6.T@((Aex+Aco)@Y6))
        H6w = _sym(W6@H6@W6)
        coupling = H6w[:3,3:]
        rows.append({
            "n": int(n), "A_triplet": ba, "B_triplet": bb,
            "combined_M1_gram": G6.tolist(),
            "combined_whitened_Hodge_matrix": H6w.tolist(),
            "A_B_coupling_frobenius": float(np.linalg.norm(coupling,"fro")),
            "A_B_coupling_relative": float(np.linalg.norm(coupling,"fro")/
                                              max(np.linalg.norm(H6w,"fro"),1e-30)),
        })
    return {
        "status": "FINITE_LEVEL_ANISOTROPIC_RGS_TO_Q6_FEEC_TRANSPORT",
        "scope": ("Results conditional on supplied archives; internal consistency is "
                  "checked, historical producer provenance is not certified. "
                  "No continuum limit is claimed."),
        "bridge": "Y_A=Q_tangent J_A, Y_B=Q_tangent J_B; Q_tangent maps R^188 isometrically into Q6 edge cochains",
        "source_triplet_checks": source,
        "metric": "intrinsic Q1/Nedelec/constant-2-form assembled L2 metric",
        "normalization": "Each 3x3 form is whitened by its own FEEC M1 Gram",
        "rows": rows,
    }


if __name__ == "__main__":
    import argparse, json
    p=argparse.ArgumentParser()
    p.add_argument("--rgs-bundle",required=True)
    p.add_argument("--a13-bundle",required=True)
    p.add_argument("--n",type=int,nargs="+",default=[1,2,3,4])
    a=p.parse_args()
    print(json.dumps(audit_rgs_q6_anisotropic_triplets(
        a.rgs_bundle,a.a13_bundle,tuple(a.n)),indent=2))
