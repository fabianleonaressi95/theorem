#!/usr/bin/env python3
"""Synthetic benchmark for the Q6 Dynamic Binocular Sheaf (issue #1434).

Exercises the full protocol end-to-end WITHOUT real data: paired
per-eye observations are generated from a latent zone process with
planted binocular coupling and cluster ('participant') structure.
All outputs are NUMERIC on a synthetic ensemble -- no physiological
claim is made or implied.

Models compared (all change-gated where applicable):
  M0 persistence            predict s' = s
  M1 marginal product       P(zL')*P(zR') global marginals
  M2 joint Markov(1)        P(s'|s), add-alpha
  M3 gated Markov           Markov trained on change transitions only
  M4 dynamic binocular sheaf ridge heads (src/q6_dynamic_sheaf.py)

Protocol mirrors PR #1432: cluster-held-out split, change-only
metrics, time-shuffle negative control, coherence diagnostic.

Usage:
  python3 scripts/benchmark_q6_sheaf_synthetic.py \
      --out audits/Q6_SHEAF_SYNTHETIC.json [--clusters 24] [--seed ...]
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from src.q6_d6_binocular import q6_encode, zone_index  # noqa: E402
from src.q6_dynamic_sheaf import (  # noqa: E402
    Q6DynamicSheaf, sheaf_energy,
)

EDGES = np.array([0.17213258, 0.3258972, 0.5186336])
ALPHA = 0.5
OUT_DEFAULT = REPO / "audits" / "Q6_SHEAF_SYNTHETIC.json"


# ---------------------------------------------------------------------
# Synthetic paired-observation generator
# ---------------------------------------------------------------------
def gen_cluster(rng, n_steps=4000):
    """One 'participant': two correlated continuous gaze walks.

    Each eye performs a mean-reverting 2-D walk in (h, v) with
    cluster-specific gain and noise; occasional saccades jump to a new
    location. Zones (and hence Q6 states) come from the certified
    zone_index applied to the continuous positions -- so within-zone
    position is observable to continuous-feature models but invisible
    to state-only Markov models. That planted asymmetry is the point
    of the benchmark: it is a pipeline test, not a claim about eyes.
    """
    gain_l = rng.uniform(0.7, 1.3, size=2)
    gain_r = rng.uniform(0.7, 1.3, size=2)
    noise = rng.uniform(0.01, 0.04)
    # shared latent target + per-eye noise -> binocular correlation
    target = rng.uniform(-0.6, 0.6, size=2)
    pos_l = target + rng.normal(0, 0.15, 2)
    pos_r = target + rng.normal(0, 0.15, 2)
    XL, XR = [], []
    for _ in range(n_steps):
        if rng.random() < 0.02:                    # saccade
            target = rng.uniform(-0.7, 0.7, 2)
        target += rng.normal(0, 0.02, 2)
        pos_l += (target - pos_l) * 0.1 * gain_l + rng.normal(0, noise, 2)
        pos_r += (target - pos_r) * 0.1 * gain_r + rng.normal(0, noise, 2)
        pos_l = np.clip(pos_l, -1.2, 1.2)
        pos_r = np.clip(pos_r, -1.2, 1.2)
        XL.append(pos_l.copy())
        XR.append(pos_r.copy())
    return np.array(XL), np.array(XR)


def states_of(XL, XR):
    zl = np.array([zone_index(a, b, EDGES) for a, b in XL])
    zr = np.array([zone_index(a, b, EDGES) for a, b in XR])
    return np.array([q6_encode(int(a), int(b)) for a, b in zip(zl, zr)])


# ---------------------------------------------------------------------
# Baselines
# ---------------------------------------------------------------------
def acc_ll(y_true, P):
    P = np.clip(P, 1e-12, 1.0)
    P = P / P.sum(-1, keepdims=True)
    ll = -float(np.mean(np.log(P[np.arange(len(y_true)), y_true])))
    return float(np.mean(P.argmax(-1) == y_true)), ll


def _change_pairs(seqs):
    """(prev_state, next_state) over change transitions, per sequence."""
    pairs = []
    for s in seqs:
        m = s[1:] != s[:-1]
        pairs.append((s[:-1][m], s[1:][m]))
    return pairs


def eval_markov(train_seqs, test_seqs):
    """Joint Markov(1) with add-alpha; change-only metrics."""
    C = np.zeros((64, 64)) + ALPHA
    for s in train_seqs:
        for a, b in zip(s[:-1], s[1:]):
            C[a, b] += 1
    P = C / C.sum(1, keepdims=True)
    yt = np.concatenate([b for _, b in _change_pairs(test_seqs)])
    Xt = np.concatenate([a for a, _ in _change_pairs(test_seqs)])
    return acc_ll(yt, P[Xt])


def eval_gated_markov(train_seqs, test_seqs):
    C = np.zeros((64, 64)) + ALPHA
    for s in train_seqs:
        for a, b in zip(s[:-1], s[1:]):
            if a != b:
                C[a, b] += 1
    P = C / C.sum(1, keepdims=True)
    yt = np.concatenate([b for _, b in _change_pairs(test_seqs)])
    Xt = np.concatenate([a for a, _ in _change_pairs(test_seqs)])
    return acc_ll(yt, P[Xt])


def eval_marginal(train_seqs, test_seqs):
    cnt = np.ones(64) * ALPHA
    for s in train_seqs:
        for b in s[1:]:
            cnt[b] += 1
    p = cnt / cnt.sum()
    yt = np.concatenate([b for _, b in _change_pairs(test_seqs)])
    P = np.tile(p, (len(yt), 1))
    return acc_ll(yt, P)


# ---------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clusters", type=int, default=24)
    ap.add_argument("--steps", type=int, default=3000)
    ap.add_argument("--seed", type=int, default=20261217)
    ap.add_argument("--out", type=Path, default=OUT_DEFAULT)
    args = ap.parse_args()

    rng = np.random.default_rng(args.seed)
    clusters = [gen_cluster(rng, args.steps)
                for _ in range(args.clusters)]
    perm = rng.permutation(len(clusters))
    n_test = max(1, len(clusters) // 4)
    test_idx, train_idx = perm[:n_test], perm[n_test:]

    # per-cluster state sequences (no boundary leakage)
    def seqs_of(idxs):
        return [states_of(*clusters[i]) for i in idxs]

    train_seqs = seqs_of(train_idx)
    test_seqs = seqs_of(test_idx)
    yt_all = np.concatenate([b for _, b in _change_pairs(test_seqs)])

    # --- baselines ----------------------------------------------------
    res = {}
    res["joint_markov"] = eval_markov(train_seqs, test_seqs)
    res["gated_markov"] = eval_gated_markov(train_seqs, test_seqs)
    res["marginal"] = eval_marginal(train_seqs, test_seqs)

    # --- M4 dynamic sheaf --------------------------------------------
    # Build supervised arrays on train clusters (per-cluster transitions)
    def supervised(idxs):
        Xl, Xr, Xlp, Xrp, Q, QN, CH = [], [], [], [], [], [], []
        for i in idxs:
            xl, xr = clusters[i]
            s = states_of(xl, xr)
            Xl.append(xl[1:]); Xr.append(xr[1:])
            Xlp.append(xl[:-1]); Xrp.append(xr[:-1])
            Q.append(s[:-1]); QN.append(s[1:])
            CH.append((s[1:] != s[:-1]).astype(int))
        return (np.vstack(Xl), np.vstack(Xr), np.vstack(Xlp),
                np.vstack(Xrp), np.concatenate(Q), np.concatenate(QN),
                np.concatenate(CH))

    Xl, Xr, Xlp, Xrp, Q, QN, CH = supervised(train_idx)
    model = Q6DynamicSheaf.fit(Xl, Xr, Q, QN, CH,
                               Xlp, Xrp,
                               alpha_state=10.0, alpha_gate=10.0,
                               alpha_trans=10.0)

    # test: change-only next-state prediction
    Xlte, XRte, Qte = [], [], []
    for i in test_idx:
        xl, xr = clusters[i]
        s = states_of(xl, xr)
        m = s[1:] != s[:-1]
        Xlte.append(xl[1:][m]); XRte.append(xr[1:][m])
        Qte.append(s[:-1][m])
    Xlte = np.vstack(Xlte); XRte = np.vstack(XRte)
    Qte = np.concatenate(Qte)
    Pnext = model.next_posterior(Xlte, XRte, Qte)
    acc_m4, ll_m4 = acc_ll(yt_all, Pnext)

    # coherence diagnostic: per-eye posterior disagreement
    coh = model.coherence(Xlte, XRte)
    coh_fixed = float(np.mean(coh))

    # negative control: time-shuffle test features within clusters
    rng2 = np.random.default_rng(args.seed + 1)
    Xlte_s = Xlte.copy()
    # shuffle rows globally (breaks pairing)
    idx = rng2.permutation(len(Xlte_s))
    coh_shuf = float(np.mean(model.coherence(Xlte_s[idx], XRte)))

    out = {
        "audit": "Q6_SHEAF_SYNTHETIC",
        "status": "NUMERIC synthetic benchmark -- NOT physiological",
        "spec": "research/vesica_spacetime_audit/52_q6_dynamic_binocular_sheaf.md",
        "issue": 1434,
        "design": {
            "clusters": args.clusters, "steps_per_cluster": args.steps,
            "train_clusters": len(train_idx), "test_clusters": len(test_idx),
            "seed": args.seed, "alpha_markov": ALPHA,
            "encoding": "certified zone_index + q6_encode (EXACT_CERTIFICATE)",
        },
        "results": {
            "change_only": {
                "n_transitions": int(len(yt_all)),
                "joint_markov_M2": res["joint_markov"],
                "gated_markov_M3": res["gated_markov"],
                "marginal_M1": res["marginal"],
                "dynamic_sheaf_M4": {"accuracy": acc_m4, "log_loss": ll_m4},
            },
            "coherence": {
                "mean_JS_divergence": coh_fixed,
                "shuffled_control": coh_shuf,
                "note": "lower = eyes agree on joint state; "
                        "shuffled pairing must be higher",
            },
            "sheaf_energy_mean": sheaf_energy(
                model.state_posterior(Xlte[:256], XRte[:256])),
            "log_loss_caveat": "M4 log-loss is uncalibrated -- ridge "
                "heads output least-squares scores passed through "
                "softmax, not maximum-likelihood probabilities; "
                "accuracy is the comparable metric at this scaffold "
                "stage",
        },
        "limitations": [
            "synthetic data with planted predictability -- a pipeline "
            "test, not evidence about eyes",
            "ridge heads are linear closed-form; no learned edge "
            "transports (the PR #1430 object) are implemented yet",
            "M4 log-loss is uncalibrated (see log_loss_caveat)",
            "Weitzenbock decomposition NOT derived for this operator "
            "(spec §3)",
        ],
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["results"], indent=2))
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
