"""Strong/projected Q6 FEEC codifferential defect on archived RGS triplets."""
from __future__ import annotations
import argparse, hashlib, io, json, zipfile
import numpy as np
from scipy.sparse.linalg import splu
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement


def _read_npy(zf, name):
    return np.load(io.BytesIO(zf.read(name)), allow_pickle=False)


def _edge_order_matches(complex_, archived_edges):
    index = {v: i for i, v in enumerate(complex_.vertices)}
    rows = []
    for a, b in complex_.edges:
        ia, ib = index[a], index[b]
        axis = next(k for k, (x, y) in enumerate(zip(a, b)) if x != y)
        rows.append((ia, ib, 5-axis))
    return np.array_equal(np.asarray(rows, dtype=int), archived_edges)


def load_archived_triplets(rgs_bundle, a13_bundle):
    with open(rgs_bundle, "rb") as f:
        rgs_hash = hashlib.sha256(f.read()).hexdigest()
    with open(a13_bundle, "rb") as f:
        a13_hash = hashlib.sha256(f.read()).hexdigest()
    with zipfile.ZipFile(rgs_bundle) as z:
        JA = _read_npy(z, "J_A.npy").astype(float)
        JB = _read_npy(z, "J_B.npy").astype(float)
        J = _read_npy(z, "J.npy").astype(float)
        K0 = _read_npy(z, "K0.npy").astype(float)
    with zipfile.ZipFile(a13_bundle) as z:
        matrices = np.load(io.BytesIO(z.read(
            "A13_RGS_PSU_QLG_KAGGLE/RGS_PSU_all_matrices.npz")), allow_pickle=False)
        Q = np.asarray(matrices["Q_tangent"], dtype=float)
        K0_a13 = np.asarray(matrices["K0"], dtype=float)
        edges = np.load(io.BytesIO(z.read(
            "A13_RGS_PSU_QLG_KAGGLE/RGS_PSU_fiber_connection_audit/"
            "psu_fibre_connection_matrices.npz")), allow_pickle=False)["edges"]
    if JA.shape != (188, 3) or JB.shape != (188, 3):
        raise ValueError(f"unexpected triplet shapes: {JA.shape}, {JB.shape}")
    if Q.shape != (192, 188) or K0.shape != (188, 188):
        raise ValueError(f"unexpected bridge/operator shapes: Q={Q.shape}, K0={K0.shape}")
    if not np.allclose(J, np.column_stack((JA, JB)), atol=1e-12, rtol=1e-12):
        raise ValueError("archived J != [J_A | J_B]")
    if not np.allclose(K0, K0_a13, atol=1e-12, rtol=1e-12):
        raise ValueError("K0 differs between the two archives")
    coarse = build_q6_two_skeleton_refinement(1)
    if not _edge_order_matches(coarse, edges):
        raise ValueError("archived edge ordering does not match Q6 FEEC edge order")
    q_defect = float(np.linalg.norm(Q.T @ Q - np.eye(188), "fro"))
    if q_defect > 1e-8:
        raise ValueError(f"Q_tangent is not column-orthonormal: {q_defect}")
    return Q @ JA, Q @ JB, {
        "188D_bundle_sha256": rgs_hash,
        "A13_bundle_sha256": a13_hash,
        "Q_tangent_shape": list(Q.shape),
        "J_A_shape": list(JA.shape), "J_B_shape": list(JB.shape),
        "Q_tangent_orthogonality_fro": q_defect,
        "J_equals_JA_concat_JB": True,
        "K0_cross_archive_match": True,
        "archived_edge_order_matches_Q6_FEEC": True,
    }


def _m0_norm(X, M0):
    return float(np.sqrt(max(float(np.trace(X.T @ (M0 @ X))), 0.0)))


def _subspace_report(RZ, fine_codiff, coarse_image, M0f):
    gram = RZ.T @ (M0f @ RZ)
    gram = (gram + gram.T) * 0.5
    eig = np.linalg.eigvalsh(gram)
    singular_m0 = np.sqrt(np.maximum(eig, 0.0))[::-1]
    return {
        "dimension": int(RZ.shape[1]),
        "rank_RZ_tol_1e-10": int(np.linalg.matrix_rank(RZ, tol=1e-10)),
        "RZ_frobenius": float(np.linalg.norm(RZ, "fro")),
        "RZ_M0_norm": _m0_norm(RZ, M0f),
        "M0_singular_values_descending": singular_m0.tolist(),
        "relative_M0_to_fine_codifferential": _m0_norm(RZ, M0f) /
            max(_m0_norm(fine_codiff, M0f), 1e-30),
        "relative_M0_to_coarse_image": _m0_norm(RZ, M0f) /
            max(_m0_norm(coarse_image, M0f), 1e-30),
    }


def audit_triplet_codifferential(rgs_bundle, a13_bundle, n_values=(2, 3, 4)):
    YA, YB, provenance = load_archived_triplets(rgs_bundle, a13_bundle)
    YAB = np.column_stack((YA, YB))
    rows = []
    for n in n_values:
        coarse, fine, P0, P1, _ = build_commuting_prolongations(int(n))
        I0 = P0.astype(float) / (int(n)**2)
        I1 = P1.astype(float) / (int(n)**2)
        M0c, M1c, _ = assemble_l2_masses(coarse)
        M0f, M1f, _ = assemble_l2_masses(fine)
        d0c, d0f = coarse.d0.astype(float), fine.d0.astype(float)
        delta_c_Y = splu(M0c.tocsc()).solve(d0c.T @ (M1c @ YAB))
        I1Y = I1 @ YAB
        delta_f_I1Y = splu(M0f.tocsc()).solve(d0f.T @ (M1f @ I1Y))
        coarse_image = I0 @ delta_c_Y
        RY = delta_f_I1Y - coarse_image
        projected_gram = (I0.T @ (M0f @ I0)).tocsc()
        projected_rhs = I0.T @ (M0f @ delta_f_I1Y)
        projected_coeff = splu(projected_gram).solve(np.asarray(projected_rhs))
        projected_defect = I0 @ (projected_coeff - delta_c_Y)
        comm0 = fine.d0 @ P0 - P1 @ coarse.d0
        rows.append({
            "n": int(n),
            "coarse_counts": list(coarse.cell_counts),
            "fine_counts": list(fine.cell_counts),
            "R_shape": [len(fine.vertices), len(coarse.edges)],
            "d0_prolongation_commutator_nnz": int(comm0.nnz),
            "A": _subspace_report(RY[:, :3], delta_f_I1Y[:, :3], coarse_image[:, :3], M0f),
            "B": _subspace_report(RY[:, 3:], delta_f_I1Y[:, 3:], coarse_image[:, 3:], M0f),
            "AB": _subspace_report(RY, delta_f_I1Y, coarse_image, M0f),
            "projected_codifferential_defect_frobenius": float(np.linalg.norm(projected_defect, "fro")),
        })
    return {
        "title": "Strong and projected Q6 FEEC codifferential defect on archived RGS triplets",
        "status": "FINITE_LEVEL_NUMERICALLY_REPLAYED; NO CONTINUUM CLAIM",
        "definition": "R = delta_f I1 - I0 delta_c; Y_A=Q_tangent J_A; Y_B=Q_tangent J_B",
        "codifferential": "delta = M0^{-1} d0.T M1",
        "metric": "intrinsic Q1/Nedelec/constant-2-form assembled L2 masses",
        "provenance": provenance,
        "interpretation": {
            "strong_test": "Full column rank of RY_A, RY_B and R[Y_A|Y_B] excludes any nonzero vector in these archived subspaces from ker(R) at tested finite levels.",
            "projected_test": "The M0-orthogonal projection of delta_f I1 onto im(I0) agrees with I0 delta_c to numerical tolerance.",
            "scope": "This tests the archived six-dimensional RGS triplet space, not the separate 12+24 cellwise IVM ansatz."
        },
        "rows": rows,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rgs-bundle", required=True)
    parser.add_argument("--a13-bundle", required=True)
    parser.add_argument("--n", type=int, nargs="+", default=[2, 3, 4])
    args = parser.parse_args()
    print(json.dumps(audit_triplet_codifferential(
        args.rgs_bundle, args.a13_bundle, tuple(args.n)), indent=2))
