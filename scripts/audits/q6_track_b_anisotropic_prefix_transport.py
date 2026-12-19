#!/usr/bin/env python3
"""Prefixwise transport audit for the two archive-defined RGS cochain sectors.

Accepts actual relative-metro transfer/restriction matrices as inputs. It does
not manufacture T_U or infer it from ambient link-connectivity screens.
"""
from __future__ import annotations
import numpy as np

def _sym(a):
    a = np.asarray(a, dtype=float)
    if a.ndim != 2 or a.shape[0] != a.shape[1]:
        raise ValueError("expected a square matrix")
    return (a + a.T) / 2.0

def _rank(a, tol):
    return int(np.linalg.matrix_rank(np.asarray(a, dtype=float), tol=tol))

def _spd_inverse_sqrt(g, floor):
    w, v = np.linalg.eigh(_sym(g))
    if float(w.min()) <= floor:
        raise ValueError(f"Gram matrix is not positive definite: lambda_min={w.min():.6e}")
    return (v / np.sqrt(w)[None, :]) @ v.T, w

def anisotropy_persistence_bound(reference_operator, current_operator, *, tolerance=1e-12):
    """Certify non-isotropy in one fixed archive coefficient basis.

    Operators are T=G^{-1}K, where G is the sector mass Gram and K
    its Hodge-energy Gram. T need not be Euclidean-symmetric, but T is
    scalar iff the corresponding generalized Hodge operator is isotropic.
    """
    tref = np.asarray(reference_operator, dtype=float)
    tcur = np.asarray(current_operator, dtype=float)
    if tref.shape != (3, 3) or tcur.shape != (3, 3):
        raise ValueError("anisotropy persistence requires two 3x3 operators")
    identity = np.eye(3)
    dev_ref = tref - np.trace(tref) / 3.0 * identity
    delta = tcur - tref
    dev_delta = delta - np.trace(delta) / 3.0 * identity
    dev_norm = float(np.linalg.norm(dev_ref, "fro"))
    perturbation = float(np.linalg.norm(dev_delta, "fro"))
    lower = dev_norm - perturbation
    # Spectral spread (lambda_max - lambda_min) of the symmetric part of
    # the deviatoric reference, lower-bounded under the perturbation:
    # |spread(A)-spread(B)| <= 2 ||A-B||_2 <= 2 ||A-B||_F (Weyl).
    w_ref = np.linalg.eigvalsh(_sym(dev_ref))
    spread_ref = float(w_ref[-1] - w_ref[0])
    spread_lower = spread_ref - 2.0 * perturbation
    return {
        "status": "CERTIFIED_NONISOTROPIC" if lower > tolerance else "NOT_CERTIFIED",
        "reference_deviatoric_frobenius": dev_norm,
        "deviatoric_perturbation_frobenius": perturbation,
        "deviatoric_norm_lower_bound": lower,
        "reference_deviatoric_spectral_spread": spread_ref,
        "spectral_spread_lower_bound": spread_lower,
        "tolerance": float(tolerance),
        "comparison_gauge": "fixed archived J_A/J_B coefficient basis; T=G^{-1}K",
    }


def _relative_defect(lhs, rhs):
    lhs, rhs = np.asarray(lhs, dtype=float), np.asarray(rhs, dtype=float)
    return float(np.linalg.norm(lhs-rhs, "fro") /
                 max(float(np.linalg.norm(rhs, "fro")), 1.0))

def _chain_map_audit(p):
    required = ("rho0", "rho2", "d0_U", "d0_r", "d1_U", "d1_r")
    missing = [k for k in required if k not in p]
    if missing:
        return {"status": "OPEN", "missing": missing}
    rho0, rho1, rho2 = (np.asarray(p[k], dtype=float)
                        for k in ("rho0", "rho1", "rho2"))
    d0u, d0r, d1u, d1r = (np.asarray(p[k], dtype=float)
                          for k in ("d0_U", "d0_r", "d1_U", "d1_r"))
    e0 = _relative_defect(rho1 @ d0u, d0r @ rho0)
    e1 = _relative_defect(rho2 @ d1u, d1r @ rho1)
    return {"status": "PASS" if max(e0, e1) <= 1e-11 else "FAIL",
            "d0_commutator_relative": e0, "d1_commutator_relative": e1,
            "tolerance": 1e-11}

def _sector_summary(y, mass, stiffness, floor, rank_tol):
    rank = _rank(y, rank_tol)
    if rank != 3:
        return {"status": "SECTOR_DEGENERATE", "rank": rank}
    gram = _sym(y.T @ mass @ y)
    try:
        whitening, eig = _spd_inverse_sqrt(gram, floor)
    except ValueError as exc:
        return {"status": "SECTOR_DEGENERATE", "rank": rank, "reason": str(exc)}
    z = y @ whitening
    h = _sym(z.T @ stiffness @ z)
    dev = h - np.trace(h) / 3.0 * np.eye(3)
    return {"status": "ACTIVE", "rank": rank, "gram_eigenvalues": eig.tolist(),
            "gram_lambda_min": float(eig.min()),
            "anisotropy_tr_D2": float(np.trace(dev @ dev)),
            "anisotropy_det_D": float(np.linalg.det(dev)),
            "relative_anisotropy": float(np.linalg.norm(dev, "fro") /
                                         max(np.linalg.norm(h, "fro"), 1e-30)),
            "H": h.tolist(),
            "coefficient_operator": np.linalg.solve(gram, y.T @ stiffness @ y).tolist(),
            "_Z": z}

def load_archive_q6_edge_frame(rgs_bundle, a13_bundle):
    """Build the Q6 edge frame from the archive nodal displacement modes."""
    from scripts.audit_rgs_q6_anisotropic_triplets import _load_archives
    displacement_modes, source = load_archive_displacement_modes(
        rgs_bundle, a13_bundle
    )
    arrays, _, _, oriented_edges, _ = _load_archives(rgs_bundle, a13_bundle)
    X = np.asarray(arrays["X_Oh_reconstructed"], dtype=float)
    y = nodal_displacements_to_q6_edge_cochains(
        X, oriented_edges, displacement_modes
    )
    ranks = {
        "A": _rank(y[:, :3], 1e-10),
        "B": _rank(y[:, 3:], 1e-10),
        "joint": _rank(y, 1e-10),
    }
    return y, {
        **source,
        "nodal_point_cloud_shape": list(X.shape),
        "oriented_edge_shape": list(np.asarray(oriented_edges).shape),
        "edge_frame_shape": list(y.shape),
        "edge_frame_ranks": ranks,
        "edge_frame_status": "RANK_SIX" if ranks["joint"] == 6 else "RANK_DEFICIENT",
        "edge_map": "piecewise-linear nodal vector-field line integral",
    }


def audit_prefixes(y_coarse, transfer_1, prefixes, *, expected_prefixes=305,
                   rank_tol=1e-10, gram_floor=1e-12):
    """Audit fixed [Y_A|Y_B] on one common relative filtration."""
    y_coarse = np.asarray(y_coarse, dtype=float)
    transfer_1 = np.asarray(transfer_1, dtype=float)
    if y_coarse.shape != (192, 6):
        raise ValueError(f"expected source frame shape (192, 6), got {y_coarse.shape}")
    if transfer_1.ndim != 2 or transfer_1.shape[1] != 192:
        raise ValueError("I1 must have shape (number of T_U edges, 192)")
    if len(prefixes) != expected_prefixes:
        raise ValueError(f"expected {expected_prefixes} prefixes, got {len(prefixes)}")
    y_u = transfer_1 @ y_coarse
    rows = []
    for r, p in enumerate(prefixes):
        rho1 = np.asarray(p["rho1"], dtype=float)
        mass, stiffness = _sym(p["M1"]), _sym(p["A1"])
        if rho1.ndim != 2 or rho1.shape[1] != y_u.shape[0]:
            raise ValueError(f"prefix {r}: rho1 has incompatible shape")
        if mass.shape != (rho1.shape[0], rho1.shape[0]) or stiffness.shape != mass.shape:
            raise ValueError(f"prefix {r}: M1/A1 dimensions do not match rho1")
        mass_eigs = np.linalg.eigvalsh(mass)
        stiffness_eigs = np.linalg.eigvalsh(stiffness)
        if float(mass_eigs.min()) <= gram_floor:
            raise ValueError(f"prefix {r}: M1 is not positive definite")
        if float(stiffness_eigs.min()) < -gram_floor:
            raise ValueError(f"prefix {r}: A1 is not positive semidefinite")
        y_r = rho1 @ y_u
        a = _sector_summary(y_r[:, :3], mass, stiffness, gram_floor, rank_tol)
        b = _sector_summary(y_r[:, 3:], mass, stiffness, gram_floor, rank_tol)
        joint_rank = _rank(y_r, rank_tol)
        chain = _chain_map_audit(p)
        row = {"prefix_index": r, "joint_rank": joint_rank,
               "A": {k:v for k,v in a.items() if k != "_Z"},
               "B": {k:v for k,v in b.items() if k != "_Z"},
               "cochain_restriction": chain}
        if a["status"] == "ACTIVE" and b["status"] == "ACTIVE":
            za, zb = a["_Z"], b["_Z"]
            z = np.column_stack((za, zb))
            h6 = _sym(z.T @ stiffness @ z)
            cross, metric_cross = h6[:3, 3:], za.T @ mass @ zb
            row.update({"joint_status": ("JOINT_RANK_SIX" if joint_rank == 6
                                         else "JOINT_FRAME_RANK_DEFICIENT"),
                "metric_cross_block": metric_cross.tolist(),
                "metric_cross_singular_values": np.linalg.svd(metric_cross, compute_uv=False).tolist(),
                "Hodge_6x6": h6.tolist(), "Hodge_cross_block": cross.tolist(),
                "Hodge_cross_singular_values": np.linalg.svd(cross, compute_uv=False).tolist()})
        else:
            row["joint_status"] = "JOINT_SECTOR_DEGENERATE"
        rows.append(row)
    # Compare generalized Hodge operators T=G^{-1}K in the fixed archived
    # coefficient basis. This avoids comparing matrices in changing
    # prefixwise mass-whitened orthonormal bases.
    for sector in ("A", "B"):
        reference = next((x for x in rows if x[sector].get("status") == "ACTIVE"), None)
        if reference is None:
            for x in rows:
                x.setdefault("anisotropy_persistence", {})[sector] = {
                    "status": "OPEN_NO_ACTIVE_REFERENCE"
                }
            continue
        href = np.asarray(reference[sector]["coefficient_operator"], dtype=float)
        for x in rows:
            if x[sector].get("status") != "ACTIVE":
                result = {"status": "OPEN_SECTOR_DEGENERATE"}
            else:
                result = anisotropy_persistence_bound(
                    href, np.asarray(x[sector]["coefficient_operator"], dtype=float),
                    tolerance=1e-12,
                )
            x.setdefault("anisotropy_persistence", {})[sector] = {
                **result, "reference_prefix_index": reference["prefix_index"]
            }
    active = [x["prefix_index"] for x in rows if x["joint_status"] == "JOINT_RANK_SIX"]
    statuses = [x["cochain_restriction"]["status"] for x in rows]
    return {"status": "FINITE_INPUT_AUDIT_ONLY", "prefix_count": len(rows),
        "first_jointly_active_prefix": active[0] if active else None,
        "jointly_active_prefix_count": len(active),
        "cochain_map_pass_count": statuses.count("PASS"),
        "cochain_map_fail_count": statuses.count("FAIL"),
        "cochain_map_open_count": statuses.count("OPEN"), "rows": rows,
        "limitations": ["Does not construct T_U or N_r.",
          "Link connectivity does not recognize PL balls/spheres.",
          "H0/H1 inclusion maps are not certified.",
          "Missing chain maps are OPEN, never a pass."]}


def load_archive_displacement_modes(rgs_bundle, a13_bundle):
    """Load the archive-defined modes as 64 nodal Cartesian displacement fields."""
    from scripts.audit_rgs_q6_anisotropic_triplets import _load_archives
    arrays, q_tangent, _, archived_edges, hashes = _load_archives(
        rgs_bundle, a13_bundle
    )
    ja, jb = (np.asarray(arrays[k], dtype=float) for k in ("J_A", "J_B"))
    if ja.shape != (188, 3) or jb.shape != (188, 3):
        raise ValueError("archive triplet frames must both have shape (188, 3)")
    if np.asarray(q_tangent).shape != (192, 188):
        raise ValueError("archive Q_tangent must have shape (192, 188)")
    displacement_modes = (
        np.asarray(q_tangent) @ np.column_stack((ja, jb))
    ).reshape(64, 3, 6)
    return displacement_modes, {
        "archive_hashes": hashes,
        "Q_tangent_shape": list(np.asarray(q_tangent).shape),
        "Q_tangent_row_semantics": "64 vertex-major Cartesian displacement triples",
        "J_A_shape": list(ja.shape), "J_B_shape": list(jb.shape),
        "archived_oriented_edge_count": int(len(archived_edges)),
        "edge_cochain_frame_status": "NOT_YET_CONSTRUCTED",
    }


def nodal_displacements_to_q6_edge_cochains(X, oriented_edges, displacement_modes):
    """Apply the explicit edge line-integral map to nodal vector fields."""
    from scripts.audit_rgs_q6_anisotropic_triplets import (
        nodal_vector_field_to_edge_cochains,
    )
    X = np.asarray(X, dtype=float)
    edges = np.asarray(oriented_edges, dtype=int)
    modes = np.asarray(displacement_modes, dtype=float)
    if X.shape != (64, 3) or edges.shape != (192, 3):
        raise ValueError("expected 64 Q6 points and 192 archived oriented edges")
    if modes.shape != (64, 3, 6):
        raise ValueError("expected six archive-defined nodal displacement modes")
    return nodal_vector_field_to_edge_cochains(X, edges[:, :2], modes)
