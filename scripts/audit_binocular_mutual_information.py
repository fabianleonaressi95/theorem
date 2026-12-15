#!/usr/bin/env python3
"""Binocular-channel mutual information audit.

Channel: stimulus S=(h_c,v_c,delta) -> per-eye deviations
(hL=h_c-d/2, hR=h_c+d/2) -> independent Gaussian noise ->
zone labels (zL,zR) in T x T (64 states).

Computes:
  I(S;Z_64)        true MI of the binocular channel
  I(S;Z_8)         monocular channel (left eye only) for
                   comparison -> information gain of 2nd eye
  I(S;sector(Z))   MI through the 4-sector label only ->
                   do the 49 mixed modes carry distinguishable
                   information beyond sector identity?
  bootstrap CI     replicate split for uncertainty
  convergence      MI vs obs-per-stimulus

Zone map = corrected bijective map from #1384:
  band in {0..3} x v_sign -> idx 0..7, bits=F_2^3.

Output: audits/BINOCULAR_MI.json
"""
import json
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "BINOCULAR_MI.json"

# ---- corrected zone map -----------------------------------------
edges = np.array([0.17213258, 0.3258972, 0.5186336])  # from #1384
def zone_idx_vec(h, v):
    band = np.searchsorted(edges, np.abs(h))      # 0..3
    vs = (v >= 0).astype(int)
    return band*2 + vs                            # 0..7

def sector_idx(zL, zR):
    """map pair -> sector code 0..3 = {1,7L,7R,49}"""
    out = np.full(zL.shape, 3, dtype=int)
    out[(zL==0)&(zR==0)] = 0
    out[(zR==0)&(zL!=0)] = 1
    out[(zL==0)&(zR!=0)] = 2
    return out

# ---- stimulus ensemble -------------------------------------------
rng = np.random.default_rng(3)
HC = np.linspace(-0.5, 0.5, 21)
VC = np.linspace(-0.3, 0.3, 11)
DC = np.linspace(-0.15, 0.15, 7)
STIM = [(h, v, d) for h in HC for v in VC for d in DC]
NS = len(STIM)
SIG = 0.05
NOBS = 300
REPS = 8

def channel(stimuli, nobs, seed):
    """returns counts NS x 64 for zone pairs, NS x 8 for
    left-eye-only, NS x 4 for sector labels."""
    r = np.random.default_rng(seed)
    cnt64 = np.zeros((len(stimuli), 64), dtype=np.int64)
    cnt8  = np.zeros((len(stimuli), 8), dtype=np.int64)
    cnt4  = np.zeros((len(stimuli), 4), dtype=np.int64)
    for i, (h, v, d) in enumerate(stimuli):
        hL, hR = h - d/2, h + d/2
        ohL = r.normal(hL, SIG, nobs); ovL = r.normal(v, SIG, nobs)
        ohR = r.normal(hR, SIG, nobs); ovR = r.normal(v, SIG, nobs)
        zL = zone_idx_vec(ohL, ovL); zR = zone_idx_vec(ohR, ovR)
        pair = zL*8 + zR
        cnt64[i] = np.bincount(pair, minlength=64)
        cnt8[i]  = np.bincount(zL, minlength=8)
        cnt4[i]  = np.bincount(sector_idx(zL, zR), minlength=4)
    return cnt64, cnt8, cnt4

def mi_from_counts(cnt):
    """I(S;Z) with uniform stimulus prior."""
    p = cnt / cnt.sum()
    ps = p.sum(1, keepdims=True)
    pz = p.sum(0, keepdims=True)
    nz = p > 0
    return float(np.sum(p[nz] * np.log2(p[nz] /
        (ps @ pz)[nz])))

def mi_reps(stimuli, nobs, reps, seed0):
    vals = []
    for r in range(reps):
        c64, c8, c4 = channel(stimuli, nobs, seed0 + r)
        vals.append((mi_from_counts(c64),
                     mi_from_counts(c8),
                     mi_from_counts(c4)))
    return np.array(vals)   # reps x 3

res = {"stimuli": NS, "sigma": SIG, "nobs": NOBS,
       "zone_map": "corrected bijective band x v_sign"}

# convergence: MI vs nobs
conv = {}
for nobs in (60, 150, 300, 900):
    v = mi_reps(STIM[::4], nobs, 4, 100)   # subset for speed
    conv[nobs] = {"I64": float(v[:,0].mean()),
                  "I8": float(v[:,1].mean()),
                  "I4": float(v[:,2].mean())}
res["convergence"] = conv

# full run on all stimuli
full = mi_reps(STIM, NOBS, REPS, 200)
res["mutual_information"] = {
    "I_S_Z64_binocular_bits": {
        "mean": float(full[:,0].mean()),
        "std": float(full[:,0].std()),
        "ci95": [float(full[:,0].mean()-1.96*full[:,0].std()),
                 float(full[:,0].mean()+1.96*full[:,0].std())]},
    "I_S_Z8_monocular_bits": {
        "mean": float(full[:,1].mean()),
        "std": float(full[:,1].std())},
    "I_S_sector4_bits": {
        "mean": float(full[:,2].mean()),
        "std": float(full[:,2].std())},
    "second_eye_gain_bits":
        float(full[:,0].mean()-full[:,1].mean()),
    "fine_structure_gain_bits":
        float(full[:,0].mean()-full[:,2].mean()),
}
res["interpretation"] = {
    "binocular_vs_monocular":
        "I64 - I8 = information added by second eye",
    "sector_vs_full":
        "I64 - I4 = information in fine structure beyond "
        "the 4 ANOVA sectors -- measures whether the 49 "
        "mixed modes carry distinguishable signal",
    "max_bits": 6.0,
}
res["verdict"] = {
    "true_binocular_MI": "computed on 64-state channel",
    "uncertainty": "bootstrap replicates, CI reported",
    "honest_limits": "MI is channel capacity under this "
        "noise model, NOT ideal-observer performance "
        "(needs decision task + loss); zone edges are "
        "quantile-fixed on synthetic scene",
    "status": "binocular channel audited; second-eye and "
        "49-sector contributions quantified",
}
OUT.write_text(json.dumps(res, indent=2, default=str))
mi=res["mutual_information"]
print(json.dumps({k: (round(v["mean"],3) if isinstance(v,dict)
      and "mean" in v else v)
      for k,v in mi.items() if k.endswith("bits") or
      k in ("second_eye_gain_bits","fine_structure_gain_bits")},
      indent=2))
print("convergence I64:", {k:round(v["I64"],3)
      for k,v in conv.items()})
