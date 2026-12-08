#!/usr/bin/env python3
"""T209: Q6 cut-and-project geometry for PSU + discrete Hodge.

TASK A: orthogonal decomposition R^6 = E_par (+) E_perp, 3+3.
  Candidates:
   D1 'sector':    E_par=span(e0,e1,e2), E_perp=span(e3,e4,e5)
                   -- preserves FULL G0 = B3 x B3.
   D2 'diagonal':  E_par=span{(e_i+e_{i+3})/sqrt2}
                   E_perp=span{(e_i-e_{i+3})/sqrt2}
                   -- preserves only diagonal B3 (simultaneous
                   signed permutations); sector swap becomes
                   internal parity.
  Projector identities verified exactly (dyadic entries).

TASK B: x(v)=v-1/2*1 centered; project 64 vertices; collisions,
  multiplicities, radii, angular distribution.

TASK C: windows in E_perp -- ball and cube windows; does any
  natural window select exactly the 20 lat=0 vertices?
  Compare radial coordinate vs popcount ansatz.

TASK D: nondegenerate metric G = blkdiag(g_par I_3, g_perp I_3)
  on E_par(+)E_perp; dual complex: algebraic only -- barycentric
  dual of cubical cells is not cubical and cut-and-project does
  not supply one for the finite vertex set -> star remains
  obstructed, documented not manufactured.

TASK E: T201 channel vertex shadow transported through
  projections; ranks/sv; throat overlap only via compatible maps.

Outputs audits/Q6_T209_CUT_PROJECT.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

ROOT = Path(__file__).resolve().parent.parent


def projectors(kind):
    """Return (P_par, P_perp) 6x6 exact projectors."""
    if kind == "sector":
        Pp = np.diag([1, 1, 1, 0, 0, 0]).astype(float)
        Pq = np.diag([0, 0, 0, 1, 1, 1]).astype(float)
    elif kind == "diagonal":
        Q = np.zeros((6, 6))
        for i in range(3):
            Q[i, i] = Q[i, i + 3] = 1 / np.sqrt(2)
            Q[i + 3, i] = -1 / np.sqrt(2)
            Q[i + 3, i + 3] = 1 / np.sqrt(2)
        # E_par = first 3 cols of Q? Build via subspace proj:
        # E_par spanned by u_i=(e_i+e_{i+3})/sqrt2 ; E_perp by
        # w_i=(e_i-e_{i+3})/sqrt2.  {u_i,w_i} orthonormal.
        U = np.zeros((6, 3)); W = np.zeros((6, 3))
        for i in range(3):
            U[i, i] = U[i + 3, i] = 1 / np.sqrt(2)
            W[i, i] = 1 / np.sqrt(2)
            W[i + 3, i] = -1 / np.sqrt(2)
        Pp = U @ U.T
        Pq = W @ W.T
    else:
        raise ValueError(kind)
    return Pp, Pq


def proj_check(Pp, Pq):
    I = np.eye(6)
    return {
        "Pp^2-Pp": float(np.abs(Pp @ Pp - Pp).max()),
        "Pq^2-Pq": float(np.abs(Pq @ Pq - Pq).max()),
        "PpPq": float(np.abs(Pp @ Pq).max()),
        "Pp+Pq-I": float(np.abs(Pp + Pq - I).max()),
        "sym": bool(np.allclose(Pp, Pp.T) and
                    np.allclose(Pq, Pq.T)),
        "rank_Pp": int(round(np.linalg.matrix_rank(Pp))),
    }


def vertices_x():
    xs = []
    for v in range(64):
        b = np.array([(v >> i) & 1 for i in range(6)], float)
        xs.append(b - 0.5)
    return np.array(xs)


def analyze(kind):
    Pp, Pq = projectors(kind)
    X = vertices_x()
    Xp = X @ Pp.T
    Xq = X @ Pq.T
    # unique projected points + multiplicities (round to 1e-9)
    def uniq(A):
        keys = {}
        for i, row in enumerate(A):
            k = tuple(np.round(row, 9))
            keys.setdefault(k, []).append(i)
        return keys
    up, uq = uniq(Xp), uniq(Xq)
    mult_p = sorted(len(v) for v in up.values())
    mult_q = sorted(len(v) for v in uq.values())
    res = {
        "kind": kind,
        "projector_identities": proj_check(Pp, Pq),
        "n_unique_parallel": len(up),
        "parallel_mult": {str(m): mult_p.count(m)
                          for m in set(mult_p)},
        "n_unique_perp": len(uq),
        "perp_mult": {str(m): mult_q.count(m)
                      for m in set(mult_q)},
        "Xp_norm_range": [float(np.linalg.norm(Xp, axis=1).min()),
                          float(np.linalg.norm(Xp, axis=1).max())],
        "Xq_norm_range": [float(np.linalg.norm(Xq, axis=1).min()),
                          float(np.linalg.norm(Xq, axis=1).max())],
    }
    return Pp, Pq, Xp, Xq, res


def window_scan(Xq, throat_idx):
    """Ball + cube windows in E_perp; which select exactly the
    20 throat vertices?"""
    n = np.linalg.norm(Xq, axis=1)
    order = np.argsort(n)
    out = {"ball": [], "cube": []}
    # ball: prefix sizes that equal a subset containing throat?
    # window selects vertices with |Xq|<=rho -> prefix in sorted
    # order.  Check each prefix's throat count.
    thr = set(throat_idx)
    for i in range(1, 65):
        sel = set(order[:i].tolist())
        c = len(sel & thr)
        if c == 20 and i >= 20:
            out["ball"].append({"radius": float(n[order[i-1]]),
                                "n_selected": i})
            break
    # also: does ANY ball window select exactly the throat set?
    exact = None
    for i in range(1, 65):
        sel = set(order[:i].tolist())
        if sel == thr:
            exact = {"radius": float(n[order[i-1]]),
                     "n_selected": i}
            break
    out["ball_exact_throat"] = exact
    # cube window: max |coord| <= t
    m = np.abs(Xq).max(axis=1)
    for t in sorted(set(np.round(m, 9))):
        sel = set(np.where(m <= t + 1e-12)[0].tolist())
        if sel == thr:
            out["cube_exact_throat"] = {"t": float(t),
                                        "n": len(sel)}
            break
    else:
        out["cube_exact_throat"] = None
    return out


def throat_analysis(Xp, throat_idx):
    T = Xp[throat_idx]
    r = np.linalg.norm(T, axis=1)
    # radial coord vs popcount l
    l_pop = np.array([(bin(v).count("1") - 3) / 3.0 * 1.3
                      for v in throat_idx])
    # angles: normalize nonzero rows
    norms = np.linalg.norm(T, axis=1, keepdims=True)
    U = np.divide(T, norms, out=np.zeros_like(T), where=norms > 1e-12)
    # pairwise angular distances on S^2
    G = U @ U.T
    iu = np.triu_indices(len(U), 1)
    ang = np.arccos(np.clip(G[iu], -1, 1))
    return {
        "n_throat": len(throat_idx),
        "Xp_radius_min": float(r.min()),
        "Xp_radius_max": float(r.max()),
        "Xp_radius_mean": float(r.mean()),
        "radius_vs_lpop_corr": float(np.corrcoef(r, np.abs(l_pop))[0, 1])
        if r.std() > 0 else None,
        "angular_dist_min": float(ang.min()),
        "angular_dist_max": float(ang.max()),
        "angular_dist_mean": float(ang.mean()),
        "on_sphere": bool(np.allclose(r, r[0], atol=1e-9)),
        "note": ("Throat points lie on S^2 in E_par only if "
                 "|Xp| constant -- check on_sphere flag.")}


def metric_block(gpar=1.0, gperp=1.3):
    """Nondegenerate G on R^6 = E_par(+)E_perp: Euclidean blocks
    in the adapted basis.  PSU-inspired anisotropy deferred --
    documented as limitation."""
    return {"g_parallel": gpar, "g_perp": gperp,
            "form": "blkdiag(g_par I_3, g_perp I_3) in "
                    "(E_par,E_perp) coordinates"}


def v6_transport():
    """T201 channel vertex shadow -> projections."""
    try:
        T = np.load(ROOT / "audits/Q6_T201_intertwiner.npy")
        import scripts.audit_q6_kernel_mixed as KM
        V11 = KM.mixed_basis()
        Mm = T @ V11
        _, _, vt = np.linalg.svd(Mm, full_matrices=False)
        sub64 = V11 @ vt[:6].T          # 64 x 6 vertex functions
    except Exception as e:
        return {"error": str(e)}
    eq = [v for v in range(64) if bin(v).count("1") == 3]
    out = {"vertex_shadow_eq_shape": list(sub64[eq].shape)}
    out["eq_rank"] = int(np.linalg.matrix_rank(sub64[eq]))
    out["eq_sv"] = [float(x) for x in
                    np.linalg.svd(sub64[eq], compute_uv=False)]
    # transport: pullback of channel to projected point cloud.
    # Sector decomposition: Xp depends only on sign bits ->
    # channel averaged over rep fibers.
    for kind in ("sector", "diagonal"):
        Pp, Pq = projectors(kind)
        X = vertices_x()
        Xp = np.round(X @ Pp.T, 9)
        keys = {}
        for i, row in enumerate(Xp):
            keys.setdefault(tuple(row), []).append(i)
        # distinct parallel points
        pts = sorted(keys)
        M = np.zeros((len(pts), 6))
        for j, p in enumerate(pts):
            idx = keys[p]
            M[j] = sub64[idx].mean(axis=0)
        out[kind] = {
            "n_distinct_parallel_pts": len(pts),
            "transported_rank": int(np.linalg.matrix_rank(M)),
            "transported_sv": [float(x) for x in
                               np.linalg.svd(M, compute_uv=False)
                               [:6]],
        }
    return out


def run():
    throat_idx = [v for v in range(64)
                  if bin(v).count("1") == 3]
    out = {"throat_vertices": len(throat_idx)}
    res = {}
    for kind in ("sector", "diagonal"):
        Pp, Pq, Xp, Xq, a = analyze(kind)
        a["windows"] = window_scan(Xq, throat_idx)
        a["throat"] = throat_analysis(Xp, throat_idx)
        res[kind] = a
    out["decompositions"] = res
    out["metric"] = metric_block()
    out["v6"] = v6_transport()
    out["dual_complex_status"] = (
        "ALGEBRAIC ONLY: cubical cells have no cubical barycentric "
        "dual; cut-and-project of the finite vertex set does not "
        "produce a cellulation of I^6 either.  No star constructed "
        "-- obstruction documented per TASK D.15.")
    out["limitations"] = [
        "Decompositions tested are rational (sector / Hadamard-"
        "type diagonal); no irrational-slope cut-and-project "
        "window is established -- finite projection only.",
        "Window selection of 20 vertices NOT confirmed unless "
        "window_scan shows an exact match.",
        "Metric G is a block-Euclidean ansatz; PSU spatial metric "
        "not pulled back (rank-3 obstruction from T208 stands).",
        "No V6->H^2 claim: only vertex-shadow ranks reported.",
    ]
    path = ROOT / "audits/Q6_T209_CUT_PROJECT.json"
    path.write_text(json.dumps(out, indent=2, default=float))
    print(json.dumps(out, indent=2, default=float)[:6000])


if __name__ == "__main__":
    run()
