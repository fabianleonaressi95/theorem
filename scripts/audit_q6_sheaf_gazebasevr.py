#!/usr/bin/env python3
"""GazeBaseVR x Q6 Dynamic Binocular Sheaf -- real-data benchmark
(issue #1434, follows PR #1432).

Reuses the #1432 preprocessing UNCHANGED (same zip, same seeded
24-subject ensemble, same 17/7 participant-held-out split, same
certified zone->T->Q6 encoding, same MAX_DT_MS validity rules).
Only the model under test is new: the ridge-head dynamic sheaf of
``src/q6_dynamic_sheaf.py`` (learned per-eye restriction maps,
product-of-experts joint posterior, temporal gate, transition head).

Baselines M1-M3 are recomputed here on the same split for a like-for-
like comparison (M0 persistence is identically 0 on change-only).

HONESTY: all outputs NUMERIC on a seeded 24-subject ensemble. This is
NOT physiological validation of Q6 or of the sheaf architecture.
The PR #1430 negative result stands: if M4 does not beat M3, that is
the result to report.

Usage:
  python3 scripts/audit_q6_sheaf_gazebasevr.py --zip PATH \
      --out audits/Q6_SHEAF_GAZEBASEVR.json [--subjects 24]
"""
import argparse
import json
import sys
import zipfile
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import audit_gazebasevr_q6 as gb  # noqa: E402
from src.q6_dynamic_sheaf import Q6DynamicSheaf, sheaf_energy  # noqa: E402

OUT_DEFAULT = REPO / "audits" / "Q6_SHEAF_GAZEBASEVR.json"


def pack_sheaf_features(pack):
    """Extract (xL, xR, xL_prev, xR_prev, q, q_next, change) from a
    transition pack produced by gb.pack_transitions/merge_packs."""
    s = pack["state"]
    sp = pack["state_sp"]
    fc = pack["feat_cur"]          # (N,4): hL,vL,hR,vR radians
    fp = pack["feat_prev"]         # (N,4) or NaN rows
    ok = ~np.isnan(fp).any(axis=1)
    idx = np.nonzero(ok)[0]
    xL = fc[idx, 0:2]
    xR = fc[idx, 2:4]
    xLp = fp[idx, 0:2]
    xRp = fp[idx, 2:4]
    q = s[idx]
    qn = sp[idx]
    ch = (q != qn).astype(int)
    return xL, xR, xLp, xRp, q, qn, ch, idx


def acc_ll_rows(P, y):
    P = np.clip(P, 1e-12, 1.0)
    P = P / P.sum(-1, keepdims=True)
    ll = -float(np.mean(np.log(P[np.arange(len(y)), y])))
    acc = float(np.mean(P.argmax(-1) == y))
    return acc, ll


def run(zip_path, n_subjects, seed, out_path):
    zf = zipfile.ZipFile(zip_path)
    members = gb.list_members(zf)
    chosen = gb.select_subjects(members, n_subjects, seed)
    chosen_set = set(chosen)
    sel = [(n, p) for n, p in members
           if gb.subject_key(p) in chosen_set]

    recs = {}
    for name, p in sel:
        key = gb.subject_key(p)
        try:
            d = gb.load_recording(zf, name)
        except Exception:
            continue
        if d.ndim != 2 or d.shape[1] < 16 or d.shape[0] < 100:
            continue
        rec = gb.recording_states(d)
        rec["task"] = p["task"]
        recs.setdefault(key, []).append(rec)

    subj_trans = {}
    for key, rl in recs.items():
        parts = [gb.pack_transitions_single(r) for r in rl]
        subj_trans[key] = gb.merge_packs(parts)

    train_keys, test_keys = gb.subject_split(
        list(subj_trans.keys()), seed=seed)

    def pool(keys):
        return gb.merge_packs([subj_trans[k] for k in keys])

    train_pack = pool(train_keys)
    test_packs = {k: subj_trans[k] for k in test_keys}

    # ---- baselines M1-M3 on the same split (change-only) ------------
    tr_s, tr_sp = train_pack["state"], train_pack["state_sp"]
    pm = gb.fit_marginal_product(tr_sp)
    tr_chg = tr_s != tr_sp
    jm_gated = gb.fit_joint_markov(tr_s[tr_chg], tr_sp[tr_chg])

    base = {"marginal": [], "gated_markov": []}
    for k in test_keys:
        pk = test_packs[k]
        m = pk["state_sp"] != pk["state"]
        if not m.any():
            continue
        yt = pk["state_sp"][m]
        xt = pk["state"][m]
        base["marginal"].append(gb.score_rows(
            np.tile(pm, (len(yt), 1)), yt))
        base["gated_markov"].append(gb.score_rows(
            jm_gated[xt], yt))

    # ---- M4 dynamic sheaf -------------------------------------------
    xL, xR, xLp, xRp, q, qn, ch, _ = pack_sheaf_features(train_pack)
    # subsample training transitions for ridge tractability while
    # keeping ALL change transitions
    rng = np.random.default_rng(seed)
    keep = np.nonzero(ch)[0]
    rest = np.nonzero(~ch.astype(bool))[0]
    n_rest = min(len(rest), 4 * len(keep))
    rest_sub = rng.choice(rest, size=n_rest, replace=False)
    fit_idx = np.sort(np.concatenate([keep, rest_sub]))
    model = Q6DynamicSheaf.fit(
        xL[fit_idx], xR[fit_idx], q[fit_idx], qn[fit_idx],
        ch[fit_idx], xLp[fit_idx], xRp[fit_idx],
        alpha_state=10.0, alpha_gate=10.0, alpha_trans=10.0)

    m4 = {"accuracy": [], "log_loss": [], "coherence_js": [],
          "gate_bce": []}
    all_test_states = []
    for k in test_keys:
        pk = test_packs[k]
        aL, aR, aLp, aRp, qq, qn_, cc, idx = pack_sheaf_features(pk)
        m = cc == 1
        if not m.any():
            continue
        Pnext = model.next_posterior(aL[m], aR[m], qq[m])
        acc, ll = acc_ll_rows(Pnext, qn_[m])
        m4["accuracy"].append(acc)
        m4["log_loss"].append(ll)
        coh = model.coherence(aL[m][:2000], aR[m][:2000])
        m4["coherence_js"].append(float(np.mean(coh)))
        # gate quality: does gate_prob rank changes above persistence?
        gp = model.gate_prob(aL, aR, aLp, aRp)
        yt = cc
        # Brier-ish: mean |g - y|
        m4["gate_bce"].append(float(np.mean((gp - yt) ** 2)))
        all_test_states.append(qn_[m])

    # negative control: shuffled eye pairing destroys coherence
    rng2 = np.random.default_rng(seed + 3)
    coh_shuf = []
    for k in test_keys[:3]:
        pk = test_packs[k]
        aL, aR, *_ = pack_sheaf_features(pk)
        if len(aL) < 100:
            continue
        perm = rng2.permutation(len(aL))
        coh_shuf.append(float(np.mean(
            model.coherence(aL[perm][:2000], aR[:2000]))))

    out = {
        "audit": "Q6_SHEAF_GAZEBASEVR",
        "status": "NUMERIC on 24-subject seeded ensemble -- NOT "
                  "physiological validation of Q6 or of sheaves",
        "spec": "research/vesica_spacetime_audit/52_q6_dynamic_binocular_sheaf.md",
        "issue": 1434,
        "preprocessing": "IDENTICAL to PR #1432 (audit_gazebasevr_q6): "
                         "same zip, seeded 24 subjects, 17/7 split, "
                         "certified zone->T->Q6 on paired samples",
        "design": {
            "n_subjects": n_subjects, "seed": seed,
            "train_subjects": len(train_keys),
            "test_subjects": len(test_keys),
            "train_transitions_used": int(len(fit_idx)),
            "features": "per-eye (h,v) deviations in radians; "
                        "gate adds prev+delta; transition head adds "
                        "current-state one-hot",
        },
        "results": {
            "change_only": {
                "marginal_M1": gb.summarize_metric(
                    {"m": base["marginal"]})["m"],
                "gated_markov_M3": gb.summarize_metric(
                    {"m": base["gated_markov"]})["m"],
                "dynamic_sheaf_M4": {
                    "accuracy": gb.bootstrap_ci(m4["accuracy"]),
                    "log_loss": gb.bootstrap_ci(m4["log_loss"]),
                },
            },
            "coherence": {
                "mean_JS_paired": float(np.mean(m4["coherence_js"])),
                "mean_JS_shuffled": float(np.mean(coh_shuf))
                if coh_shuf else None,
            },
            "gate": {
                "mean_squared_error_vs_change":
                    gb.bootstrap_ci(m4["gate_bce"]),
            },
            "sheaf_energy": sheaf_energy(
                model.state_posterior(
                    xL[fit_idx[:512]], xR[fit_idx[:512]])),
        },
        "confound": "M4 sees continuous (h,v) features + previous "
                    "features + state one-hot; M3 sees states only. "
                    "The accuracy gap conflates feature richness "
                    "with architecture -- a state-only M4 ablation "
                    "is required before attributing gain to the "
                    "sheaf structure itself",
        "limitations": [
            "ridge heads are least-squares approximations; M4 "
            "log-loss is uncalibrated (same caveat as synthetic run)",
            "no learned edge transports (the PR #1430 object) yet",
            "Weitzenbock decomposition NOT derived for this operator",
            "24-subject seeded ensemble; generalization to all 407 "
            "participants and other tasks remains OPEN",
        ],
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["results"], indent=2))
    print(f"wrote {out_path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", type=Path, required=True)
    ap.add_argument("--subjects", type=int, default=24)
    ap.add_argument("--seed", type=int, default=gb.RNG_SEED)
    ap.add_argument("--out", type=Path, default=OUT_DEFAULT)
    args = ap.parse_args()
    run(args.zip, args.subjects, args.seed, args.out)


if __name__ == "__main__":
    main()
