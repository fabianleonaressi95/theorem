#!/usr/bin/env python3
"""T183: covariant (bifocal) spinorial link reconstruction on Q6.

Fixes the flaw found in T182: the T181 object
    W_ij = U+_ij S_j (U-_ij)^dag S_i^dag
is a based LOOP at vertex i (endomorphism, gauge law G_i W G_i^dag),
so the naive face product does not telescope and Tr(W_f) is neither
gauge invariant nor section independent.

Covariant reconstruction:
  * sheet links U^s_ij : F^s_j -> F^s_i are bifocal,
    gauge law  U -> G_i U G_j^dagger;
  * the sheet-minus transport expressed in the plus frame is
        R_ij = S_i  U-_ij  S_j^dagger   :  F^+_j -> F^+_i
    with S_i the vertex spinor identification (T181);
  * plaquette holonomies are ordered products of bifocal links:
        W_f^+ = U+_12 U+_23 U+_34 U+_41
        W_f^R = R_12  R_23  R_34  R_41
    each transforming as  W_f -> G_1 W_f G_1^dagger,  so
    Tr(W_f), spec(W_f), theta_f are gauge invariants.

KEY ALGEBRAIC FACT (verified numerically below): the S_i telescope in
the plaquette product,
    W_f^R = S_1 (U-_12 U-_23 U-_34 U-_41) S_1^dagger,
so Tr(W_f^R) = Tr(bare minus-sheet plaquette) is INDEPENDENT of the
vertex section S_i -- including the SO(2) stabilizer freedom at the 16
polar-degenerate coframe sites.  The T182 sensitivity was an artifact
of the non-covariant loop composition, not of the geometry.

Outputs audits/Q6_COVARIANT_PLAQUETTE_HOLONOMY.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, spatial_coframes, q6_squares)
import scripts.audit_q6_spinor_relative_holonomy as T181
import scripts.audit_q6_spinorial_gauge_sensitivity as T182

I2 = np.eye(2, dtype=complex)


def haar_su2(rng):
    q = rng.normal(size=4)
    q /= np.linalg.norm(q)
    w, x, y, z = q
    return np.array([[w + 1j * z, y + 1j * x],
                     [-y + 1j * x, w - 1j * z]], dtype=complex)


def plaquette_product(links, squares):
    """links[(a,b)] = bifocal transport a->b... we use traversal order:
    for face (g,j,k,l) steps g->j->k->l->g, product in that order."""
    out = []
    for g, j, k, l in squares:
        W = I2.copy()
        for a, b in ((g, j), (j, k), (k, l), (l, g)):
            W = W @ links[(a, b)]
        out.append(W)
    return out


def invariants(Ws):
    rows = []
    for W in Ws:
        tr2 = float(np.real(np.trace(W)) / 2.0)
        alpha = float(np.arccos(np.clip(tr2, -1.0, 1.0)))
        vec = np.array([-1j * np.trace(W @ T181.SX) / 2.0,
                        -1j * np.trace(W @ T181.SY) / 2.0,
                        -1j * np.trace(W @ T181.SZ) / 2.0]).real
        rows.append({"tr2": tr2, "alpha": alpha,
                     "nonab": float(np.linalg.norm(vec))})
    return rows


def summarize(rows):
    a = np.array([r["alpha"] for r in rows])
    t = np.array([r["tr2"] for r in rows])
    n = np.array([r["nonab"] for r in rows])
    return {"alpha_mean": float(a.mean()), "alpha_std": float(a.std()),
            "alpha_min": float(a.min()), "alpha_max": float(a.max()),
            "tr2_mean": float(t.mean()),
            "nonab_mean": float(n.mean())}


def max_delta(rows, base, key):
    return float(max(abs(r[key] - b[key]) for r, b in zip(rows, base)))


def run():
    X, edges = reconstruct_seed()
    T181.edges_g, T181.edges_h, T181.edges_ax = (
        edges[:, 0], edges[:, 1], edges[:, 2])
    nv = len(X)
    E = spatial_coframes(X)
    Q, _, _, _ = T181.coframe_frames(X)
    deg = T182.degenerate_sites(E)
    squares = [tuple(int(t) for t in sq) for sq in q6_squares()]
    degset = set(deg)
    face_touches = [any(v in degset for v in sq) for sq in squares]

    eidx, links3 = T181.oriented_edge_data(X, edges)
    phases = T181.link_phases()
    up, um = T182.build_oriented_links(eidx, links3, phases,
                                       T181.edges_g, T181.edges_h,
                                       T181.edges_ax, nv)

    S_base = [T181.so3_to_su2(Q[i]) for i in range(nv)]

    # effective sheet-minus links in the plus frame: R_ij = S_i U-_ij S_j^dag
    R = {(a, b): S_base[a] @ um[(a, b)] @ S_base[b].conj().T
         for (a, b) in um}

    Wp = plaquette_product(up, squares)
    Wr = plaquette_product(R, squares)
    Wm_bare = plaquette_product(um, squares)

    rp = invariants(Wp)
    rr = invariants(Wr)
    rm = invariants(Wm_bare)

    # telescoping check: Tr(W_f^R) == Tr(bare minus plaquette)
    telescoping_err = max(abs(a["tr2"] - b["tr2"])
                          for a, b in zip(rr, rm))

    # relative curvature per face: angle difference between sheets
    rel_alpha = [abs(a["alpha"] - b["alpha"]) for a, b in zip(rp, rr)]
    rel_tr = [a["tr2"] - b["tr2"] for a, b in zip(rp, rr)]

    results = {
        "construction": "T183 bifocal covariant links; "
                        "R_ij = S_i U-_ij S_j^dag in plus frame",
        "faces": len(squares),
        "sheet_plus": {"summary": summarize(rp),
                       "faces_near_identity":
                           int(sum(r["alpha"] < 1e-6 for r in rp))},
        "sheet_minus_in_plus_frame": {"summary": summarize(rr)},
        "sheet_minus_bare": {"summary": summarize(rm)},
        "telescoping_tr2_max_err": telescoping_err,
        "relative": {
            "dalpha_mean": float(np.mean(rel_alpha)),
            "dalpha_max": float(np.max(rel_alpha)),
            "dalpha_mean_touching":
                float(np.mean([d for d, t in zip(rel_alpha, face_touches) if t])),
            "dalpha_mean_untouched":
                float(np.mean([d for d, t in zip(rel_alpha, face_touches) if not t])),
            "dtr2_mean": float(np.mean(np.abs(rel_tr))),
            "dtr2_max": float(np.max(np.abs(rel_tr))),
        },
    }

    # ---- gauge covariance test -------------------------------------
    rng = np.random.default_rng(183)
    G = [haar_su2(rng) for _ in range(nv)]
    up_g = {(a, b): G[a] @ U @ G[b].conj().T
            for (a, b), U in up.items()}
    um_g = {(a, b): G[a] @ U @ G[b].conj().T
            for (a, b), U in um.items()}
    S_g = [G[i] @ S_base[i] @ G[i].conj().T for i in range(nv)]  # adjoint
    # NOTE: with S -> G S G^dag the R links transform bifocally too
    R_g = {(a, b): S_g[a] @ um_g[(a, b)] @ S_g[b].conj().T
           for (a, b) in um_g}
    rp_g = invariants(plaquette_product(up_g, squares))
    rr_g = invariants(plaquette_product(R_g, squares))
    results["gauge_SU2_random"] = {
        "plus_dtr2_max": max_delta(rp_g, rp, "tr2"),
        "plus_dalpha_max": max_delta(rp_g, rp, "alpha"),
        "relframe_dtr2_max": max_delta(rr_g, rr, "tr2"),
        "relframe_dalpha_max": max_delta(rr_g, rr, "alpha"),
    }

    # ---- stabilizer sensitivity on the covariant object -------------
    configs = {
        "all_pi/2": {i: np.pi / 2 for i in deg},
        "all_pi": {i: np.pi for i in deg},
        "random_seed7": {i: float(np.random.default_rng(7)
                                  .uniform(-np.pi, np.pi)) for i in deg},
    }
    stab = []
    for name, alphas in configs.items():
        Qp, _ = T182.rotate_degenerate_frames(Q, E, alphas)
        S_p = [T181.so3_to_su2(Qp[i]) for i in range(nv)]
        R_p = {(a, b): S_p[a] @ um[(a, b)] @ S_p[b].conj().T
               for (a, b) in um}
        rr_p = invariants(plaquette_product(R_p, squares))
        stab.append({
            "config": name,
            "dtr2_max": max_delta(rr_p, rr, "tr2"),
            "dalpha_max": max_delta(rr_p, rr, "alpha"),
            "dnonab_max": max_delta(rr_p, rr, "nonab"),
        })
    results["stabilizer_covariant"] = stab

    out = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_COVARIANT_PLAQUETTE_HOLONOMY.json"
    out.write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    run()
