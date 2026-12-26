#!/usr/bin/env python3
"""
20-seed replication with Holm-Bonferroni multiple-testing correction,
keeping identical split (120/60/60) and identical protocol.
Does NOT modify prior JSON outputs. Writes audits/Q6_BBGN_SIGN_20SEED_HOLM.json.
"""
import json
import math
import sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from q6_bbgn_fano_sheaf_ablation_bench import (  # noqa: E402
    build_q6_geometry,
    compute_metrics,
    fit_ridge_and_temperature,
    generate_regime_a_data,
    generate_regime_b_data,
    propagate_features,
    softmax,
)
from q6_bbgn_sign_ablation_controlled import (  # noqa: E402
    build_parametric_bbgn_operator,
    optimize_learnable_params,
)

SEEDS_20 = [202601 + i for i in range(20)]
OUT_JSON = REPO / "audits" / "Q6_BBGN_SIGN_20SEED_HOLM.json"
T_CRIT_DF19 = 2.093024054408263  # two-sided 95% t-critical for df=19


def _betacf(a, b, x):
    """Continued fraction for incomplete beta function (Numerical Recipes)."""
    MAXIT = 200
    EPS = 3.0e-14
    FPMIN = 1.0e-300
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < FPMIN:
        d = FPMIN
    d = 1.0 / d
    h = d
    for m in range(1, MAXIT + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < FPMIN:
            d = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < FPMIN:
            d = FPMIN
        c = 1.0 + aa / c
        if abs(c) < FPMIN:
            c = FPMIN
        d = 1.0 / d
        del_h = d * c
        h *= del_h
        if abs(del_h - 1.0) < EPS:
            break
    return h


def betainc(a, b, x):
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(
        math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
        + a * math.log(x) + b * math.log(1.0 - x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def paired_t_pvalue_two_sided(diffs):
    arr = np.asarray(diffs, dtype=float)
    n = len(arr)
    sd = float(arr.std(ddof=1))
    if sd == 0.0:
        return 0.0 if arr.mean() != 0.0 else 1.0, float("inf") if arr.mean() != 0.0 else 0.0
    t_stat = float(arr.mean() / (sd / math.sqrt(n)))
    df = n - 1
    x = df / (df + t_stat * t_stat)
    p_val = betainc(df / 2.0, 0.5, x)
    return float(min(1.0, max(0.0, p_val))), t_stat


def holm_bonferroni(p_values):
    """Return Holm-Bonferroni adjusted p-values preserving original order."""
    m = len(p_values)
    order = sorted(range(m), key=lambda i: p_values[i])
    adj = [0.0] * m
    prev = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * p_values[idx])
        val = max(prev, val)
        adj[idx] = val
        prev = val
    return adj


def eval_condition(geom, gen_fn, depth):
    per_seed = {"Fixed_Sign_BBGN": [], "Val_Selected_Sign_BBGN": [], "Learnable_Sign_BBGN": []}
    for seed in SEEDS_20:
        rng = np.random.default_rng(seed)
        X, y = gen_fn(geom, n_samples=240, noise_std=0.90, seed=seed)
        X_tr, y_tr = X[:120], y[:120]
        X_va, y_va = X[120:180], y[120:180]
        X_te, y_te = X[180:], y[180:]

        th_L, th_R = rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5)
        P_fix, _ = build_parametric_bbgn_operator(geom, th_L, th_R, 1.0, -1.0, d=4)
        F_tr = propagate_features(X_tr, P_fix, depth=depth, d=4).reshape(120, -1)
        F_va = propagate_features(X_va, P_fix, depth=depth, d=4).reshape(60, -1)
        F_te = propagate_features(X_te, P_fix, depth=depth, d=4).reshape(60, -1)
        m_fix = compute_metrics(y_te, fit_ridge_and_temperature(F_tr, y_tr, F_va, y_va, F_te, 2, 1e-1))
        per_seed["Fixed_Sign_BBGN"].append({"seed": seed, "acc": m_fix["accuracy"], "nll": m_fix["nll"]})

        best_val_nll, best_probs = 1e9, None
        for s_R in [1.0, -1.0]:
            P_c, _ = build_parametric_bbgn_operator(geom, th_L, th_R, 1.0, s_R, d=4)
            Fc_tr = propagate_features(X_tr, P_c, depth=depth, d=4).reshape(120, -1)
            Fc_va = propagate_features(X_va, P_c, depth=depth, d=4).reshape(60, -1)
            Fc_te = propagate_features(X_te, P_c, depth=depth, d=4).reshape(60, -1)
            Y_tr = np.eye(2)[y_tr] * 2.0 - 1.0
            W = np.linalg.solve(Fc_tr.T @ Fc_tr + 1e-1 * np.eye(Fc_tr.shape[1]), Fc_tr.T @ Y_tr)
            p_va = softmax(Fc_va @ W)
            vn = float(-np.mean(np.log(np.clip(p_va[np.arange(60), y_va], 1e-12, 1.0))))
            if vn < best_val_nll:
                best_val_nll = vn
                best_probs = fit_ridge_and_temperature(Fc_tr, y_tr, Fc_va, y_va, Fc_te, 2, 1e-1)
        m_val = compute_metrics(y_te, best_probs)
        per_seed["Val_Selected_Sign_BBGN"].append({"seed": seed, "acc": m_val["accuracy"], "nll": m_val["nll"]})

        opt_p = optimize_learnable_params(geom, X_tr, y_tr, depth=depth, steps=15, lr=0.35)
        P_lrn, _ = build_parametric_bbgn_operator(geom, *opt_p, d=4)
        Fl_tr = propagate_features(X_tr, P_lrn, depth=depth, d=4).reshape(120, -1)
        Fl_va = propagate_features(X_va, P_lrn, depth=depth, d=4).reshape(60, -1)
        Fl_te = propagate_features(X_te, P_lrn, depth=depth, d=4).reshape(60, -1)
        m_lrn = compute_metrics(y_te, fit_ridge_and_temperature(Fl_tr, y_tr, Fl_va, y_va, Fl_te, 2, 1e-1))
        per_seed["Learnable_Sign_BBGN"].append({"seed": seed, "acc": m_lrn["accuracy"], "nll": m_lrn["nll"]})

    means = {}
    for v, rows in per_seed.items():
        accs = np.array([r["acc"] for r in rows])
        nlls = np.array([r["nll"] for r in rows])
        means[v] = {
            "acc_mean": float(accs.mean()),
            "acc_ci95": float(T_CRIT_DF19 * accs.std(ddof=1) / math.sqrt(20)),
            "nll_mean": float(nlls.mean()),
            "nll_ci95": float(T_CRIT_DF19 * nlls.std(ddof=1) / math.sqrt(20)),
        }

    pairs = [
        ("Learnable_minus_Fixed", "Learnable_Sign_BBGN", "Fixed_Sign_BBGN"),
        ("ValSelected_minus_Fixed", "Val_Selected_Sign_BBGN", "Fixed_Sign_BBGN"),
        ("Learnable_minus_ValSelected", "Learnable_Sign_BBGN", "Val_Selected_Sign_BBGN"),
    ]
    comps = {}
    for label, a, b in pairs:
        da = np.array([ra["acc"] - rb["acc"] for ra, rb in zip(per_seed[a], per_seed[b])])
        dn = np.array([ra["nll"] - rb["nll"] for ra, rb in zip(per_seed[a], per_seed[b])])
        pa, ta = paired_t_pvalue_two_sided(da)
        pn, tn = paired_t_pvalue_two_sided(dn)
        comps[label] = {
            "delta_acc_mean": float(da.mean()),
            "delta_acc_ci95": float(T_CRIT_DF19 * da.std(ddof=1) / math.sqrt(20)),
            "wins_acc": int(np.sum(da > 0)),
            "ties_acc": int(np.sum(da == 0)),
            "t_stat_acc": ta,
            "p_raw_acc": pa,
            "delta_nll_mean": float(dn.mean()),
            "delta_nll_ci95": float(T_CRIT_DF19 * dn.std(ddof=1) / math.sqrt(20)),
            "wins_nll_lower": int(np.sum(dn < 0)),
            "t_stat_nll": tn,
            "p_raw_nll": pn,
        }
    return {"means": means, "paired_comparisons": comps}


def main():
    geom = build_q6_geometry()
    conds = {
        "depth_4_regime_A": eval_condition(geom, generate_regime_a_data, 4),
        "depth_4_regime_B": eval_condition(geom, generate_regime_b_data, 4),
        "depth_16_regime_A": eval_condition(geom, generate_regime_a_data, 16),
        "depth_16_regime_B": eval_condition(geom, generate_regime_b_data, 16),
    }

    # Global Holm-Bonferroni correction across all 12 paired tests (4 conditions x 3 pairs)
    flat_keys = []
    raw_p_acc = []
    raw_p_nll = []
    for ck, cval in conds.items():
        for pk, pval in cval["paired_comparisons"].items():
            flat_keys.append((ck, pk))
            raw_p_acc.append(pval["p_raw_acc"])
            raw_p_nll.append(pval["p_raw_nll"])

    holm_acc = holm_bonferroni(raw_p_acc)
    holm_nll = holm_bonferroni(raw_p_nll)
    for idx, (ck, pk) in enumerate(flat_keys):
        conds[ck]["paired_comparisons"][pk]["p_holm_global_acc"] = holm_acc[idx]
        conds[ck]["paired_comparisons"][pk]["p_holm_global_nll"] = holm_nll[idx]

    payload = {
        "audit": "Q6_BBGN_SIGN_20SEED_HOLM",
        "status": "NUMERIC 20-seed replication with global Holm-Bonferroni correction (12 tests)",
        "seeds": SEEDS_20,
        "df": 19,
        "t_crit_95": T_CRIT_DF19,
        "conditions": conds,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    for ck, cval in conds.items():
        print(f"\n=== {ck} ===")
        for pk, pval in cval["paired_comparisons"].items():
            print(f"  {pk:28s} | dAcc={pval['delta_acc_mean']:+.3f}±{pval['delta_acc_ci95']:.3f} "
                  f"(wins={pval['wins_acc']}/20, p_raw={pval['p_raw_acc']:.4g}, p_holm={pval['p_holm_global_acc']:.4g}) "
                  f"| dNLL={pval['delta_nll_mean']:+.3f} (p_holm_nll={pval['p_holm_global_nll']:.4g})")


if __name__ == "__main__":
    main()
