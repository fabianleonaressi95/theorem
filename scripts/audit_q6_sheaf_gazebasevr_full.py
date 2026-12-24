"""Q6 Dynamic Binocular Sheaf -- FULL-CORPUS GazeBaseVR benchmark.

Phase B of issue #1434: all 407 participants, strict per-subject
split, identical model/protocol definitions as
audit_q6_sheaf_gazebasevr.py (24-subject ensemble, PRs #1436/#1438)
but with a STREAMING driver: transition packs are built per subject
and only protocol-required rows are retained, because the full
corpus does not fit in memory.

Sampling protocol (documented, seeded):
  TRAIN subjects: per subject keep up to CH_PER_SUBJ change rows and
    REST_PER_SUBJ persistence rows (uniform without replacement).
    All downstream fits/caps are IDENTICAL to the 24-subject script
    (ridge fit_idx caps, ch_idx 60k cap for CE/restrictions,
    internal 85/15 fit/val split, temperature on val only).
  TEST subjects: ALL change rows retained (features + labels + task);
    plus GATE_SAMPLE valid rows per subject for gate_bce/coherence.

Baselines M1/M3 are fitted on the retained (valid-prev) rows rather
than every transition -- a documented approximation at corpus scale.

Metrics are change-only, per held-out subject; per-task breakdown
uses the task label of each retained transition row.
"""
from __future__ import annotations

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
import audit_q6_sheaf_gazebasevr as sa  # noqa: E402
from src.q6_dynamic_sheaf import (  # noqa: E402
    Q6DynamicSheaf, sheaf_energy, softmax_ce_fit, softmax_ce_probs,
    temperature_scale,
)
from src.q6_learned_binocular_sheaf import (  # noqa: E402
    fit_direction_shared_restrictions, fit_edge_restrictions,
    learned_sheaf_laplacian,
)
from src.q6_d6_binocular import build_spherical_q6_sheaf  # noqa: E402
from src.q6_sheaf_vision import Q6BinocularSheaf  # noqa: E402
from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges  # noqa: E402
from src.q6_sheaf_weitzenbock import (  # noqa: E402
    bochner_forman_split, curvature_report,
)
from src.q6_weitzenbock import block_bochner_weitzenboeck  # noqa: E402
from src import q6_sign_s2  # noqa: E402
import audit_q6_d6_sheaf_benchmark as d6base  # noqa: E402

OUT_DEFAULT = REPO / "audits" / "Q6_SHEAF_GAZEBASEVR_FULL.json"

CH_PER_SUBJ = 1500     # max change rows kept per TRAIN subject
REST_PER_SUBJ = 1500   # max persistence rows kept per TRAIN subject
GATE_SAMPLE = 3000     # valid rows kept per TEST subject (gate/coh)


def person_key(p):
    """Participant identity = numeric subject id. 85 of the 407
    participants have recordings in multiple rounds; grouping by
    (round, subject) would leak the same person across the split
    (verified against participant_details.xlsx: 502 round-keys vs
    407 unique Participant IDs, bijection confirmed)."""
    return p["subject"]


def subject_packs(zf, members, key):
    """Load all recordings of one participant, return merged
    transition pack (train side; task labels not needed)."""
    parts = []
    for name, p in members:
        if person_key(p) != key:
            continue
        try:
            d = gb.load_recording(zf, name)
        except Exception:
            continue
        if d.ndim != 2 or d.shape[1] < 16 or d.shape[0] < 100:
            continue
        rec = gb.recording_states(d)
        parts.append(gb.pack_transitions_single(rec))
    if not parts:
        return None
    return gb.merge_packs(parts)


def subject_task_packs(zf, members, key):
    """Return {task: merged pack} for one participant (test side)."""
    by_task = {}
    for name, p in members:
        if person_key(p) != key:
            continue
        try:
            d = gb.load_recording(zf, name)
        except Exception:
            continue
        if d.ndim != 2 or d.shape[1] < 16 or d.shape[0] < 100:
            continue
        rec = gb.recording_states(d)
        by_task.setdefault(p["task"], []).append(
            gb.pack_transitions_single(rec))
    return {t: gb.merge_packs(pl) for t, pl in by_task.items()}


def feat_dict(f):
    """pack_sheaf_features tuple -> dict for compact storage."""
    (xL, xR, xLp, xRp, q, qn, ch, idx,
     zl, zr, zlp, zrp) = f
    return {"xL": xL, "xR": xR, "xLp": xLp, "xRp": xRp,
            "q": q, "qn": qn, "ch": ch,
            "zl": zl, "zr": zr, "zlp": zlp, "zrp": zrp}


def run(zip_path, seed, out_path, limit=None):
    zf = zipfile.ZipFile(zip_path)
    members = gb.list_members(zf)
    # participant-level keys: 407 unique participants (85 with
    # multiple recording rounds pooled into one group)
    keys = sorted({person_key(p) for _n, p in members})
    if limit:
        keys = keys[:limit]
    by_subj = {k: [(n, p) for n, p in members
                   if person_key(p) == k] for k in keys}
    train_keys, test_keys = gb.subject_split(keys, seed=seed)
    test_set = set(test_keys)

    rng = np.random.default_rng(seed)

    # ---------------- streaming pass over subjects -----------------
    tr = {k: [] for k in
          ("xL", "xR", "xLp", "xRp", "q", "qn", "ch",
           "zl", "zr", "zlp", "zrp")}
    te_ch = {}       # key -> feat_dict rows with ch==1 (ALL kept)
    te_task = {}     # key -> {task: row-index list into te_ch[key]}
    te_gate = {}     # key -> feat_dict rows for gate/coherence

    for si, key in enumerate(keys):
        ml = by_subj[key]
        if key in test_set:
            # per-task packs -> features; keep ALL change rows plus a
            # seeded sample of valid rows for gate/coherence
            fd_all = {}
            for t, pk in subject_task_packs(zf, ml, key).items():
                fd_all[t] = feat_dict(sa.pack_sheaf_features(pk))
            order = list(fd_all)
            merged = {k2: np.concatenate([fd_all[t][k2] for t in order])
                      for k2 in fd_all[order[0]]}
            tasks_arr = np.concatenate(
                [np.full(len(fd_all[t]["ch"]), t) for t in order])
            chm = merged["ch"] == 1
            keep_idx = np.nonzero(chm)[0]
            valid_idx = np.nonzero(~chm)[0]
            g = min(GATE_SAMPLE, len(valid_idx))
            gate_sel = rng.choice(valid_idx, size=g,
                                  replace=False) if g else \
                np.array([], dtype=int)
            sel = np.sort(np.concatenate([keep_idx, gate_sel]))
            is_gate = np.isin(sel, gate_sel)
            row = {k2: merged[k2][sel] for k2 in merged}
            te_ch[key] = {k2: row[k2][~is_gate] for k2 in row}
            te_gate[key] = {k2: row[k2][is_gate] for k2 in row}
            # task labels aligned to the NON-gate rows
            te_task[key] = tasks_arr[sel][~is_gate]
            del merged, fd_all
        else:
            pk = subject_packs(zf, ml, key)
            if pk is None:
                continue
            f = sa.pack_sheaf_features(pk)
            fd = feat_dict(f)
            chm = fd["ch"] == 1
            ch_rows = np.nonzero(chm)[0]
            rest_rows = np.nonzero(~chm)[0]
            n_ch = min(len(ch_rows), CH_PER_SUBJ)
            n_rs = min(len(rest_rows), REST_PER_SUBJ)
            sel_ch = rng.choice(ch_rows, size=n_ch,
                                replace=False) if n_ch else \
                np.array([], dtype=int)
            sel_rs = rng.choice(rest_rows, size=n_rs,
                                replace=False) if n_rs else \
                np.array([], dtype=int)
            sel = np.sort(np.concatenate([sel_ch, sel_rs]))
            for k2 in tr:
                tr[k2].append(fd[k2][sel])
            del pk, f, fd
        if (si + 1) % 25 == 0:
            print(f"  subjects {si + 1}/{len(keys)}", flush=True)

    for k2 in tr:
        tr[k2] = np.concatenate(tr[k2]) if tr[k2] else \
            np.array([])

    # ---------------- models (identical definitions) ----------------
    q, qn, ch = tr["q"], tr["qn"], tr["ch"]
    xL, xR = tr["xL"], tr["xR"]
    xLp, xRp = tr["xLp"], tr["xRp"]
    zl, zr, zlp, zrp = (tr["zl"], tr["zr"], tr["zlp"], tr["zrp"])

    pm = gb.fit_marginal_product(qn)
    tr_chg = q != qn
    jm_gated = gb.fit_joint_markov(q[tr_chg], qn[tr_chg])

    keep = np.nonzero(ch == 1)[0]
    if len(keep) > 200000:
        keep = rng.choice(keep, 200000, replace=False)
    rest = np.nonzero(ch == 0)[0]
    n_rest = min(len(rest), 4 * len(keep), 400000)
    rest_sub = rng.choice(rest, size=n_rest, replace=False)
    fit_idx = np.sort(np.concatenate([keep, rest_sub]))

    model = Q6DynamicSheaf.fit(
        xL[fit_idx], xR[fit_idx], q[fit_idx], qn[fit_idx],
        ch[fit_idx], xLp[fit_idx], xRp[fit_idx],
        alpha_state=10.0, alpha_gate=10.0, alpha_trans=10.0)
    sL, sR, sLp, sRp = sa.state_only_inputs(zl, zr, zlp, zrp)
    model_so = Q6DynamicSheaf.fit(
        sL[fit_idx], sR[fit_idx], q[fit_idx], qn[fit_idx],
        ch[fit_idx], sLp[fit_idx], sRp[fit_idx],
        alpha_state=10.0, alpha_gate=10.0, alpha_trans=10.0)

    ch_idx = np.nonzero(ch == 1)[0]
    if len(ch_idx) > 60000:
        ch_idx = rng.choice(ch_idx, 60000, replace=False)
    Ftr = Q6DynamicSheaf._trans_features_static(
        xL[ch_idx], xR[ch_idx], q[ch_idx])
    Wce = softmax_ce_fit(Ftr, qn[ch_idx], l2=1e-4, epochs=40,
                         lr=0.05, batch=8192, seed=seed)
    logits_tr = model.next_logits(xL[ch_idx], xR[ch_idx], q[ch_idx])
    T_cal, _ = temperature_scale(logits_tr, qn[ch_idx])

    # ---- M5 sheaf (fit rows only for restrictions; val for temp) ---
    fc_tr = np.hstack([xL, xR])
    frames = sa.state_frames(fc_tr, q)
    filt_graph = np.eye(128) - d6base.TAU * d6base.laplacian_matrix(
        Q6BinocularSheaf.flat())
    filt_sph = np.eye(128) - d6base.TAU * d6base.laplacian_matrix(
        build_spherical_q6_sheaf(frames))
    fc_ch = np.hstack([xL[ch_idx], xR[ch_idx]])
    C_ch = sa.build_cochains(fc_ch, q[ch_idx], frames)

    rng3 = np.random.default_rng(seed + 11)
    ch_perm = rng3.permutation(len(ch_idx))
    n_val = max(1, int(0.15 * len(ch_perm)))
    val_rows, fit_rows = ch_perm[:n_val], ch_perm[n_val:]
    q_fit_idx = q[ch_idx][fit_rows]
    qn_fit = qn[ch_idx][fit_rows]
    qn_val = qn[ch_idx][val_rows]

    filts = {"graph": filt_graph, "spherical": filt_sph}
    lap_dict, lp_dict = {}, {}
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

    # phase C: Bochner/Weitzenboeck split -> M6 (B) / Forman (F)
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
        # decisive controls (PR #1444 mandate): F is block-diagonal,
        # so its own-state feature depends ONLY on the local cochain.
        # cochain_raw = unfiltered transported disparity (same 2-dim
        # capacity, zero sheaf structure); forman_perm = F with the
        # 64 state blocks randomly permuted (same block norms and
        # spectrum, destroyed state assignment).
        filts["cochain_raw"] = np.eye(128)
        rng4 = np.random.default_rng(seed + 23)
        vperm = rng4.permutation(64)
        P = np.zeros((128, 128))
        for new_i, old_i in enumerate(vperm):
            P[2 * new_i:2 * new_i + 2, 2 * old_i:2 * old_i + 2] = \
                np.eye(2)
        F_perm = P @ Fm @ P.T
        filts["forman_perm"] = (
            np.eye(128)
            - (0.9 / lamF if lamF > 1e-12 else 0.0) * F_perm)
        wb["learned"]["forman_perm_seed"] = seed + 23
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

    # Q6 -> S^2 candidate map (PR #1439 projection): align the 64
    # empirical per-state (h,v) frames, mapped to S^2, against the
    # 64 projected sign-vertex directions, paired by state index.
    # NUMERIC diagnostic for the CONDITIONAL identification of the
    # cut-and-project sphere with the gaze sphere.
    try:
        fr = np.asarray(frames, dtype=float)
        Fdirs = q6_sign_s2.angles_to_s2(fr)
        wb["q6_s2_candidate"] = {
            "map": "state bits -> {+-1}^6 -> v @ P_parallel "
                   "(PR #1439 D6->H3 cut-and-project) -> radial S^2",
            "parallel": q6_sign_s2.alignment_report(
                Fdirs, q6_sign_s2.s2_directions(perp=False),
                seed=seed),
            "perpendicular": q6_sign_s2.alignment_report(
                Fdirs, q6_sign_s2.s2_directions(perp=True),
                seed=seed),
            "status": "CONDITIONAL candidate map; alignment is "
                      "NUMERIC evidence only, chart convention "
                      "declared in src/q6_sign_s2.angles_to_s2",
        }
    except Exception as exc:  # never let diagnostics kill the run
        wb["q6_s2_candidate"] = {"error": str(exc)}

    Fbase_fit = Q6DynamicSheaf._trans_features_static(
        xL[ch_idx][fit_rows], xR[ch_idx][fit_rows], q_fit_idx)
    Fbase_val = Q6DynamicSheaf._trans_features_static(
        xL[ch_idx][val_rows], xR[ch_idx][val_rows],
        q[ch_idx][val_rows])
    sf_tr = {nm: sa.sheaf_block_features(C_ch[fit_rows], q_fit_idx, f)
             for nm, f in filts.items()}
    sf_v = {nm: sa.sheaf_block_features(C_ch[val_rows],
              q[ch_idx][val_rows], f) for nm, f in filts.items()}

    # ---- relational field features (roadmap item: holonomy/residual
    # beyond F).  sheaf_block_features only ever sees the DIAGONAL
    # 2x2 block of a filter because each cochain row is supported on
    # a single state block -- so every existing M5 variant is
    # intrinsically LOCAL.  To test relational structure we build a
    # dense per-state mean cochain field mu (64,2) from fit_rows
    # ONLY, then apply the full 128x128 filter: off-diagonal blocks
    # now genuinely mix neighbouring states.
    Cf_fit = C_ch[fit_rows].reshape(len(fit_rows), 64, 2)
    own_fit = Cf_fit[np.arange(len(fit_rows)), q_fit_idx, :]
    mu2 = np.zeros((64, 2))
    cnt_mu = np.bincount(q_fit_idx, minlength=64)
    np.add.at(mu2, q_fit_idx, own_fit)
    gmean = own_fit.mean(0) if len(own_fit) else np.zeros(2)
    mu2 = np.divide(mu2, cnt_mu[:, None],
                    out=np.tile(gmean, (64, 1)),
                    where=cnt_mu[:, None] > 0)
    mu_flat = mu2.reshape(-1)

    def field_tbl(fmat):
        """(64,2) per-state feature table = filt applied to the
        dense mean-cochain field; gather by state index."""
        return (fmat @ mu_flat).reshape(64, 2)

    q_val_idx = q[ch_idx][val_rows]

    # neighbour-mean raw field: graph adjacency average of mu,
    # zero learned parameters, purely relational control
    edges_q6 = q6_edges()
    adj = np.zeros((64, 64))
    for u, v, _k in edges_q6:
        adj[u, v] += 1.0
        adj[v, u] += 1.0
    deg = adj.sum(1, keepdims=True)
    nbr_tbl = (adj @ mu2) / np.maximum(deg, 1.0)

    # edge-residual divergence per state: r_e = A_e mu_u - B_e mu_v,
    # accumulated with orientation sign (u:+, v:-), degree-normalised.
    # learned_div uses the fitted restrictions; graph_div is the
    # parameter-free control (A=B=I -> mu_u - mu_v).
    def div_table(left_scales, right_scales):
        div = np.zeros((64, 2))
        for e, (u, v, _k) in enumerate(edges_q6):
            r = (left_scales[e] * mu2[u]
                 - right_scales[e] * mu2[v])
            div[u] += r
            div[v] -= r
        return div / 6.0

    ones2 = np.ones((len(edges_q6), 2))
    ld_tbl = div_table(lp_dict["learned"].left_scales,
                       lp_dict["learned"].right_scales)
    gd_tbl = div_table(ones2, ones2)

    field_names = ("graph", "spherical", "learned",
                   "learned_shared", "learned_forman", "cochain_raw")
    field_tbls = {nm: field_tbl(filts[nm]) for nm in field_names}

    def make_feats(Cr, qr):
        """All M5 extra-feature variants for cochain rows Cr at
        states qr.  Filter variants are per-sample; field/div/nbr
        variants are per-state tables gathered by state."""
        out = {nm: sa.sheaf_block_features(Cr, qr, f)
               for nm, f in filts.items()}
        for nm, tbl in field_tbls.items():
            out[f"field_{nm}"] = tbl[qr]
        out["nbr_raw"] = nbr_tbl[qr]
        out["learned_div"] = ld_tbl[qr]
        out["graph_div"] = gd_tbl[qr]
        out["combo4"] = np.hstack(
            [out["cochain_raw"], out["field_learned"]])
        out["combo8"] = np.hstack(
            [out["cochain_raw"], out["nbr_raw"],
             out["field_learned"], out["learned_div"]])
        return out

    sf_tr = make_feats(C_ch[fit_rows], q_fit_idx)
    sf_v = make_feats(C_ch[val_rows], q_val_idx)

    def fit_ce_variant(extra_fit, extra_val):
        Ff = np.hstack([Fbase_fit, extra_fit])
        Fv = np.hstack([Fbase_val, extra_val])
        W = softmax_ce_fit(Ff, qn_fit, l2=1e-4, epochs=40,
                           lr=0.05, batch=8192, seed=seed)
        Tv, _ = temperature_scale(Fv @ W, qn_val)
        return W, Tv

    W_base, T_base = fit_ce_variant(
        np.zeros((len(fit_rows), 0)), np.zeros((len(val_rows), 0)))
    W_m5 = {nm: fit_ce_variant(sf_tr[nm], sf_v[nm]) for nm in filts}
    W_m5 = {nm: fit_ce_variant(sf_tr[nm], sf_v[nm])
            for nm in sf_tr}

    def sector_of(states):
        a, b = states // 8, states % 8
        return np.where((a == 0) & (b == 0), "1",
               np.where(b == 0, "7_L",
               np.where(a == 0, "7_R", "49")))

    # LOCO on learned-sheaf features (fit rows only)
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

    # ---------------- per-subject test evaluation -------------------
    m4 = {"accuracy": [], "log_loss": []}
    m4s = {"accuracy": [], "log_loss": []}
    m4ce = {"accuracy": [], "log_loss": []}
    m4t = {"accuracy": [], "log_loss": []}
    base_m = {"marginal": [], "gated_markov": []}
    m5_base, m5_acc, m5_ll = {}, {}, {}
    m5_diff, m5_diff_shared = [], []
    m5_diff_bochner, m5_diff_forman = [], []
    m5_diff_raw, m5_diff_fperm = [], []
    m5_diff_extra = {}   # relational/capacity variants -> [d]
    loco_acc = {}
    sector_stats = {}
    coh_js, gate_bce = [], []
    task_rows_out = {}   # task -> model -> [per-subject (acc,ll)]
    task_paired = {}     # task -> diffname -> [d]

    for k in test_keys:
        fd = te_ch.get(k)
        if fd is None or len(fd["ch"]) == 0:
            continue
        # all retained rows are change rows for te_ch; gate sample
        # handled separately below
        yt = fd["qn"]
        xt_state = fd["q"]
        aL, aR = fd["xL"], fd["xR"]

        Pnext = model.next_posterior(aL, aR, fd["q"])
        acc, ll = sa.acc_ll_rows(Pnext, yt)
        m4["accuracy"].append(acc); m4["log_loss"].append(ll)

        sLi, sRi, _, _ = sa.state_only_inputs(
            fd["zl"], fd["zr"], fd["zlp"], fd["zrp"])
        Pso = model_so.next_posterior(sLi, sRi, fd["q"])
        acc_so, ll_so = sa.acc_ll_rows(Pso, yt)
        m4s["accuracy"].append(acc_so); m4s["log_loss"].append(ll_so)

        Fte = Q6DynamicSheaf._trans_features_static(aL, aR, fd["q"])
        Pce = softmax_ce_probs(Fte, Wce)
        acc_ce, ll_ce = sa.acc_ll_rows(Pce, yt)
        m4ce["accuracy"].append(acc_ce); m4ce["log_loss"].append(ll_ce)

        Zt = model.next_logits(aL, aR, fd["q"]) / T_cal
        Zt -= Zt.max(1, keepdims=True)
        Et = np.exp(Zt); Pt = Et / Et.sum(1, keepdims=True)
        acc_t, ll_t = sa.acc_ll_rows(Pt, yt)
        m4t["accuracy"].append(acc_t); m4t["log_loss"].append(ll_t)

        # baselines M1/M3 on same rows
        base_m["marginal"].append(gb.score_rows(
            np.tile(pm, (len(yt), 1)), yt))
        base_m["gated_markov"].append(gb.score_rows(
            jm_gated[xt_state], yt))

        # M5 variants
        fc_te = np.hstack([aL, aR])
        C_te = sa.build_cochains(fc_te, xt_state, frames)
        Zb = Fte @ W_base / T_base
        Zb -= Zb.max(1, keepdims=True)
        Eb = np.exp(Zb); Pb = Eb / Eb.sum(1, keepdims=True)
        acc_b2, ll_b2 = sa.acc_ll_rows(Pb, yt)
        m5_base[k] = (acc_b2, ll_b2)
        sf_cache = {}
        acc_l = acc_ls = None
        for nm, (Wv, Tv) in W_m5.items():
            sf = sa.sheaf_block_features(C_te, xt_state, filts[nm])
        sf_all = make_feats(C_te, xt_state)
        sf_cache = {}
        acc_l = acc_ls = None
        acc_extra = {}
        for nm, (Wv, Tv) in W_m5.items():
            sf = sf_all[nm]
            sf_cache[nm] = sf
            Fv = np.hstack([Fte, sf])
            Zv = Fv @ Wv / Tv
            Zv -= Zv.max(1, keepdims=True)
            Ev = np.exp(Zv); Pv = Ev / Ev.sum(1, keepdims=True)
            acc_v, ll_v = sa.acc_ll_rows(Pv, yt)
            m5_acc.setdefault(nm, []).append(acc_v)
            m5_ll.setdefault(nm, []).append(ll_v)
            if nm == "learned":
                acc_l = acc_v
            elif nm == "learned_shared":
                acc_ls = acc_v
            elif nm == "learned_bochner":
                acc_b = acc_v
            elif nm == "learned_forman":
                acc_f = acc_v
            elif nm == "cochain_raw":
                acc_raw = acc_v
            elif nm == "forman_perm":
                acc_fp = acc_v
            else:
                acc_extra[nm] = acc_v
        m5_diff.append(acc_l - acc_b2)
        m5_diff_shared.append(acc_ls - acc_b2)
        m5_diff_bochner.append(acc_b - acc_b2)
        m5_diff_forman.append(acc_f - acc_b2)
        m5_diff_raw.append(acc_raw - acc_b2)
        m5_diff_fperm.append(acc_fp - acc_b2)
        for nm2, acc_v in acc_extra.items():
            m5_diff_extra.setdefault(nm2, []).append(acc_v - acc_b2)

        Fl = np.hstack([Fte, sf_cache["learned"]])
        for sec_name, Wl in loco_W.items():
            Zl = Fl @ Wl
            Zl -= Zl.max(1, keepdims=True)
            El = np.exp(Zl); Pl = El / El.sum(1, keepdims=True)
            acc_lc, _ = sa.acc_ll_rows(Pl, yt)
            loco_acc.setdefault(sec_name, []).append(acc_lc)

        sec = sector_of(xt_state)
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

        # per-task scores: mask the already-computed predictions
        tall = te_task[k]
        for t in np.unique(tall):
            tm = tall == t
            if tm.sum() < 50:
                continue
            ytt = yt[tm]
            tt = {
                "gated_markov_M3": sa.acc_ll_rows(Pm3[tm], ytt),
                "M4_softmax_ce": sa.acc_ll_rows(Pce[tm], ytt),
                "base_ce_valcal": sa.acc_ll_rows(Pb[tm], ytt),
                "M5_learned": None,
                "M5_learned_shared": None,
            }
            for nm_ in ("learned", "learned_shared"):
                Wv, Tv = W_m5[nm_]
                Fv = np.hstack([Fte[tm], sf_cache[nm_][tm]])
                Zv = Fv @ Wv / Tv
                Zv -= Zv.max(1, keepdims=True)
                Ev = np.exp(Zv); Pv = Ev / Ev.sum(1, keepdims=True)
                tt[f"M5_{nm_}"] = sa.acc_ll_rows(Pv, ytt)
            for nm_, sc in tt.items():
                task_rows_out.setdefault(t, {}).setdefault(
                    nm_, []).append(sc)
            d = task_paired.setdefault(
                t, {"learned_minus_base": [],
                    "shared_minus_base": []})
            d["learned_minus_base"].append(
                tt["M5_learned"][0] - tt["base_ce_valcal"][0])
            d["shared_minus_base"].append(
                tt["M5_learned_shared"][0]
                - tt["base_ce_valcal"][0])

        # gate/coherence on the stored sample
        gd = te_gate.get(k)
        if gd is not None and len(gd["ch"]) > 0:
            gp = model.gate_prob(gd["xL"], gd["xR"],
                                 gd["xLp"], gd["xRp"])
            gate_bce.append(float(np.mean(
                (gp - (gd["ch"] == 1).astype(float)) ** 2)))
            coh_js.append(float(np.mean(model.coherence(
                gd["xL"][:2000], gd["xR"][:2000]))))

    # aggregate per-task
    per_task_out = {}
    for t, models in task_rows_out.items():
        per_task_out[t] = {}
        for nm_, vals in models.items():
            per_task_out[t][nm_] = {
                "accuracy": gb.bootstrap_ci([v[0] for v in vals]),
                "log_loss": gb.bootstrap_ci([v[1] for v in vals]),
                "n_subjects": len(vals)}
        if t in task_paired:
            for dn, dv in task_paired[t].items():
                per_task_out[t][f"paired_diff_{dn}"] = \
                    gb.bootstrap_ci(dv)

    out = {
        "audit": "Q6_SHEAF_GAZEBASEVR_FULL",
        "status": "NUMERIC on full GazeBaseVR corpus -- NOT "
                  "physiological validation of Q6 or of sheaves",
        "spec": "research/vesica_spacetime_audit/52_q6_dynamic_binocular_sheaf.md",
        "issue": 1434,
        "phase": "B full-corpus (407 participants), streaming driver",
        "preprocessing": "same certified pipeline as PRs #1432/#1436; "
                         "per-subject streaming; train rows subsampled "
                         "per subject (CH_PER_SUBJ/REST_PER_SUBJ), test "
                         "change rows kept in full",
        "design": {
            "n_subjects": len(keys), "seed": seed,
            "unit": "unique participant (407; 85 have multiple "
                    "recording rounds pooled -- split is "
                    "participant-level, verified vs "
                    "participant_details.xlsx)",
            "train_subjects": len(train_keys),
            "test_subjects": len(test_keys),
            "ch_per_train_subject": CH_PER_SUBJ,
            "rest_per_train_subject": REST_PER_SUBJ,
            "gate_sample_per_test_subject": GATE_SAMPLE,
            "train_transitions_used": int(len(fit_idx)),
            "train_change_rows_pool": int(len(ch_idx)),
            "note": "baselines M1/M3 fitted on retained valid-prev "
                    "rows (corpus-scale approximation); all models "
                    "share identical rows/features/protocol",
        },
        "results": {
            "change_only": {
                "marginal_M1": gb.summarize_metric(
                    {"m": base_m["marginal"]})["m"],
                "gated_markov_M3": gb.summarize_metric(
                    {"m": base_m["gated_markov"]})["m"],
                "dynamic_sheaf_M4": {
                    "accuracy": gb.bootstrap_ci(m4["accuracy"]),
                    "log_loss": gb.bootstrap_ci(m4["log_loss"])},
                "M4_state_only_ablation": {
                    "accuracy": gb.bootstrap_ci(m4s["accuracy"]),
                    "log_loss": gb.bootstrap_ci(m4s["log_loss"]),
                    "note": "one-hot zone inputs, same architecture"},
                "M4_softmax_ce": {
                    "accuracy": gb.bootstrap_ci(m4ce["accuracy"]),
                    "log_loss": gb.bootstrap_ci(m4ce["log_loss"])},
                "M4_temperature_calibrated": {
                    "accuracy": gb.bootstrap_ci(m4t["accuracy"]),
                    "log_loss": gb.bootstrap_ci(m4t["log_loss"]),
                    "temperature": T_cal},
            },
            "sheaf_m5_control4": {
                "protocol": "identical split/features/rows; M5 = base "
                            "CE head + 2 sheaf-filtered disparity coords "
                            "at own state block; L_F = delta^T delta "
                            "for graph/spherical/learned/"
                            "learned_shared; restrictions+CE on "
                            "fit_rows only; temperature on val only",
                "base_ce_valcal": {
                    "accuracy": gb.bootstrap_ci(
                        [v[0] for v in m5_base.values()]),
                    "log_loss": gb.bootstrap_ci(
                        [v[1] for v in m5_base.values()])},
                "variants": {
                    nm: {"accuracy": gb.bootstrap_ci(m5_acc[nm]),
                         "log_loss": gb.bootstrap_ci(m5_ll[nm])}
                    for nm in m5_acc},
                "paired_diff_learned_minus_base":
                    gb.bootstrap_ci(m5_diff),
                "paired_diff_learned_shared_minus_base":
                    gb.bootstrap_ci(m5_diff_shared),
                "paired_diff_learned_bochner_minus_base":
                    gb.bootstrap_ci(m5_diff_bochner),
                "paired_diff_learned_forman_minus_base":
                    gb.bootstrap_ci(m5_diff_forman),
                "paired_diff_cochain_raw_minus_base":
                    gb.bootstrap_ci(m5_diff_raw),
                "paired_diff_forman_perm_minus_base":
                    gb.bootstrap_ci(m5_diff_fperm),
                "paired_diff_relational_variants": {
                    nm: gb.bootstrap_ci(dv)
                    for nm, dv in m5_diff_extra.items()},
                "frac_positive_subjects": {
                    "learned": float(np.mean(np.array(m5_diff) > 0)),
                    "learned_shared": float(
                        np.mean(np.array(m5_diff_shared) > 0)),
                    "learned_bochner": float(
                        np.mean(np.array(m5_diff_bochner) > 0)),
                    "learned_forman": float(
                        np.mean(np.array(m5_diff_forman) > 0)),
                    "cochain_raw": float(
                        np.mean(np.array(m5_diff_raw) > 0)),
                    "forman_perm": float(
                        np.mean(np.array(m5_diff_fperm) > 0))},
                "frac_positive_relational_variants": {
                    nm: float(np.mean(np.array(dv) > 0))
                    for nm, dv in m5_diff_extra.items()},
                "relational_variants_note": "field_* apply the same "
                    "128x128 filters to a dense per-state mean "
                    "cochain (fit_rows only) so off-diagonal blocks "
                    "matter; nbr_raw/graph_div are parameter-free "
                    "relational controls; learned_div accumulates "
                    "edge residuals A_e mu_u - B_e mu_v per state; "
                    "combo4/combo8 are capacity-matched bundles",
                "model_map": "M6_connection = learned_bochner "
                             "(Bochner part B of L_F = B + F); "
                             "M7_connection_plus_curvature = "
                             "learned (full L_F); learned_forman "
                             "isolates the Forman/curvature block",
                "loco_sector_ablation_learned": {
                    sec: gb.bootstrap_ci(v) for sec, v in
                    loco_acc.items()},
                "learned_tau": learned_tau,
                "paired_unit": "held-out subjects",
            },
            "sector_breakdown_change_only": {
                s: {m: (v[0] / v[1] if v[1] else None)
                    for m, v in d.items()}
                | {f"{m}_n": v[1] for m, v in d.items()}
                for s, d in sorted(sector_stats.items())},
            "coherence": {
                "mean_JS_paired": float(np.mean(coh_js))
                if coh_js else None},
            "gate": {
                "mean_squared_error_vs_change":
                    gb.bootstrap_ci(gate_bce) if gate_bce else None},
            "sheaf_energy": sheaf_energy(
                model.state_posterior(
                    xL[fit_idx[:512]], xR[fit_idx[:512]])),
            "sheaf_weitzenbock": wb,
            "per_task_change_only": per_task_out,
        },
        "confound": "same as 24-subject run: feature richness resolved "
                    "by M4_state_only_ablation; M5 uses true sheaf "
                    "Laplacian L_F = delta*_F delta_F",
        "limitations": [
            "NUMERIC on full corpus; NOT physiological validation",
            "train rows subsampled per subject for memory; test "
            "change rows complete",
            "baselines fitted on retained valid-prev rows "
            "(approximation vs #1432 full-transition fit)",
            "M5 learned restrictions are diagonal positive gains; "
            "non-orthogonal transports OPEN",
            "Weitzenbock decomposition NOT derived for this operator",
        ],
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["results"]["change_only"], indent=2))
    print(json.dumps(out["results"]["sheaf_m5_control4"], indent=2))
    print(f"wrote {out_path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", type=Path, required=True)
    ap.add_argument("--seed", type=int, default=gb.RNG_SEED)
    ap.add_argument("--out", type=Path, default=OUT_DEFAULT)
    ap.add_argument("--limit", type=int, default=None,
                    help="debug: use only first N subjects")
    args = ap.parse_args()
    run(args.zip, args.seed, args.out, limit=args.limit)


if __name__ == "__main__":
    main()
