"""Finite-level anisotropic RGS triplet transport into Q6 FEEC.

Archives are user-supplied research artifacts: internal consistency is tested,
but historical provenance of their producers is not certified.
"""
from __future__ import annotations
import hashlib, io, zipfile
import numpy as np
from scipy.sparse.linalg import splu
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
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
    hrgs = hashlib.sha256(open(rgs_path, "rb").read()).hexdigest()
    ha13 = hashlib.sha256(open(a13_path, "rb").read()).hexdigest()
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
        X = np.asarray(m["X_Oh_reconstructed"], dtype=float)
        hq = hashlib.sha256(np.ascontiguousarray(Q).tobytes()).hexdigest()
    A["X_Oh_reconstructed"] = X
    return A, Q, K0b, edges, {"J_A_sha256": hja, "J_B_sha256": hjb,
                              "Q_tangent_array_sha256": hq,
                              "188D_bundle_sha256": hrgs,
                              "A13_bundle_sha256": ha13}


def _edge_order_matches(complex_, archived_edges):
    idx = {v: i for i, v in enumerate(complex_.vertices)}
    rows = []
    for a, b in complex_.edges:
        ia, ib = idx[a], idx[b]
        axis = next(k for k, (x, y) in enumerate(zip(a, b)) if x != y)
        rows.append((ia, ib, 5-axis))
    return np.array_equal(np.asarray(rows, dtype=int), archived_edges)


def nodal_vector_field_to_edge_cochains(X, edge_vertices, displacement_modes):
    """Integrate the piecewise-linear nodal vector field along oriented edges.

    X has shape (n_vertices, 3), displacement_modes has shape
    (n_vertices, 3, n_modes), and edge_vertices stores oriented endpoint
    indices. The exact line integral on each straight edge is the trapezoidal
    value 1/2*(u_i+u_j) dot (X_j-X_i).
    """
    X = np.asarray(X, dtype=float)
    edges = np.asarray(edge_vertices, dtype=int)
    U = np.asarray(displacement_modes, dtype=float)
    if X.ndim != 2 or X.shape[1] != 3:
        raise ValueError("X must have shape (n_vertices, 3)")
    if U.ndim != 3 or U.shape[:2] != X.shape:
        raise ValueError("displacement_modes must have shape (n_vertices, 3, n_modes)")
    if edges.ndim != 2 or edges.shape[1] != 2:
        raise ValueError("edge_vertices must have shape (n_edges, 2)")
    if edges.size and (edges.min() < 0 or edges.max() >= len(X)):
        raise ValueError("edge endpoint index outside vertex array")
    i, j = edges[:, 0], edges[:, 1]
    dx = X[j] - X[i]
    umid = 0.5 * (U[i] + U[j])
    return np.einsum("ecm,ec->em", umid, dx)


def _triplet(Y, M1, H_exact, H_coexact, K0, J):
    G = _sym(Y.T @ (M1 @ Y))
    W = _invsqrt_spd(G)
    Hex0, Hco0 = _sym(H_exact), _sym(H_coexact)
    Hex, Hco = _sym(W @ Hex0 @ W), _sym(W @ Hco0 @ W)
    H = _sym(Hex + Hco)
    Hk0 = _sym(W @ (J.T @ K0 @ J) @ W)
    _, Vk = np.linalg.eigh(Hk0)
    _, Vf = np.linalg.eigh(H)
    # Map whitened eigenvectors back to the fixed archived coefficient basis.
    axes_coeff = W @ Vf
    axes_coeff = axes_coeff / np.maximum(np.linalg.norm(axes_coeff, axis=0)[None, :], 1e-30)
    eigenvalues = np.linalg.eigvalsh(H)
    gaps = np.diff(eigenvalues)
    return {
        "metric_gram": G.tolist(),
        "exact": anisotropy_summary(Hex),
        "coexact": anisotropy_summary(Hco),
        "total_hodge": anisotropy_summary(H),
        "K0_in_same_whitened_frame": anisotropy_summary(Hk0),
        "absolute_axis_overlap_K0_vs_FEEC": np.abs(Vk.T @ Vf).tolist(),
        "principal_axes_in_archived_coefficient_basis_columns": axes_coeff.tolist(),
        "minimum_adjacent_eigenvalue_gap": float(np.min(gaps)) if len(gaps) else 0.0,
        "relative_minimum_eigenvalue_gap": float(np.min(gaps) /
            max(float(np.linalg.norm(eigenvalues)), 1e-30)) if len(gaps) else 0.0,
        "raw_exact_form": Hex0.tolist(),
        "raw_coexact_form": Hco0.tolist(),
    }



def summarize_anisotropy_transport(rows, degeneracy_tolerance=1e-8):
    """Compare anisotropy invariants and principal axes across FEEC levels."""
    from scipy.optimize import linear_sum_assignment

    output = {}
    for sector in ("A_triplet", "B_triplet"):
        levels = []
        for row in rows:
            triplet = row[sector]
            total = triplet["total_hodge"]
            eig = np.asarray(total["eigenvalues_ascending"], dtype=float)
            axes = np.asarray(
                triplet["principal_axes_in_archived_coefficient_basis_columns"],
                dtype=float)
            levels.append({
                "n": int(row["n"]),
                "eigenvalues": eig.tolist(),
                "tr_D2": float(total["tr_D2"]),
                "det_D": float(total["det_D"]),
                "relative_anisotropy": float(total["relative_anisotropy"]),
                "relative_minimum_eigenvalue_gap": float(
                    triplet["relative_minimum_eigenvalue_gap"]),
                "axes_identifiable_at_tolerance": bool(
                    triplet["relative_minimum_eigenvalue_gap"] > degeneracy_tolerance),
                "_axes": axes,
            })
        transitions = []
        for left, right in zip(levels[:-1], levels[1:]):
            overlap = np.abs(left["_axes"].T @ right["_axes"])
            ii, jj = linear_sum_assignment(-overlap)
            matched = overlap[ii, jj]
            transitions.append({
                "from_n": left["n"], "to_n": right["n"],
                "axis_assignment": [[int(i), int(j)] for i, j in zip(ii, jj)],
                "matched_absolute_axis_overlaps": matched.tolist(),
                "matched_axis_angles_degrees": np.degrees(
                    np.arccos(np.clip(matched, 0.0, 1.0))).tolist(),
                "minimum_matched_overlap": float(np.min(matched)),
                "mean_matched_overlap": float(np.mean(matched)),
                "both_endpoint_axes_identifiable": bool(
                    left["axes_identifiable_at_tolerance"] and
                    right["axes_identifiable_at_tolerance"]),
                "relative_change_tr_D2": float(
                    (right["tr_D2"] - left["tr_D2"]) /
                    max(abs(left["tr_D2"]), 1e-30)),
                "relative_change_anisotropy": float(
                    (right["relative_anisotropy"] - left["relative_anisotropy"]) /
                    max(abs(left["relative_anisotropy"]), 1e-30)),
            })
        for level in levels:
            level.pop("_axes")
        output["A" if sector == "A_triplet" else "B"] = {
            "levels": levels,
            "adjacent_level_axis_transport": transitions,
        }

    output["coupling_transport"] = [{
        "n": int(row["n"]),
        "metric_overlap_frobenius": float(row["metric_A_B_overlap_frobenius"]),
        "hodge_coupling_frobenius": float(row["A_B_energy_coupling_frobenius"]),
        "relative_hodge_coupling": float(row["A_B_energy_coupling_relative"]),
    } for row in rows]
    return {
        "method": ("Compare eigenvalues and rotational invariants across levels. "
                   "Map whitened principal axes to the fixed archived coefficient "
                   "basis and match by maximum absolute overlap. Near-degenerate "
                   "axes are flagged, not interpreted."),
        "degeneracy_tolerance": float(degeneracy_tolerance),
        "sectors": output,
        "convergence_claim": "NONE: finite-level comparison only",
    }


def audit_rgs_q6_anisotropic_triplets(rgs_bundle, a13_bundle, n_values=(1,2,3,4)):
    A, Q, K0b, archived_edges, hashes = _load_archives(rgs_bundle, a13_bundle)
    K0, JA, JB, J, PG, X = (np.asarray(A[k], dtype=float)
                          for k in ("K0", "J_A", "J_B", "J", "P_G",
                                    "X_Oh_reconstructed"))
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
    if X.shape != (64, 3) or archived_edges.shape != (192, 3):
        raise ValueError("expected 64 embedded Q6 vertices and 192 oriented archived edges")
    displacement_modes = (Q @ J).reshape(64, 3, 6)
    Y6_coarse = nodal_vector_field_to_edge_cochains(
        X, archived_edges[:, :2], displacement_modes
    )
    YA, YB = Y6_coarse[:, :3], Y6_coarse[:, 3:]
    rank_a = int(np.linalg.matrix_rank(YA, tol=1e-10))
    rank_b = int(np.linalg.matrix_rank(YB, tol=1e-10))
    rank_joint = int(np.linalg.matrix_rank(Y6_coarse, tol=1e-10))
    if rank_a != 3 or rank_b != 3 or rank_joint != 6:
        raise ValueError(
            "nodal-to-edge line-integral map does not preserve the two 3D "
            f"sectors: rank_A={rank_a}, rank_B={rank_b}, joint={rank_joint}"
        )
    source = {
        "Q_tangent_coordinate_semantics": "64 vertex displacement triples; not edge-indexed",
        "nodal_to_edge_map": "exact line integral of the piecewise-linear nodal vector field: 1/2*(u_i+u_j) dot (X_j-X_i)",
        "edge_frame_rank_A": rank_a,
        "edge_frame_rank_B": rank_b,
        "edge_frame_joint_rank": rank_joint,
        "edge_frame_shape": list(Y6_coarse.shape),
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
        c, fine, _, P1, _ = build_commuting_prolongations(int(n))
        if c.cell_counts != coarse.cell_counts:
            raise RuntimeError("coarse FEEC complex mismatch")
        I1 = P1.astype(float)/(int(n)**2)
        M0, M1, M2 = assemble_l2_masses(fine)
        d0, d1 = fine.d0.astype(float), fine.d1.astype(float)
        Y6 = I1 @ np.column_stack((YA,YB))
        # Reduced exact/coexact quadratic forms; solve only six right-hand sides.
        rhs = np.asarray(d0.T @ (M1 @ Y6))
        deltaY = splu(M0.tocsc()).solve(rhs)
        Hex6 = _sym(rhs.T @ deltaY)
        curlY = d1 @ Y6
        Hco6 = _sym(curlY.T @ (M2 @ curlY))
        G6 = _sym(Y6.T @ (M1 @ Y6))
        GA, GB, GAB = G6[:3,:3], G6[3:,3:], G6[:3,3:]
        WA, WB = _invsqrt_spd(GA), _invsqrt_spd(GB)
        HA, HB = Hex6[:3,:3]+Hco6[:3,:3], Hex6[3:,3:]+Hco6[3:,3:]
        Hcross = Hex6[:3,3:]+Hco6[:3,3:]
        metric_cross = WA @ GAB @ WB
        energy_cross = WA @ Hcross @ WB
        extended_checks = audit_triplet_symmetry_and_spectral_alignment(
            Y6[:, :3], Y6[:, 3:], M1, n=int(n), spectral_k=24
        )
        rows.append({
            "n": int(n),
            "triplet_symmetry_and_spectral_alignment": extended_checks,
            "A_triplet": _triplet(Y6[:,:3],M1,Hex6[:3,:3],Hco6[:3,:3],K0,JA),
            "B_triplet": _triplet(Y6[:,3:],M1,Hex6[3:,3:],Hco6[3:,3:],K0,JB),
            "metric_cross_block_whitened": metric_cross.tolist(),
            "metric_A_B_overlap_frobenius": float(np.linalg.norm(metric_cross,"fro")),
            "energy_cross_block_whitened": energy_cross.tolist(),
            "A_B_energy_coupling_frobenius": float(np.linalg.norm(energy_cross,"fro")),
            "A_B_energy_coupling_relative": float(np.linalg.norm(energy_cross,"fro") /
                max(np.sqrt(np.linalg.norm(WA@HA@WA,"fro")**2+
                             np.linalg.norm(WB@HB@WB,"fro")**2),1e-30)),
        })
    return {
        "status": "FINITE_LEVEL_ANISOTROPIC_RGS_TO_Q6_FEEC_TRANSPORT",
        "scope": ("Results conditional on supplied archives; internal consistency is "
                  "checked, historical producer provenance is not certified. "
                  "No continuum limit is claimed."),
        "bridge": "J_A,J_B -> Q_tangent displacement modes on 64 embedded vertices -> exact edge line integrals on the oriented Q6 graph edges; Q_tangent rows are never interpreted as edge labels",
        "source_triplet_checks": source,
        "metric": "intrinsic Q1/Nedelec/constant-2-form assembled L2 metric",
        "normalization": "Each 3x3 form is whitened by its own FEEC M1 Gram",
        "anisotropy_transport_summary": summarize_anisotropy_transport(rows),
        "rows": rows,
    }


def metric_principal_angles(X, Y, M):
    """Principal angles between subspaces in the M metric."""
    X, Y = np.asarray(X, dtype=float), np.asarray(Y, dtype=float)
    GX = _sym(X.T @ (M @ X))
    GY = _sym(Y.T @ (M @ Y))
    WX, WY = _invsqrt_spd(GX), _invsqrt_spd(GY)
    cross = WX @ (X.T @ (M @ Y)) @ WY
    singular = np.clip(np.linalg.svd(cross, compute_uv=False), 0.0, 1.0)
    return np.degrees(np.arccos(singular))


def metric_action_restriction(X, T, M):
    """M-orthogonal compression and leakage of T(im X) outside im X."""
    G = _sym(X.T @ (M @ X))
    TX = T @ X
    R = np.linalg.solve(G, np.asarray(X.T @ (M @ TX), dtype=float))
    residual = TX - X @ R
    numerator = np.sqrt(max(float(np.trace(residual.T @ (M @ residual))), 0.0))
    denominator = max(np.sqrt(max(float(np.trace(TX.T @ (M @ TX))), 0.0)), 1e-30)
    return {
        "coefficient_action": R.tolist(),
        "relative_M1_leakage": float(numerator / denominator),
        "metric_orthogonality_defect": float(np.linalg.norm(R.T @ G @ R - G)),
    }


def _low_spectral_clusters(n=1, k=24, relative_gap=1e-7):
    """Return complete low spectral clusters; flag a cluster cut by k."""
    from scripts.audit_q6_feec_eigenspace_transport import _hodge1_eigensystem
    _, M1, values, vectors, residuals = _hodge1_eigensystem(n, k)
    scale = max(float(np.max(np.abs(values))), 1.0)
    cuts = [i for i in range(len(values)-1)
            if abs(float(values[i+1]-values[i])) >
            relative_gap * max(abs(float(values[i])), abs(float(values[i+1])), scale)]
    bounds = [0] + [i+1 for i in cuts] + [len(values)]
    clusters = []
    for a, b in zip(bounds[:-1], bounds[1:]):
        closed = b < len(values)
        clusters.append({
            "indices": [int(a), int(b)],
            "dimension": int(b-a),
            "eigenvalue_interval": [float(values[a]), float(values[b-1])],
            "closed_at_upper_boundary": bool(closed),
            "max_relative_residual": float(max(residuals[a:b], default=0.0)),
            "vectors": vectors[:, a:b],
        })
    return M1, clusters


def audit_triplet_symmetry_and_spectral_alignment(YA, YB, M1, n=1, spectral_k=24):
    """Test A/B/joint invariance and compare with complete low FEEC clusters."""
    from scripts.audit_q6_feec_full_symmetry import _generators, _actions
    from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement
    complex_ = build_q6_two_skeleton_refinement(int(n))
    Y = np.column_stack((YA, YB))
    symmetry_rows = []
    for name, transform in _generators(complex_.n):
        _, T1, _ = _actions(complex_, transform)
        whole = metric_action_restriction(Y, T1, M1)
        part_a = metric_action_restriction(YA, T1, M1)
        part_b = metric_action_restriction(YB, T1, M1)
        cross = np.asarray(whole["coefficient_action"], dtype=float)
        symmetry_rows.append({
            "generator": name,
            "joint": {k: v for k, v in whole.items() if k != "coefficient_action"},
            "A_separately": {k: v for k, v in part_a.items() if k != "coefficient_action"},
            "B_separately": {k: v for k, v in part_b.items() if k != "coefficient_action"},
            "joint_action_blocks": {
                "AA": cross[:3, :3].tolist(), "AB": cross[:3, 3:].tolist(),
                "BA": cross[3:, :3].tolist(), "BB": cross[3:, 3:].tolist(),
                "AB_frobenius": float(np.linalg.norm(cross[:3, 3:], "fro")),
                "BA_frobenius": float(np.linalg.norm(cross[3:, :3], "fro")),
            },
        })

    spectral_rows = []
    if int(n) == 1:
        Ms, clusters = _low_spectral_clusters(n=1, k=int(spectral_k))
        for cluster in clusters:
            if not cluster["closed_at_upper_boundary"]:
                continue
            Z = cluster.pop("vectors")
            row = {k: v for k, v in cluster.items()}
            row["A_principal_angles_degrees"] = (
                metric_principal_angles(YA, Z, Ms).tolist() if Z.shape[1] == 3 else None
            )
            row["B_principal_angles_degrees"] = (
                metric_principal_angles(YB, Z, Ms).tolist() if Z.shape[1] == 3 else None
            )
            row["AB_principal_angles_degrees"] = (
                metric_principal_angles(Y, Z, Ms).tolist() if Z.shape[1] == 6 else None
            )
            spectral_rows.append(row)
    return {
        "symmetry_action": symmetry_rows,
        "complete_low_spectral_cluster_comparison_n1": spectral_rows,
        "spectral_cluster_note": (
            "Only clusters closed by a resolved upper eigenvalue gap are compared; "
            "A/B angles are reported for 3D clusters and AB angles for 6D clusters. "
            "No match is inferred from a truncated spectral window."
        ),
    }

if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser()
    parser.add_argument("--rgs-bundle", required=True)
    parser.add_argument("--a13-bundle", required=True)
    parser.add_argument("--n", type=int, nargs="+", default=[1, 2, 3, 4])
    parser.add_argument("--output", help="optional path for the full JSON audit")
    args = parser.parse_args()
    result = audit_rgs_q6_anisotropic_triplets(
        args.rgs_bundle, args.a13_bundle, tuple(args.n))
    rendered = json.dumps(result, indent=2, allow_nan=False)
    if args.output:
        Path(args.output).write_text(rendered + chr(10), encoding="utf-8")
    print(rendered)
