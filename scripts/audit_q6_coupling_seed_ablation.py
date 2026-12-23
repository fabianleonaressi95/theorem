#!/usr/bin/env python3
"""Q6 coupling: seed replication + targeted ablation.

Extends #1401 (100-trajectory LHS stability audit).
Two discriminating tests, same model/observables/metrics:

 PART 1 -- SEED REPLICATION:
   rerun the identical 100x10 LHS ensemble with two
   independent seeds (20261216, 20261217) plus the
   original 20261215. For each key metric compare
   per-seed bootstrap CIs: overlapping CIs => the
   ensemble result is not a single-design accident.

 PART 2 -- TARGETED ABLATION (dose-response):
   the Pearson sensitivity scan flagged vz0 (r~-0.64)
   and right_eye_dy (r~+0.22) as the strongest
   associations with single-eye event rates. Replace
   correlation with controlled dose-response:
   for each ablated parameter, fix it at K levels
   spanning its range while the other 9 parameters are
   LHS-sampled (25 trajectories per level).
   Params: vz0 (7 levels), right_eye_dy (5),
   right_eye_dz (5).

Metrics per trajectory: identical analyze() from
#1401 (L1 corr, L2 sectors, L3 ANOVA energies,
L4 refined rates). Uncertainty: trajectory-level
bootstrap, never pooled steps.

Output: audits/Q6_COUPLING_SEED_ABLATION.json
"""
import json
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_q6_coupling_stability import (  # noqa: E402
    PARAMS, lhs, analyze, boot, N_TRAJ, BOOTSTRAPS)

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "Q6_COUPLING_SEED_ABLATION.json"
res = {}

SEEDS = [20261215, 20261216, 20261217]
KEY_METRICS = [
 "L1_corr_dh_LR", "L1_corr_dv_LR",
 "L2_single_eye_rate", "L2_7L_rate", "L2_7R_rate",
 "L4_single_eye_rate",
]
ANOVA_COMPS = ["V0", "VL", "VR", "VM"]

def ensemble(seed, n=N_TRAJ):
    """LHS ensemble -> list of (params, analyze-row)."""
    names = list(PARAMS)
    u = lhs(n, len(names), seed)
    rows = []
    for i in range(n):
        p = {name: PARAMS[name][0]
             + u[i, j]*(PARAMS[name][1]-PARAMS[name][0])
             for j, name in enumerate(names)}
        rows.append(analyze(p))
    return rows

def summarize(rows, seed):
    s = {}
    for k in KEY_METRICS:
        s[k] = boot([r[k] for r in rows], seed)
    for comp in ANOVA_COMPS:
        for tag, key in (("full", "L3_full_hist_energy"),
                         ("nonzero", "L3_nonzero_hist_energy")):
            vals = [r[key][comp] for r in rows
                    if r[key] is not None]
            s[f"L3_{tag}_{comp}"] = boot(vals, seed+7)
    s["n_with_L2_single"] = int(sum(
        r["L2_single_eye_rate"] > 0 for r in rows))
    s["n_with_L4_single"] = int(sum(
        r["L4_single_eye_rate"] > 0 for r in rows))
    return s

# ---------- PART 1: seed replication -------------------------
res["part1_seed_replication"] = {"seeds": SEEDS,
 "n_per_seed": N_TRAJ}
seed_summaries = {}
for i, sd in enumerate(SEEDS):
    print("seed", sd, flush=True)
    rows = ensemble(sd)
    seed_summaries[sd] = summarize(rows, sd)
    np.save(f"/tmp/q6_rows_{sd}.npy",
            np.array([json.dumps(r) for r in rows]))
res["part1_seed_replication"]["per_seed"] = seed_summaries

# cross-seed comparison: CI overlap on key metrics
cmp_tbl = {}
for k in KEY_METRICS + [f"L3_nonzero_{c}" for c in ANOVA_COMPS]:
    cis = [seed_summaries[sd][k]["bootstrap_mean_ci95"]
           for sd in SEEDS]
    means = [seed_summaries[sd][k]["mean"] for sd in SEEDS]
    lo = max(c[0] for c in cis); hi = min(c[1] for c in cis)
    cmp_tbl[k] = {
     "means": means,
     "ci95_per_seed": cis,
     "cis_overlap": bool(lo <= hi),
     "max_mean_spread": float(max(means)-min(means)),
    }
res["part1_seed_replication"]["cross_seed"] = cmp_tbl

# ---------- PART 2: targeted ablation ------------------------
ABLATE = {
 "vz0": np.linspace(5.0, 11.0, 7),
 "right_eye_dy": np.linspace(-0.010, 0.010, 5),
 "right_eye_dz": np.linspace(-0.030, 0.030, 5),
}
N_PER_LEVEL = 25
ABL_METRICS = ["L2_single_eye_rate", "L2_7L_rate",
               "L2_7R_rate", "L4_single_eye_rate",
               "L1_corr_dh_LR", "L1_corr_dv_LR"]

res["part2_ablation"] = {"n_per_level": N_PER_LEVEL,
 "design": "ablated param fixed per level; other 9 "
           "params LHS-sampled; trajectory-level "
           "bootstrap CI per level"}
names = list(PARAMS)
for pname, levels in ABLATE.items():
    j = names.index(pname)
    other_idx = [t for t in range(len(names)) if t != j]
    levels_out = []
    for li, val in enumerate(levels):
        u = lhs(N_PER_LEVEL, len(other_idx),
                777000 + li*97 + j)
        rows = []
        for i in range(N_PER_LEVEL):
            p = {}
            for t, name in enumerate(names):
                if name == pname:
                    p[name] = float(val)
                else:
                    jj = other_idx.index(t)
                    p[name] = PARAMS[name][0] + u[i, jj] * (
                        PARAMS[name][1]-PARAMS[name][0])
            rows.append(analyze(p))
        lvl = {"value": float(val)}
        for k in ABL_METRICS:
            lvl[k] = boot([r[k] for r in rows],
                          888000 + li*31 + j)
        for comp in ANOVA_COMPS:
            for tag, key in (("full", "L3_full_hist_energy"),
                             ("nonzero",
                              "L3_nonzero_hist_energy")):
                vals = [r[key][comp] for r in rows
                        if r[key] is not None]
                lvl[f"L3_{tag}_{comp}"] = boot(
                    vals, 999000 + li*13 + j)
        levels_out.append(lvl)
        print(pname, val, "L2",
              round(lvl["L2_single_eye_rate"]["mean"], 4),
              "L4", round(lvl["L4_single_eye_rate"]["mean"],4),
              flush=True)
    res["part2_ablation"][pname] = levels_out

# monotonicity check: correlation of level value vs
# per-level mean rate
res["part2_ablation"]["trend"] = {}
for pname in ABLATE:
    lv = res["part2_ablation"][pname]
    xs = np.array([l["value"] for l in lv])
    for k in ("L2_single_eye_rate", "L4_single_eye_rate"):
        ys = np.array([l[k]["mean"] for l in lv])
        res["part2_ablation"]["trend"][f"{pname}:{k}"] = {
         "pearson_level_vs_mean":
            float(np.corrcoef(xs, ys)[0,1])
            if np.std(xs) and np.std(ys) else None,
         "min_level_mean": float(ys.min()),
         "max_level_mean": float(ys.max()),
         "fold_change": float(ys.max()/ys.min())
            if ys.min() > 0 else None,
        }

res["metadata"] = {
 "extends": "#1401 (Q6_COUPLING_STABILITY.json)",
 "seeds": SEEDS, "n_lhs": N_TRAJ,
 "ablation": {k: {"levels": [float(x) for x in v],
                  "n_per_level": N_PER_LEVEL}
              for k, v in ABLATE.items()},
 "model": "identical to #1401: drag+Magnus point mass, "
          "pinhole observers, certified+refined edges",
 "uncertainty": "trajectory-level bootstrap; ablation "
                "CIs are per-level over 25 trajectories",
 "status": "NUMERIC synthetic ensemble; seed "
           "replication + dose-response, not "
           "physiological validation",
}
OUT.write_text(json.dumps(res, indent=2, default=str))
print("wrote", OUT)
