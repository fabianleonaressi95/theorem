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
from src.q6_dynamic_sheaf import (  # noqa: E402
    Q6DynamicSheaf, one_hot, sheaf_energy, softmax_ce_fit,
    softmax_ce_probs, temperature_scale,
)

OUT_DEFAULT = REPO / "audits" / "Q6_SHEAF_GAZEBASEVR.json"


def pack_sheaf_features(pack):
    """Extract sheaf-model arrays from a transition pack.

    Returns continuous per-eye features, previous-sample features,
    joint Q6 indices, change flags, and CATEGORICAL zone labels
    (current + previous, derived from feat_prev through the certified
    zone map) for the state-only ablation."""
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
    # categorical zones: current from pack, previous via certified map
    zl = pack["zL"][idx]
    zr = pack["zR"][idx]
    zl_prev = gb.zone_index(fp[idx, 0], fp[idx, 1])
    zr_prev = gb.zone_index(fp[idx, 2], fp[idx, 3])
    return (xL, xR, xLp, xRp, q, qn, ch, idx,
            zl, zr, zl_prev, zr_prev)


def state_only_inputs(zl, zr, zl_prev, zr_prev):
    """One-hot categorical features for the M4 state-only ablation:
    x_left = onehot(zL), x_right = onehot(zR), prev likewise."""
    return (one_hot(zl, 8), one_hot(zr, 8),
            one_hot(zl_prev, 8), one_hot(zr_prev, 8))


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

    # ---- M4 dynamic sheaf (continuous features) ----------------------
    (xL, xR, xLp, xRp, q, qn, ch, _, zl, zr, zlp, zrp) = \
        pack_sheaf_features(train_pack)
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

    # ---- M4s state-only ablation (control 1) --------------------------
    # Same architecture and split; per-eye inputs are one-hot zone
    # labels instead of continuous (h,v) deviations.
    sL, sR, sLp, sRp = state_only_inputs(zl, zr, zlp, zrp)
    model_so = Q6DynamicSheaf.fit(
        sL[fit_idx], sR[fit_idx], q[fit_idx], qn[fit_idx],
        ch[fit_idx], sLp[fit_idx], sRp[fit_idx],
        alpha_state=10.0, alpha_gate=10.0, alpha_trans=10.0)

    # ---- calibrated variants (control 3) ------------------------------
    ch_idx = np.nonzero(ch)[0]
    if len(ch_idx) > 60000:
        ch_idx = rng.choice(ch_idx, 60000, replace=False)
    Ftr = Q6DynamicSheaf._trans_features_static(
        xL[ch_idx], xR[ch_idx], q[ch_idx])
    Wce = softmax_ce_fit(Ftr, qn[ch_idx], l2=1e-4, epochs=40,
                         lr=0.05, batch=8192, seed=seed)
    logits_tr = model.next_logits(xL[ch_idx], xR[ch_idx], q[ch_idx])
    T_cal, _ = temperature_scale(logits_tr, qn[ch_idx])

    def sector_of(states):
        a, b = states // 8, states % 8
        return np.where((a == 0) & (b == 0), "1",
               np.where(b == 0, "7_L",
               np.where(a == 0, "7_R", "49")))

    m4 = {"accuracy": [], "log_loss": [], "coherence_js": [],
          "gate_bce": []}
    m4s = {"accuracy": [], "log_loss": []}
    m4ce = {"accuracy": [], "log_loss": []}
    m4t = {"accuracy": [], "log_loss": []}
    sector_stats = {}   # sector -> {"M3": [correct,total], "M4": [...]}
    all_test_states = []
    for k in test_keys:
        pk = test_packs[k]
        (aL, aR, aLp, aRp, qq, qn_, cc, idx,
         azl, azr, azlp, azrp) = pack_sheaf_features(pk)
        m = cc == 1
        if not m.any():
            continue
        yt = qn_[m]
        xt_state = qq[m]
        # M4 continuous (ridge)
        Pnext = model.next_posterior(aL[m], aR[m], qq[m])
        acc, ll = acc_ll_rows(Pnext, yt)
        m4["accuracy"].append(acc)
        m4["log_loss"].append(ll)
        # M4s state-only
        sLi, sRi, _, _ = state_only_inputs(azl, azr, azlp, azrp)
        Pso = model_so.next_posterior(sLi[m], sRi[m], qq[m])
        acc_so, ll_so = acc_ll_rows(Pso, yt)
        m4s["accuracy"].append(acc_so)
        m4s["log_loss"].append(ll_so)
        # M4-CE calibrated transition head (same continuous features)
        Fte = Q6DynamicSheaf._trans_features_static(
            aL[m], aR[m], qq[m])
        Pce = softmax_ce_probs(Fte, Wce)
        acc_ce, ll_ce = acc_ll_rows(Pce, yt)
        m4ce["accuracy"].append(acc_ce)
        m4ce["log_loss"].append(ll_ce)
        # M4-T temperature-calibrated ridge head
        Zt = model.next_logits(aL[m], aR[m], qq[m]) / T_cal
        Zt -= Zt.max(1, keepdims=True)
        Et = np.exp(Zt)
        Pt = Et / Et.sum(1, keepdims=True)
        acc_t, ll_t = acc_ll_rows(Pt, yt)
        m4t["accuracy"].append(acc_t)
        m4t["log_loss"].append(ll_t)
        # per-sector breakdown (control 2): pooled correct/total
        sec = sector_of(xt_state)
        # M3 gated markov on same rows
        Pm3 = jm_gated[xt_state]
        pred3 = Pm3.argmax(1)
        pred4 = Pnext.argmax(1)
        for sname in np.unique(sec):
            sm = sec == sname
            d = sector_stats.setdefault(
                sname, {"M3": [0, 0], "M4": [0, 0], "M4s": [0, 0]})
            d["M3"][0] += int((pred3[sm] == yt[sm]).sum())
            d["M3"][1] += int(sm.sum())
            d["M4"][0] += int((pred4[sm] == yt[sm]).sum())
            d["M4"][1] += int(sm.sum())
            d["M4s"][0] += int((Pso.argmax(1)[sm] == yt[sm]).sum())
            d["M4s"][1] += int(sm.sum())
        coh = model.coherence(aL[m][:2000], aR[m][:2000])
        m4["coherence_js"].append(float(np.mean(coh)))
        gp = model.gate_prob(aL, aR, aLp, aRp)
        m4["gate_bce"].append(float(np.mean((gp - cc) ** 2)))
        all_test_states.append(yt)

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
                "M4_state_only_ablation": {
                    "accuracy": gb.bootstrap_ci(m4s["accuracy"]),
                    "log_loss": gb.bootstrap_ci(m4s["log_loss"]),
                    "note": "same architecture/split; per-eye inputs "
                            "are one-hot zone labels, no continuous "
                            "(h,v) features -- isolates architecture "
                            "from feature richness",
                },
                "M4_softmax_ce": {
                    "accuracy": gb.bootstrap_ci(m4ce["accuracy"]),
                    "log_loss": gb.bootstrap_ci(m4ce["log_loss"]),
                    "note": "calibrated multinomial-CE transition "
                            "head on the same continuous features",
                },
                "M4_temperature_calibrated": {
                    "accuracy": gb.bootstrap_ci(m4t["accuracy"]),
                    "log_loss": gb.bootstrap_ci(m4t["log_loss"]),
                    "temperature": T_cal,
                },
            },
            "sector_breakdown_change_only": {
                s: {m: (v[0] / v[1] if v[1] else None)
                    for m, v in d.items()}
                | {f"{m}_n": v[1] for m, v in d.items()}
                for s, d in sorted(sector_stats.items())},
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
        "confound": "RESOLVED for feature richness by the "
                    "M4_state_only_ablation row (one-hot zone inputs, "
                    "same architecture/split). Remaining caveat: this "
                    "model is a product-of-experts ridge network with "
                    "JS-divergence coherence -- it is NOT yet a sheaf "
                    "Laplacian L_F = delta*_F delta_F (reviewer comment "
                    "on PR #1436); true sheaf transports are future "
                    "work (issue #1434 control 4)",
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
