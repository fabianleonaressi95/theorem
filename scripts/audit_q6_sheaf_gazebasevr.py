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
import dataclasses
import json
import sys
import zipfile
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import audit_gazebasevr_q6 as gb  # noqa: E402
import audit_q6_d6_sheaf_benchmark as d6base  # noqa: E402
from src.q6_d6_binocular import (  # noqa: E402
    build_spherical_q6_sheaf, tangent_transport,
)
from src.q6_dynamic_sheaf import (  # noqa: E402
    Q6DynamicSheaf, one_hot, sheaf_energy, softmax_ce_fit,
    softmax_ce_probs, temperature_scale,
)
from src.q6_learned_binocular_sheaf import (  # noqa: E402
    fit_direction_shared_restrictions, fit_edge_restrictions,
    learned_sheaf_laplacian,
)
from src.q6_sheaf_vision import Q6BinocularSheaf  # noqa: E402
from src.q6_sheaf_weitzenbock import (  # noqa: E402
    bochner_forman_split, curvature_report,
)
from src.q6_weitzenbock import block_bochner_weitzenboeck  # noqa: E402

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


# ---------------------------------------------------------------------
# M5 -- authentic sheaf (control 4): stalks, restriction maps,
# coboundary delta_F, L_F = delta_F^T delta_F on the Q6 complex.
# ---------------------------------------------------------------------
def state_frames(fc, q):
    """Per-state mean cyclopean (h,v) angles from transition features.

    fc columns: hL,vL,hR,vR (radians). Returns 64 (h,v) frames with
    global-mean fallback for unvisited states (same convention as the
    D6 benchmark's fit_state_frames)."""
    hc = 0.5 * (fc[:, 0] + fc[:, 2])
    vc = 0.5 * (fc[:, 1] + fc[:, 3])
    sh = np.bincount(q, weights=hc, minlength=64)
    sv = np.bincount(q, weights=vc, minlength=64)
    cnt = np.bincount(q, minlength=64)
    gh, gv = float(hc.mean()), float(vc.mean())
    frames = [(float(sh[i] / cnt[i]) if cnt[i] else gh,
               float(sv[i] / cnt[i]) if cnt[i] else gv)
              for i in range(64)]
    return frames


def build_cochains(fc, q, frames):
    """(n,128) sheaf cochains: at each sample's state block, the
    binocular disparity (dh,dv) parallel-transported from the
    cyclopean observation frame to the state frame (spherical LC
    transport, src.q6_d6_binocular.tangent_transport)."""
    n = len(q)
    C = np.zeros((n, 128), dtype=float)
    for i in range(n):
        hc = 0.5 * (fc[i, 0] + fc[i, 2])
        vc = 0.5 * (fc[i, 1] + fc[i, 3])
        dh = fc[i, 2] - fc[i, 0]
        dv = fc[i, 3] - fc[i, 1]
        ((a, b), (c, d)) = tangent_transport((hc, vc), frames[q[i]])
        C[i, 2 * q[i]] = a * dh + b * dv
        C[i, 2 * q[i] + 1] = c * dh + d * dv
    return C


def sheaf_block_features(C, q, filt):
    """Sheaf-filtered cochain restricted to each sample's own state
    block: returns (n,2). filt is a (128,128) matrix (I - tau*L_F)."""
    F = C @ filt.T
    out = np.zeros((len(q), 2))
    for i in range(len(q)):
        out[i] = F[i, 2 * q[i]:2 * q[i] + 2]
    return out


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
        task = p["task"]
        pk = gb.pack_transitions_single(rec)
        recs.setdefault(key, []).append((task, pk))

    subj_trans = {key: gb.merge_packs([pk for _t, pk in rl])
                  for key, rl in recs.items()}

    train_keys, test_keys = gb.subject_split(
        list(subj_trans.keys()), seed=seed)

    def pool(keys):
        return gb.merge_packs([subj_trans[k] for k in keys])

    train_pack = pool(train_keys)
    test_packs = {k: subj_trans[k] for k in test_keys}
    # per-(subject, task) test packs for the per-task breakdown
    # (FB phase B): same transition packs, grouped by task; training
    # stays pooled across tasks
    test_task_packs = {}
    for k in test_keys:
        by_task = {}
        for t, pk in recs[k]:
            by_task.setdefault(t, []).append(pk)
        for t, pls in by_task.items():
            test_task_packs[(k, t)] = gb.merge_packs(pls)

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
    # subsample training transitions for ridge tractability; at full
    # corpus scale cap change rows too (documented in output design)
    rng = np.random.default_rng(seed)
    keep = np.nonzero(ch)[0]
    if len(keep) > 200000:
        keep = rng.choice(keep, 200000, replace=False)
    rest = np.nonzero(~ch.astype(bool))[0]
    n_rest = min(len(rest), 4 * len(keep), 400000)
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

    # ---- M5 authentic sheaf (control 4) -------------------------------
    # Stalks R^2 on the 64 Q6 vertices; cochain = disparity transported
    # to per-state frames; L_F = delta_F^T delta_F for three transports:
    # flat graph, spherical LC (frames from train), learned diagonal
    # restrictions (fit on train change rows only -- PR #1430 object).
    fc_tr = np.hstack([xL, xR])
    frames = state_frames(fc_tr, q)
    filt_graph = np.eye(128) - d6base.TAU * d6base.laplacian_matrix(
        Q6BinocularSheaf.flat())
    filt_sph = np.eye(128) - d6base.TAU * d6base.laplacian_matrix(
        build_spherical_q6_sheaf(frames))
    # internal train/val split of change rows FIRST: restriction maps,
    # CE weights and temperatures are fitted on fit_rows only;
    # val_rows are used exclusively for temperature scaling, never for
    # any fit (reviewer requirement, PR #1438 phase A).
    rng3 = np.random.default_rng(seed + 11)
    ch_perm = rng3.permutation(len(ch_idx))
    n_val = max(1, int(0.15 * len(ch_perm)))
    val_rows, fit_rows = ch_perm[:n_val], ch_perm[n_val:]
    q_fit_idx = q[ch_idx][fit_rows]
    qn_fit = qn[ch_idx][fit_rows]
    qn_val = qn[ch_idx][val_rows]

    fc_ch = np.hstack([xL[ch_idx], xR[ch_idx]])
    C_ch = build_cochains(fc_ch, q[ch_idx], frames)
    # learned restrictions fit on FIT rows only -- val/test rows never
    # enter the restriction fit
    filts = {"graph": filt_graph, "spherical": filt_sph}
    lap_dict = {}
    lp_dict = {}
    for nm, lp in (
            ("learned", fit_edge_restrictions(
                C_ch[fit_rows], np.arange(len(fit_rows)),
                regularization=0.05)),
            ("learned_shared", fit_direction_shared_restrictions(
                C_ch[fit_rows], np.arange(len(fit_rows))))):
        L_l = learned_sheaf_laplacian(lp)
        lap_dict[nm] = L_l
        lp_dict[nm] = lp
        lam = float(np.linalg.eigvalsh(L_l)[-1])
        tau_l = 0.9 / lam if lam > 1e-12 else 0.0
        filts[nm] = np.eye(128) - tau_l * L_l
        if nm == "learned":
            learned_tau = tau_l

    # ---- phase C: Bochner/Weitzenboeck split of the learned
    # Laplacian -> M6 (connection/Bochner part) and curvature-block
    # (Forman part) controlled ablations of M5 = B + F -------------
    wb = {}
    if "learned" in lap_dict:
        L_l = lap_dict["learned"]
        dec = block_bochner_weitzenboeck(L_l, block_size=2)
        B, Fm = dec.bochner, dec.forman
        wb["learned"] = {
            "bochner_forman_split": bochner_forman_split(L_l),
            "curvature": dataclasses.asdict(
                curvature_report(lp_dict["learned"])),
        }
        lamB = float(np.linalg.eigvalsh(B)[-1])
        eigF = np.linalg.eigvalsh(Fm)
        lamF = float(max(abs(eigF[0]), abs(eigF[-1])))
        filts["learned_bochner"] = (
            np.eye(128) - (0.9 / lamB if lamB > 1e-12 else 0.0) * B)
        filts["learned_forman"] = (
            np.eye(128) - (0.9 / lamF if lamF > 1e-12 else 0.0) * Fm)
        wb["learned"]["forman_lambda_min"] = float(eigF[0])
        wb["learned"]["forman_lambda_max"] = float(eigF[-1])
    # spherical sheaf: orthogonal transports -> holonomy via
    # Q6BinocularSheaf; graph sheaf: trivial
    sph_sheaf = build_spherical_q6_sheaf(frames)
    wb["spherical"] = {
        "curvature_energy": sph_sheaf.curvature_energy(),
        "bochner_forman_split": bochner_forman_split(
            d6base.laplacian_matrix(sph_sheaf)),
    }
    wb["graph"] = {
        "bochner_forman_split": bochner_forman_split(
            d6base.laplacian_matrix(Q6BinocularSheaf.flat())),
    }
    Fbase_fit = Q6DynamicSheaf._trans_features_static(
        xL[ch_idx][fit_rows], xR[ch_idx][fit_rows], q_fit_idx)
    Fbase_val = Q6DynamicSheaf._trans_features_static(
        xL[ch_idx][val_rows], xR[ch_idx][val_rows],
        q[ch_idx][val_rows])
    sf_tr = {nm: sheaf_block_features(C_ch[fit_rows], q_fit_idx, f)
             for nm, f in filts.items()}
    sf_v = {nm: sheaf_block_features(C_ch[val_rows],
              q[ch_idx][val_rows], f) for nm, f in filts.items()}

    def fit_ce_variant(extra_fit, extra_val):
        Ff = np.hstack([Fbase_fit, extra_fit])
        Fv = np.hstack([Fbase_val, extra_val])
        W = softmax_ce_fit(Ff, qn_fit, l2=1e-4, epochs=40,
                           lr=0.05, batch=8192, seed=seed)
        Tv, _ = temperature_scale(Fv @ W, qn_val)
        return W, Tv

    W_base, T_base = fit_ce_variant(
        np.zeros((len(fit_rows), 0)), np.zeros((len(val_rows), 0)))
    W_m5 = {}
    for nm in filts:
        W_m5[nm] = fit_ce_variant(sf_tr[nm], sf_v[nm])

    def sector_of(states):
        a, b = states // 8, states % 8
        return np.where((a == 0) & (b == 0), "1",
               np.where(b == 0, "7_L",
               np.where(a == 0, "7_R", "49")))

    # leave-one-sector-out ablation on the LEARNED-sheaf features
    sec_fit = sector_of(q_fit_idx)
    loco_W = {}
    for sec_name in ("1", "7_L", "7_R", "49"):
        keepm = sec_fit != sec_name
        if keepm.sum() < 1000:
            continue
        Ff = np.hstack([Fbase_fit[keepm], sf_tr["learned"][keepm]])
        loco_W[sec_name] = softmax_ce_fit(
            Ff, qn_fit[keepm], l2=1e-4, epochs=40, lr=0.05,
            batch=8192, seed=seed)

    m4 = {"accuracy": [], "log_loss": [], "coherence_js": [],
          "gate_bce": []}
    m4s = {"accuracy": [], "log_loss": []}
    m4ce = {"accuracy": [], "log_loss": []}
    m4t = {"accuracy": [], "log_loss": []}
    m5_base = {}          # subj -> (acc, ll) base CE val-calibrated
    m5_acc = {}           # variant -> [acc per subject]
    m5_ll = {}            # variant -> [ll per subject]
    m5_diff = []          # paired learned-sheaf minus base-CE acc
    m5_diff_shared = []   # paired direction-shared sheaf minus base
    m5_diff_bochner = []  # paired M6 (Bochner/connection) minus base
    m5_diff_forman = []   # paired Forman/curvature-block minus base
    loco_acc = {}         # sector -> [acc per subject]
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
        # ---- M5 sheaf variants (control 4), val-calibrated protocol --
        fc_te = np.hstack([aL[m], aR[m]])
        C_te = build_cochains(fc_te, xt_state, frames)
        Fbase_te = Q6DynamicSheaf._trans_features_static(
            aL[m], aR[m], qq[m])
        # base CE head (same fit/val protocol as M5)
        Zb = Fbase_te @ W_base / T_base
        Zb -= Zb.max(1, keepdims=True)
        Eb = np.exp(Zb)
        Pb = Eb / Eb.sum(1, keepdims=True)
        acc_b2, ll_b2 = acc_ll_rows(Pb, yt)
        m5_base[k] = (acc_b2, ll_b2)
        sf_cache = {}
        for nm, (Wv, Tv) in W_m5.items():
            sf = sheaf_block_features(C_te, xt_state, filts[nm])
            sf_cache[nm] = sf
            Fv = np.hstack([Fbase_te, sf])
            Zv = Fv @ Wv / Tv
            Zv -= Zv.max(1, keepdims=True)
            Ev = np.exp(Zv)
            Pv = Ev / Ev.sum(1, keepdims=True)
            acc_v, ll_v = acc_ll_rows(Pv, yt)
            m5_acc.setdefault(nm, []).append(acc_v)
            m5_ll.setdefault(nm, []).append(ll_v)
            if nm == "learned":
                acc_l = acc_v
            elif nm == "learned_shared":
                acc_ls = acc_v
        # paired per-subject differences vs base CE
        m5_diff.append(acc_l - acc_b2)
        m5_diff_shared.append(acc_ls - acc_b2)
            elif nm == "learned_bochner":
                acc_b = acc_v
            elif nm == "learned_forman":
                acc_f = acc_v
        # paired per-subject differences vs base CE
        m5_diff.append(acc_l - acc_b2)
        m5_diff_shared.append(acc_ls - acc_b2)
        m5_diff_bochner.append(acc_b - acc_b2)
        m5_diff_forman.append(acc_f - acc_b2)
        # leave-one-sector-out (accuracy only; temperature irrelevant)
        Fl = np.hstack([Fbase_te, sf_cache["learned"]])
        for sec_name, Wl in loco_W.items():
            Zl = Fl @ Wl
            Zl -= Zl.max(1, keepdims=True)
            El = np.exp(Zl)
            Pl = El / El.sum(1, keepdims=True)
            acc_lc, _ = acc_ll_rows(Pl, yt)
            loco_acc.setdefault(sec_name, []).append(acc_lc)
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

    # ---- per-task breakdown (phase B): identical fitted objects and
    # protocol, change rows only, recordings grouped by task --------
    task_scores = {}    # (task, model) -> {subj: (acc, ll)}
    task_paired = {}    # task -> {"learned_minus_base": {subj: d}, ...}
    for (k, t), pk in test_task_packs.items():
        (aL, aR, aLp, aRp, qq, qn_, cc, idx,
         azl, azr, azlp, azrp) = pack_sheaf_features(pk)
        m = cc == 1
        if not m.any():
            continue
        yt = qn_[m]
        xt_state = qq[m]
        scores = {}
        scores["gated_markov_M3"] = acc_ll_rows(
            jm_gated[xt_state], yt)
        Fte = Q6DynamicSheaf._trans_features_static(
            aL[m], aR[m], qq[m])
        scores["M4_softmax_ce"] = acc_ll_rows(
            softmax_ce_probs(Fte, Wce), yt)
        Zb = Fte @ W_base / T_base
        Zb -= Zb.max(1, keepdims=True)
        Eb = np.exp(Zb)
        Pb = Eb / Eb.sum(1, keepdims=True)
        scores["base_ce_valcal"] = acc_ll_rows(Pb, yt)
        fc_te = np.hstack([aL[m], aR[m]])
        C_te = build_cochains(fc_te, xt_state, frames)
        for nm in ("learned", "learned_shared"):
            sf = sheaf_block_features(C_te, xt_state, filts[nm])
            Fv = np.hstack([Fte, sf])
            Wv, Tv = W_m5[nm]
            Zv = Fv @ Wv / Tv
            Zv -= Zv.max(1, keepdims=True)
            Ev = np.exp(Zv)
            Pv = Ev / Ev.sum(1, keepdims=True)
            scores[f"M5_{nm}"] = acc_ll_rows(Pv, yt)
        for nm_, sc in scores.items():
            task_scores.setdefault((t, nm_), {})[k] = sc
        dp = task_paired.setdefault(
            t, {"learned_minus_base": {}, "shared_minus_base": {}})
        dp["learned_minus_base"][k] = (
            scores["M5_learned"][0] - scores["base_ce_valcal"][0])
        dp["shared_minus_base"][k] = (
            scores["M5_learned_shared"][0]
            - scores["base_ce_valcal"][0])

    per_task_out = {}
    for (t, nm_), d in sorted(task_scores.items()):
        per_task_out.setdefault(t, {})[nm_] = {
            "accuracy": gb.bootstrap_ci([v[0] for v in d.values()]),
            "log_loss": gb.bootstrap_ci([v[1] for v in d.values()]),
            "n_subjects": len(d)}
    for t, dp in task_paired.items():
        per_task_out[t]["paired_diff_learned_minus_base"] = \
            gb.bootstrap_ci(list(dp["learned_minus_base"].values()))
        per_task_out[t]["paired_diff_shared_minus_base"] = \
            gb.bootstrap_ci(list(dp["shared_minus_base"].values()))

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
        "status": f"NUMERIC on {n_subjects}-subject ensemble -- NOT "
                  "physiological validation of Q6 or of sheaves",
        "spec": "research/vesica_spacetime_audit/52_q6_dynamic_binocular_sheaf.md",
        "issue": 1434,
        "preprocessing": "IDENTICAL to PR #1432 (audit_gazebasevr_q6): "
                         "same zip, seeded subject subset, 70/30 "
                         "subject split, certified zone->T->Q6 on "
                         "paired samples",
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
            "sheaf_m5_control4": {
                "protocol": "identical split/features/rows; M5 = "
                            "base CE head + 2 sheaf-filtered disparity "
                            "coords at own state block; L_F = "
                            "delta^T delta for graph/spherical/"
                            "learned/learned_shared transports; "
                            "learned/learned_shared/"
                            "learned_bochner(M6)/learned_forman "
                            "transports; "
                            "restrictions and CE weights fit on "
                            "fit_rows only; temperature fitted on "
                            "internal validation rows only; paired "
                            "unit = held-out subjects",
                "base_ce_valcal": {
                    "accuracy": gb.bootstrap_ci(
                        [v[0] for v in m5_base.values()]),
                    "log_loss": gb.bootstrap_ci(
                        [v[1] for v in m5_base.values()]),
                },
                "variants": {
                    nm: {"accuracy": gb.bootstrap_ci(m5_acc[nm]),
                         "log_loss": gb.bootstrap_ci(m5_ll[nm])}
                    for nm in m5_acc},
                "model_map": "M6_connection = learned_bochner "
                             "(Bochner part B of L_F = B + F); "
                             "M7_connection_plus_curvature = "
                             "learned (full L_F = B + F, identical "
                             "to M5); learned_forman isolates the "
                             "block-diagonal Forman/curvature part",
                "paired_diff_learned_minus_base":
                    gb.bootstrap_ci(m5_diff),
                "paired_diff_learned_shared_minus_base":
                    gb.bootstrap_ci(m5_diff_shared),
                "paired_diff_learned_bochner_minus_base":
                    gb.bootstrap_ci(m5_diff_bochner),
                "paired_diff_learned_forman_minus_base":
                    gb.bootstrap_ci(m5_diff_forman),
                "loco_sector_ablation_learned": {
                    sec: gb.bootstrap_ci(v) for sec, v in
                    loco_acc.items()},
                "learned_tau": learned_tau,
                "paired_unit": "7 held-out subjects (paired "
                               "per-subject differences, not 24 "
                               "independent observations)",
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
            "sheaf_weitzenbock": wb,
            "per_task_change_only": per_task_out,
        },
        "confound": "RESOLVED for feature richness by the "
                    "M4_state_only_ablation row (one-hot zone inputs, "
                    "same architecture/split). Remaining caveat: this "
                    "model is a product-of-experts ridge network with "
                    "JS-divergence coherence -- it is NOT yet a sheaf "
                    "Laplacian L_F = delta*_F delta_F (reviewer comment "
                    "on PR #1436). M5 sheaf variants DO use a true "
                    "sheaf Laplacian L_F = delta*_F delta_F (issue "
                    "#1434 control 4, PR #1438)",
        "limitations": [
            "ridge heads are least-squares approximations; M4 "
            "log-loss is uncalibrated (same caveat as synthetic run)",
            "M5 learned restrictions are diagonal positive gains "
            "(PR #1430 machinery); full non-orthogonal transports "
            "remain OPEN",
            "Weitzenbock decomposition NOT derived for this operator",
            "24-subject seeded ensemble; paired statistics have n=7 "
            "held-out subjects; generalization to all 407 "
            "participants and other tasks remains OPEN",
            f"{n_subjects}-subject seeded ensemble; paired "
            "statistics are per held-out subject; results are "
            "NUMERIC, generalization beyond this corpus OPEN",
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
