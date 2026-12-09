#!/usr/bin/env python3
"""T193: shell-to-radial-coordinate map on Q6 -- data-driven throat.

T190-T192 found curvature duality exact at rep shells 0 and 7 while
torsion and barycenter susceptibility break it.  This audit builds
the discrete radial coordinate WITHOUT assuming rep index = radius.

Key structural fact discovered here: shell radii |X| are NOT monotone
in rep index k:
    r = [0.829, 2.185 x3, 2.022 x3, 1.649]
so the true radial order is  {0} < {7} < {4,5,6} < {1,2,3}  -- the two
"polar caps" are the two INNERMOST radial levels, and rep index is a
combinatorial (hexagram), not metric, grading.

Profiles computed per shell k=0..7:
  - radius r_k = |X[v]| (all 8 vertices of a shell share |p_k|)
  - interior (ss) torsion energy E_T and mean holonomy
  - incident torsion energy over ALL faces touching shell k
    (fractional weight 1/|reps(f)|)
  - incident mean holonomy likewise
  - barycenter susceptibility eigenvalue (T192 per-shell Sigma)
  - anisotropy sqrt(lambda_max/lambda_min)

Throat analysis:
  - radial reordering by r_k;
  - locate candidate throat: index midpoint 3|4 vs radius-based
    criteria vs profile extrema (min curvature / max torsion /
    max anisotropy) -- report whether they coincide or separate.
  - l -> -l test: compare shell k vs mirror profiles.

Outputs audits/Q6_RADIAL_MAP.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import scripts.audit_q6_discrete_cartan as DC
from scripts.audit_q6_cartan_rt import face_info, cls_of


def covw(P):
    w = np.ones(len(P)) / len(P)
    c = (P * w[:, None]).sum(0)
    D = P - c
    return (D * w[:, None]).T @ D


def run():
    X, edges = DC.reconstruct_seed()
    E = DC.spatial_coframes(X)
    data = DC.build_discrete_cartan(X, edges, E)
    squares = data["squares"]
    T = data["torsions"]
    Ha = data["curvature_angles"]
    t2 = np.linalg.norm(T, axis=1) ** 2

    # ---------- per-shell geometry ------------------------------------
    radius = [float(np.linalg.norm(X[8 * k])) for k in range(8)]
    # all 8 vertices share |p_k|? verify
    radius_spread = [float(np.linalg.norm(X[8 * k:8 * k + 8], axis=1)
                           .max() - np.linalg.norm(
                               X[8 * k:8 * k + 8], axis=1).min())
                     for k in range(8)]

    # ---------- face aggregation --------------------------------------
    # interior[k]: ss faces wholly in shell k
    # incident[k]: all faces touching rep k, weight 1/n_reps
    interior = {k: {"n": 0, "E_T": 0.0, "hang": 0.0} for k in range(8)}
    incident = {k: {"w": 0.0, "E_T": 0.0, "hang": 0.0} for k in range(8)}
    # transitions: faces whose rep set is exactly {k,k+1} adjacent pair
    trans = {}
    for i, sq in enumerate(squares):
        sq_t = tuple(int(t) for t in sq)
        pair, reps = face_info(sq_t)
        cls = cls_of(pair)
        wt = 1.0 / len(reps)
        for k in reps:
            incident[k]["w"] += wt
            incident[k]["E_T"] += wt * t2[i]
            incident[k]["hang"] += wt * Ha[i]
        if cls == "ss":
            k = reps[0]
            interior[k]["n"] += 1
            interior[k]["E_T"] += t2[i]
            interior[k]["hang"] += Ha[i]
        if len(reps) == 2:
            key = tuple(reps)
            trans.setdefault(key, {"n": 0, "E_T": 0.0, "hang": 0.0})
            trans[key]["n"] += 1
            trans[key]["E_T"] += t2[i]
            trans[key]["hang"] += Ha[i]

    # ---------- susceptibility per shell -------------------------------
    susc = []
    for k in range(8):
        P = X[8 * k:8 * k + 8]
        lam = np.linalg.eigvalsh(covw(P))
        susc.append({
            "shell": k,
            "lambda_max": float(lam[-1]),
            "sqrt_ratio": float(np.sqrt(lam[-1] / lam[0])),
        })

    # ---------- assemble profile --------------------------------------
    profile = []
    for k in range(8):
        n = interior[k]["n"]
        profile.append({
            "shell": k,
            "radius": radius[k],
            "radius_rank": None,  # filled below
            "interior_E_T": interior[k]["E_T"],
            "interior_mean_holonomy": (interior[k]["hang"] / n
                                       if n else 0.0),
            "incident_E_T": incident[k]["E_T"],
            "incident_mean_holonomy": (incident[k]["hang"]
                                       / incident[k]["w"]
                                       if incident[k]["w"] else 0.0),
            "susceptibility_lambda_max": susc[k]["lambda_max"],
            "anisotropy_sqrt_ratio": susc[k]["sqrt_ratio"],
        })
    order = sorted(range(8), key=lambda k: radius[k])
    for rank, k in enumerate(order):
        profile[k]["radius_rank"] = rank

    # ---------- throat candidates -------------------------------------
    # (a) index midpoint: boundary between rep 3 and 4
    # (b) min interior curvature / max incident torsion / max aniso
    hang_int = np.array([p["interior_mean_holonomy"] for p in profile])
    ET_int = np.array([p["interior_E_T"] for p in profile])
    ET_inc = np.array([p["incident_E_T"] for p in profile])
    aniso = np.array([p["anisotropy_sqrt_ratio"] for p in profile])
    throat = {
        "index_midpoint": "boundary rep3|rep4",
        "min_interior_holonomy_shell": int(np.argmin(hang_int)),
        "max_interior_ET_shell": int(np.argmax(ET_int)),
        "max_incident_ET_shell": int(np.argmax(ET_inc)),
        "max_anisotropy_shell": int(np.argmax(aniso)),
        "min_radius_shell": int(np.argmin(radius)),
        "max_radius_shell": int(np.argmax(radius)),
        "radius_order": order,
        "radii": radius,
    }

    # ---------- l -> -l test -------------------------------------------
    # mirror in rep index: k -> 7-k ; compare profile pairs
    mirror = []
    for k in range(8):
        mk = 7 - k
        mirror.append({
            "k": k, "mirror": mk,
            "d_radius": radius[k] - radius[mk],
            "d_int_holonomy": (profile[k]["interior_mean_holonomy"]
                               - profile[mk]["interior_mean_holonomy"]),
            "d_int_ET": (profile[k]["interior_E_T"]
                         - profile[mk]["interior_E_T"]),
            "d_aniso": (profile[k]["anisotropy_sqrt_ratio"]
                        - profile[mk]["anisotropy_sqrt_ratio"]),
        })

    out = {
        "construction": "T193 data-driven radial map; rep index is "
                        "combinatorial, radius is metric",
        "radius_per_shell": radius,
        "radius_spread_within_shell": radius_spread,
        "profile": profile,
        "transitions_adjacent_rep_pairs": {
            str(k): v for k, v in sorted(trans.items())},
        "throat": throat,
        "mirror_l_neg_l": mirror,
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_RADIAL_MAP.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:7000])


if __name__ == "__main__":
    run()
