#!/usr/bin/env python3
"""T196: chirality chi = T.axis(H) -- gauge/base/orientation audits
and the exact 1+7+7+49 decomposition on Q6 = rep x sign.

Vertex index v = 8*rep + sign  (rep in 0..7, sign in 0..7), so any
vertex function chi(v) splits orthogonally as

    chi = chi00 + chi10(rep) + chi01(sign) + chi11(rep,sign)

with dims 1 + 7 + 7 + 49 = 64 (two-way ANOVA / tensor-product
projection).  We measure ||chi11||^2 / ||chi||^2 globally and per
rep shell.

Preliminary audits (needed before trusting chi):
  A. Gauge covariance: under vertex gauge G_v, T_f -> G_b T_f and
     H_f -> G_b H_f G_b^T, so axis(H) -> G_b axis(H) and
     chi_f = T.axis(H) is EXACTLY invariant (scalar).  Verified
     numerically with a random SO(3) gauge.
  B. Base-point dependence: T191 showed face torsion depends on the
     loop base vertex at O(curvature).  Recompute chi_f starting
     the loop from each of the 4 corners; report spread.
  C. Orientation reversal: reversed loop order sends H -> H^T and
     T -> -T (check numerically); report chi_f vs chi_f^rev.

Outputs audits/Q6_CHIRALITY_DECOMP.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import scripts.audit_q6_discrete_cartan as DC


def axial_vector(H):
    """Canonical axial vector a = vee(H - H^T) / (2 sin theta).

    For H a rotation by theta in [0,pi] about unit n, H - H^T =
    2 sin(theta) [n]_x, so a = sin(theta) n is gauge-covariant
    (conjugation rotates it) and has NO eigenvector sign ambiguity
    (sin theta >= 0).  Returns zeros when sin theta ~ 0."""
    s = 0.5 * np.array([H[2, 1] - H[1, 2],
                        H[0, 2] - H[2, 0],
                        H[1, 0] - H[0, 1]])
    # s = sin(theta) * n  (already divided by the 2 in vee convention:
    # vee([n]_x) = n and H-H^T = 2 sin th [n]_x, so vee gives
    # sin th * n directly when using the (H21-H12)/2 components)
    return s


def face_chi(T, H, ha):
    # chi = T . (sin theta * n): pseudoscalar with canonical axis.
    # Magnitude carries |T| sin th cos; sign carries handedness.
    return float(T @ axial_vector(H))


def vertex_chi(squares, chi_f):
    v = np.zeros(64)
    c = np.zeros(64)
    for sq, ch in zip(squares, chi_f):
        for u in sq:
            v[u] += ch
            c[u] += 1
    return v / c


def loop_from(data, square, start_idx):
    """Recompute (T,H) for the same face starting at corner start_idx.
    Returns torsion and holonomy in the new base frame."""
    links = data["links"]
    ce = data["coframe_edges"]
    eidx = data["edge_index"]

    def oe(a, b):
        if a < b:
            i = eidx[(a, b)]
            return links[i], ce[i]
        i = eidx[(b, a)]
        return links[i].T, -links[i] @ ce[i]

    n = len(square)
    order = [square[(start_idx + k) % n] for k in range(n)]
    P = np.eye(3)
    T = np.zeros(3)
    for a, b in zip(order, order[1:] + order[:1]):
        U, th = oe(int(a), int(b))
        T += P.T @ th
        P = U @ P
    return T, P


def run():
    X, edges = DC.reconstruct_seed()
    E = DC.spatial_coframes(X)
    base = DC.build_discrete_cartan(X, edges, E)
    squares = base["squares"]

    # ---------- chi_f, chi_v on the base construction ------------------
    chi_f = np.array([face_chi(T, H, ha) for T, H, ha in
                      zip(base["torsions"], base["holonomies"],
                          base["curvature_angles"])])
    chi_v = vertex_chi(squares, chi_f)

    # ---------- A: gauge invariance ------------------------------------
    rng = np.random.default_rng(20261208)
    gauge = np.asarray([DC.random_so3(rng) for _ in range(64)])
    gt = DC.build_discrete_cartan(X, edges, E, gauge=gauge)
    gchi_f = np.array([face_chi(T, H, ha) for T, H, ha in
                       zip(gt["torsions"], gt["holonomies"],
                           gt["curvature_angles"])])
    gauge_max = float(np.max(np.abs(gchi_f - chi_f)))

    # ---------- B: base-point dependence -------------------------------
    base_spread = []
    for i, sq in enumerate(squares[:60]):  # sample 60 faces
        vals = []
        for s in range(4):
            T, H = loop_from(base, sq, s)
            ha = float(np.arccos(np.clip(
                (np.trace(H) - 1.0) / 2.0, -1, 1)))
            vals.append(face_chi(T, H, ha))
        base_spread.append(float(max(vals) - min(vals)))
    base_spread = np.asarray(base_spread)

    # ---------- C: orientation reversal --------------------------------
    rev = []
    for i, sq in enumerate(squares[:60]):
        T0, H0 = loop_from(base, sq, 0)
        ha0 = float(np.arccos(np.clip((np.trace(H0) - 1) / 2, -1, 1)))
        c0 = face_chi(T0, H0, ha0)
        # reversed order: same start, traverse backwards
        rev_sq = (sq[0], sq[3], sq[2], sq[1])
        T1, H1 = loop_from(base, rev_sq, 0)
        ha1 = float(np.arccos(np.clip((np.trace(H1) - 1) / 2, -1, 1)))
        c1 = face_chi(T1, H1, ha1)
        rev.append((c0, c1))
    rev = np.asarray(rev)
    orient = {
        "chi_fwd_mean": float(rev[:, 0].mean()),
        "chi_rev_mean": float(rev[:, 1].mean()),
        "abs_diff_max": float(np.max(np.abs(rev[:, 0] - rev[:, 1]))),
        "corr_fwd_rev": float(np.corrcoef(rev[:, 0], rev[:, 1])[0, 1]),
    }

    # ---------- decomposition 1+7+7+49 ----------------------------------
    C = chi_v.reshape(8, 8)          # [rep, sign]
    total = float(chi_v @ chi_v)
    mean = float(C.mean())
    row_m = C.mean(axis=1, keepdims=True)   # per-rep mean over signs
    col_m = C.mean(axis=0, keepdims=True)   # per-sign mean over reps
    chi00 = np.full_like(C, mean)
    chi10 = np.broadcast_to(row_m - mean, C.shape).copy()
    chi01 = np.broadcast_to(col_m - mean, C.shape).copy()
    chi11 = C - row_m - col_m + mean         # mixed (49 dof)
    n00 = float((chi00 ** 2).sum())
    n10 = float((chi10 ** 2).sum())
    n01 = float((chi01 ** 2).sum())
    n11 = float((chi11 ** 2).sum())
    decomp = {
        "dims": {"00": 1, "10_rep": 7, "01_sign": 7, "11_mixed": 49},
        "sumsq": {"00": n00, "10": n10, "01": n01, "11": n11,
                  "total": total},
        "fractions": {"00": n00 / total, "10": n10 / total,
                      "01": n01 / total, "11": n11 / total},
        "orthogonality_residual": float(
            abs(n00 + n10 + n01 + n11 - total)),
    }
    # per-shell (rep) mixed fraction
    per_shell = []
    for k in range(8):
        row = C[k]
        rm = float(row.mean())
        dev = row - rm                    # sign-variation in this rep
        dev_norm2 = float(dev @ dev)
        n11_k = float((chi11[k] ** 2).sum())
        # fraction of this rep's sign-variation NOT explained by the
        # global sign profile s = col_m - mean (i.e. genuinely mixed)
        per_shell.append({
            "rep": k,
            "chi_mean": rm,
            "norm2": float(row @ row),
            "dev_norm2": dev_norm2,
            "mixed_norm2": n11_k,
            "mixed_fraction_of_dev": (n11_k / dev_norm2
                                      if dev_norm2 > 0 else 0.0),
            "sign_profile_std": float(row.std()),
        })
    decomp["per_shell"] = per_shell

    # ---------- sign-sector view of chi10 / chi01 ----------------------
    # chi01 is a function of sign only, chi10 of rep only
    chi01_vec = (C.mean(axis=0) - mean)
    chi10_vec = (C.mean(axis=1) - mean)
    decomp["chi10_rep_profile"] = chi10_vec.tolist()
    decomp["chi01_sign_profile"] = chi01_vec.tolist()
    decomp["chi11_matrix"] = chi11.round(6).tolist()

    out = {
        "chi_definition": "chi_f = T_f . axis(H_f); chi_v = mean "
                          "over 15 incident faces",
        "chi_v_summary": {"mean": float(chi_v.mean()),
                          "std": float(chi_v.std()),
                          "min": float(chi_v.min()),
                          "max": float(chi_v.max())},
        "audit_A_gauge": {"max_abs_diff": gauge_max,
                          "passed": bool(gauge_max < 1e-9)},
        "audit_B_base_point": {
            "sampled_faces": int(len(base_spread)),
            "spread_mean": float(base_spread.mean()),
            "spread_max": float(base_spread.max()),
            "spread_p95": float(np.quantile(base_spread, 0.95))},
        "audit_C_orientation": orient,
        "decomposition": decomp,
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_CHIRALITY_DECOMP.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:8000])


if __name__ == "__main__":
    run()
