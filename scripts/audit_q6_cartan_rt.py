#!/usr/bin/env python3
"""T190: discrete Cartan (R,T) certificate on Q6, sector-resolved.

T184-T189 built the SU(2) relative curvature on the two-sheet
connection.  This audit uses the canonical SO(3) discrete Cartan
construction of audit_q6_discrete_cartan.build_discrete_cartan --
coframe edge increments theta_(g->h) = E_g (X_h - X_g), minimal
radial-rotation links, face torsion = developed boundary closure
defect, face curvature = ordered link holonomy -- and resolves both
observables by the T188 bit-grading sectors:

  F_ss = {01,02,12}  intra-shell (angular)
  F_sr = 9 mixed planes
  F_rr = {34,35,45}  inter-shell (radial)

Tests:
  A. Per-class energies: E_T = sum |T_f|^2, curvature angle stats,
     for ss / sr / rr.  Hypothesis under test: curvature concentrates
     in ss while torsion concentrates in sr/rr (the T189 complement).
  B. Per-shell resolution: ss faces belong to one rep shell k=v>>3;
     report E_T and curvature per shell k=0..7, and the polar-cap
     comparison (shells 0 and 7 = PSU / Anti-Twin candidates).
  C. PSU <-> Anti-Twin exchange: bit-complement map v -> v^63 sends
     rep k -> 7-k and sign s -> 7-s.  Compare the (T,H) distributions
     on the two halves of the carrier and test reflection asymmetry.
  D. Joint (R,T) classification per face: count faces by
     (torsion>0?, curvature>0?) to identify pure-disclination,
     pure-dislocation and mixed sectors.

Outputs audits/Q6_CARTAN_RT.json.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, spatial_coframes, build_discrete_cartan,
    gauge_covariance_audit, q6_squares)

SS = {(0, 1), (0, 2), (1, 2)}
RR = {(3, 4), (3, 5), (4, 5)}


def face_info(square):
    """Axis pair and rep indices touched by a square (g,j,k,l)."""
    g, j, k, l = (int(t) for t in square)
    a = int(round(np.log2(g ^ j)))
    b = int(round(np.log2(g ^ l)))
    if a > b:
        a, b = b, a
    reps = sorted({v >> 3 for v in (g, j, k, l)})
    return (a, b), reps


def cls_of(pair):
    if pair in SS:
        return "ss"
    if pair in RR:
        return "rr"
    return "sr"


def run():
    X, edges = reconstruct_seed()
    E = spatial_coframes(X)
    data = build_discrete_cartan(X, edges, E)
    squares = data["squares"]
    T = data["torsions"]                    # (240,3)
    H_ang = data["curvature_angles"]        # (240,)
    tnorm = np.linalg.norm(T, axis=1)

    # ---------- per-face classification -------------------------------
    rows = []
    for i, sq in enumerate(squares):
        pair, reps = face_info(sq)
        cls = cls_of(pair)
        rows.append({
            "i": i, "cls": cls, "pair": pair, "reps": reps,
            "t2": float(tnorm[i] ** 2),
            "tnorm": float(tnorm[i]),
            "hang": float(H_ang[i]),
            "shell": reps[0] if cls == "ss" else None,
        })

    # ---------- A. class energies -------------------------------------
    classes = {}
    for cls in ("ss", "sr", "rr"):
        sel = [r for r in rows if r["cls"] == cls]
        classes[cls] = {
            "n": len(sel),
            "E_T": float(sum(r["t2"] for r in sel)),
            "mean_tnorm": float(np.mean([r["tnorm"] for r in sel])),
            "mean_holonomy_angle": float(np.mean([r["hang"]
                                                  for r in sel])),
            "sum_holonomy_angle": float(sum(r["hang"] for r in sel)),
        }
    tot_T = sum(classes[c]["E_T"] for c in classes)
    for c in classes:
        classes[c]["share_E_T"] = classes[c]["E_T"] / tot_T

    # ---------- B. per-shell ------------------------------------------
    shell = {k: {"n": 0, "E_T": 0.0, "hang_sum": 0.0}
             for k in range(8)}
    for r in rows:
        if r["cls"] == "ss":
            s = shell[r["shell"]]
            s["n"] += 1
            s["E_T"] += r["t2"]
            s["hang_sum"] += r["hang"]
    for k in shell:
        shell[k]["mean_holonomy_angle"] = (
            shell[k]["hang_sum"] / shell[k]["n"]
            if shell[k]["n"] else 0.0)
        vals = np.array([r["hang"] for r in rows
                         if r["cls"] == "ss" and r["shell"] == k])
        shell[k]["holonomy_all_exact_2pi3"] = bool(
            len(vals) and np.allclose(vals, 2.0 * np.pi / 3.0,
                                      atol=1e-12))
        shell[k]["holonomy_min"] = float(vals.min()) if len(vals) else 0.0
        shell[k]["holonomy_max"] = float(vals.max()) if len(vals) else 0.0

    # polar-cap faces: all four vertices in shell 0 or shell 7
    cap_faces = {"shell0": [], "shell7": []}
    for i, sq in enumerate(squares):
        reps = {int(v) >> 3 for v in sq}
        if reps == {0}:
            cap_faces["shell0"].append(i)
        if reps == {7}:
            cap_faces["shell7"].append(i)
    cap_stats = {}
    for name, idxs in cap_faces.items():
        cap_stats[name] = {
            "n_faces": len(idxs),
            "E_T": float(sum(rows[i]["t2"] for i in idxs)),
            "mean_tnorm": float(np.mean([rows[i]["tnorm"]
                                         for i in idxs])) if idxs else 0,
            "mean_holonomy": float(np.mean([rows[i]["hang"]
                                            for i in idxs])) if idxs else 0,
        }
    # throat region: faces whose reps straddle the middle (contain both
    # a rep <=3 and a rep >=4)
    throat = [i for i, sq in enumerate(squares)
              if len({int(v) >> 3 for v in sq}) > 1
              and min(int(v) >> 3 for v in sq) <= 3
              and max(int(v) >> 3 for v in sq) >= 4]
    cap_stats["throat_mixed"] = {
        "n_faces": len(throat),
        "E_T": float(sum(rows[i]["t2"] for i in throat)),
        "mean_holonomy": float(np.mean([rows[i]["hang"]
                                        for i in throat])) if throat else 0,
    }

    # ---------- C. PSU <-> Anti-Twin exchange --------------------------
    # complement map c(v) = v ^ 63 sends rep k -> 7-k, sign s -> 7-s.
    # For each face find its complement face index.
    sq_index = {tuple(int(t) for t in sq): i for i, sq in
                enumerate(squares)}
    pairs_p = []
    for i, sq in enumerate(squares):
        comp = tuple(int(t) ^ 63 for t in sq)
        # canonicalize order as in q6_squares output
        comp_sorted = tuple(sorted(comp))
        # find matching square regardless of vertex order
        match = None
        for cand in (comp, tuple(reversed(comp))):
            key = tuple(sorted(cand))
            # squares are stored as (g,j,k,l); search by vertex set
        # simpler: build vertex-set index
        vs = frozenset(int(t) ^ 63 for t in sq)
        for j, sq2 in enumerate(squares):
            if frozenset(int(t) for t in sq2) == vs:
                match = j
                break
        if match is not None and match != i:
            pairs_p.append((i, match))
    # unique unordered pairs
    seen = set()
    upairs = []
    for a, b in pairs_p:
        key = (min(a, b), max(a, b))
        if key not in seen:
            seen.add(key)
            upairs.append(key)
    # compare |T| and holonomy on PSU-half vs AT-half faces:
    # PSU half = all reps <= 3 ; AT half = all reps >= 4
    def half_stats(idxs):
        if not idxs:
            return None
        return {
            "n": len(idxs),
            "E_T": float(sum(rows[i]["t2"] for i in idxs)),
            "mean_holonomy": float(np.mean([rows[i]["hang"]
                                            for i in idxs])),
        }
    psu_idx = [i for i, sq in enumerate(squares)
               if max(int(v) >> 3 for v in sq) <= 3]
    at_idx = [i for i, sq in enumerate(squares)
              if min(int(v) >> 3 for v in sq) >= 4]
    mid_idx = [i for i in range(240)
               if i not in set(psu_idx) | set(at_idx)]

    # reflection asymmetry: for each complementary face pair compare
    # torsion norm and holonomy angle
    refl = []
    for a, b in upairs:
        refl.append({
            "dt2": rows[a]["t2"] - rows[b]["t2"],
            "dhang": rows[a]["hang"] - rows[b]["hang"],
        })
    refl_dt2 = np.array([r["dt2"] for r in refl])
    refl_dh = np.array([r["dhang"] for r in refl])

    # ---------- D. joint (R,T) face classes ----------------------------
    t_eps, h_eps = 1e-10, 1e-10
    quad = Counter()
    for r in rows:
        tb = r["tnorm"] > t_eps
        hb = r["hang"] > h_eps
        quad[("T" if tb else "-") + ("H" if hb else "-")] += 1

    out = {
        "construction": "T190 sector-resolved discrete Cartan (R,T) "
                        "on Q6; conventions of audit_q6_discrete_cartan",
        "class_summary": classes,
        "per_shell_ss": shell,
        "cap_stats": cap_stats,
        "psu_at": {
            "n_complement_pairs": len(upairs),
            "psu_half": half_stats(psu_idx),
            "at_half": half_stats(at_idx),
            "mid_faces": half_stats(mid_idx),
            "refl_dt2_mean": float(np.mean(np.abs(refl_dt2))),
            "refl_dt2_max": float(np.max(np.abs(refl_dt2))),
            "refl_dhang_mean": float(np.mean(np.abs(refl_dh))),
            "refl_dhang_max": float(np.max(np.abs(refl_dh))),
        },
        "joint_RT_classes": {k: v for k, v in quad.items()},
        "totals": {
            "E_T_total": float(tot_T),
            "faces_T_nonzero": int(np.count_nonzero(tnorm > t_eps)),
            "faces_H_nonzero": int(np.count_nonzero(H_ang > h_eps)),
        },
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_CARTAN_RT.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:6000])


if __name__ == "__main__":
    run()
