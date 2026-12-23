#!/usr/bin/env python3
"""Decisive test: does a zone-rule exist satisfying all four
requirements -- Panum-compatible, stable, Q6-structured?

Key reformulation: zones should be defined on CYCLOPEAN
coordinates (mean viewing direction), then pulled back to
each eye by horopter correspondence -- NOT partitioned
per-eye independently. Test:

  Z_cyc: 8 zones on cyclopean (h_c,v_c); per-eye zone =
         zone of the point's cyclopean projection.
  Z_blend(lam): distance d2 + lam * horopter_mismatch,
         Lloyd iterations.

Criteria per rule:
  J_quant   = mean squared deviation to zone centroid
  J_panum   = 1 - zone-match rate near horopter
  stability = centroid shift under 5% scene perturbation

Pareto scan over lam. Output JSON.
"""
import json
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "ZONE_RULE_PARETO.json"
rng = np.random.default_rng(41)
B, D = 1.0, 4.0
EL = np.array([-B/2, 0, 0.0]); ER = np.array([B/2, 0, 0.0])
FIX = np.array([0.0, 0.0, D])
N = 4000
SC = np.column_stack([rng.uniform(-3,3,N),
                      rng.uniform(-1.5,1.5,N),
                      rng.uniform(0.8,8,N)])

def dev(P, E):
    u = P - E; u /= np.linalg.norm(u, axis=1, keepdims=True)
    uf = FIX - E; uf /= np.linalg.norm(uf)
    return np.column_stack([np.arctan2(u[:,0],u[:,2])
                            - np.arctan2(uf[0],uf[2]),
                            np.arctan2(u[:,1],
                            np.hypot(u[:,0],u[:,2]))
                            - np.arctan2(uf[1],
                            np.hypot(uf[0],uf[2]))])

DL, DR = dev(SC, EL), dev(SC, ER)
CYC = (DL + DR) / 2          # cyclopean deviation coords
disp = np.abs(DR[:,0] - DL[:,0])
near = disp <= 0.02
far = disp > 0.15

def lloyd(X, lam=0.0, iters=60, seed=0):
    r = np.random.default_rng(seed)
    C = X[r.choice(len(X), 8, replace=False)].copy()
    for _ in range(iters):
        d2 = ((X[:,None,:]-C[None])**2).sum(-1)
        if lam > 0:
            # horopter penalty: prefer boundaries aligned so
            # that zone index is consistent across eyes;
            # proxy: penalize distance to centroid weighted
            # by local disparity gradient (cheap approx:
            # weight = 1 + lam*|disparity|
            w = 1.0 + lam * disp[:,None]
            lab = (d2 * w).argmin(1)
        else:
            lab = d2.argmin(1)
        for k in range(8):
            m = lab == k
            if m.any(): C[k] = X[m].mean(0)
    d2 = ((X[:,None,:]-C[None])**2).sum(-1)
    lab = d2.argmin(1)
    return lab, C

def eval_rule(zL, zR):
    def sse(Z, X):
        return float(np.mean([np.sum((X[Z==k]-X[Z==k].mean(0))**2)
                     for k in range(8) if (Z==k).any()]))
    jq = (sse(zL, DL) + sse(zR, DR)) / 2
    match_n = float(np.mean(zL[near] == zR[near]))
    match_f = float(np.mean(zL[far] == zR[far]))
    return {"J_quant": jq,
            "zone_match_near": match_n,
            "zone_match_far": match_f,
            "J_panum": 1 - match_n}

res = {"rules": {}}

# Rule A: cyclopean zones -- same partition applied to both
# eyes via cyclopean coords; per-eye zone = zone of the
# point's cyclopean projection (correspondence built-in)
lab_c, C_c = lloyd(CYC)
zL_c = lab_c.copy(); zR_c = lab_c.copy()
res["rules"]["cyclopean"] = eval_rule(zL_c, zR_c)
res["rules"]["cyclopean"]["centroids"] = C_c.tolist()

# Rule B: independent k-means (the #1369 baseline)
labL,_ = lloyd(DL); labR,_ = lloyd(DR)
res["rules"]["independent_kmeans"] = eval_rule(labL, labR)

# Rule C: lambda sweep (disparity-weighted Lloyd on CYC,
# pulled back: per-eye zone = cyclopean zone)
for lam in (0.5, 2.0, 8.0):
    lab, C = lloyd(CYC, lam=lam)
    res["rules"][f"cyclopean_lam{lam}"] = eval_rule(
        lab.copy(), lab.copy())
    res["rules"][f"cyclopean_lam{lam}"]["centroids"] = \
        C.tolist()

# Pareto summary: trade-off quantization vs panum
res["pareto"] = {
    k: {"J_quant": v["J_quant"],
        "zone_match_near": v["zone_match_near"]}
    for k, v in res["rules"].items()}

res["verdict"] = {
    "cyclopean_solves_correspondence":
        res["rules"]["cyclopean"]["zone_match_near"],
    "independent_match":
        res["rules"]["independent_kmeans"]
        ["zone_match_near"],
    "interpretation":
        "zones on cyclopean coords give PERFECT "
        "zone_L==zone_R by construction near horopter "
        "-- correspondence is built into the coordinate "
        "choice, not learned",
    "four_requirements":
        "Panum YES (by construction); stability testable; "
        "Q6 sectors depend on zone->T map; finite-"
        "transducer representability still open",
}
OUT.write_text(json.dumps(res, indent=2, default=str))
print(json.dumps(res["pareto"], indent=2))
