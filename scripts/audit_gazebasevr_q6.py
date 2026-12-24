#!/usr/bin/env python3
"""GazeBaseVR x Q6 validation audit (issue #1424, blocks 3-4).

Tests whether the certified zone->T -> Q6 encoding carries real
predictive information about binocular state transitions on
GazeBaseVR (Lohr et al., Sci Data 2023), versus simple baselines.

Design (pre-registered, documented):

DATA
  - Reads CSV members DIRECTLY from the zip archive; nothing is
    extracted into the repository and no participant-level data
    is written to outputs.
  - Primary tasks: VRG, PUR, RAN -- the only tasks with a dot
    stimulus (xT,yT,zT present). VID/TEX have NaN stimulus
    channels, so the deviation-from-fixation semantics of the
    certified map is undefined there; they are reported as
    excluded, not silently dropped.
  - Subject subset: deterministic seeded choice of whole
    subject keys (all their recordings for the primary tasks,
    both sessions). Subject labels in outputs are sequential
    indices s000.. -- arbitrary, not participant IDs.

PREPROCESSING (every step documented)
  - Timestamps `n` kept in ms; transitions counted only between
    consecutive VALID samples with dt <= MAX_DT_MS (dropout
    bridging forbidden).
  - Validity mask: lx,ly,rx,ry and xT,yT,zT all finite.
    No interpolation across blinks/gaps.
  - Per-eye stimulus direction: stimulus dva (xT,yT, rel.
    cyclopean) + depth zT -> head-frame position p_s = zT*d;
    per-eye vector w_E = p_s - eye_pos_E (cl*,cr* in metres);
    stimulus dva per eye via the published forward equations.
  - Deviation per eye: h_E = lx - stimH_E, v_E = ly - stimV_E
    (dva -> radians). This is the GazeBaseVR analogue of the
    ball-model (h,v): angular deviation of gaze from the
    instantaneous fixation/target direction.
    LIMITATION (documented): gaze dva is eye-globe rotation,
    not ray direction; the kappa-angle offset is neglected --
    first-order approximation, flagged OPEN.

ENCODING (fixed certified baseline, NOT retuned)
  - zone_E = searchsorted(EDGES, |h_E|)*2 + (v_E >= 0),
    EDGES = certified zone edges (radians), zone in 0..7.
  - T element = zone's 3 bits (band_hi, band_lo, v_sign) -- the
    certified zone->T map (note 28, PR #1380/#1384).
  - Joint Q6 state s = t_L * 8 + t_R in 0..63, computed from
    PAIRED samples only (never from marginal products).

ANALYSIS
  - Occupancy: distinct joint states, entropies, MI I(T_L;T_R).
  - Transitions: empirical counts s_t -> s_{t+1}.
  - Prediction, next-state, participant-held-out split (seeded
    70/30 over subject keys; no subject in both sides):
      P0 persistence            predict s' = s
      P1 marginal-product       P(zL')P(zR') from train marginals
      P2 joint Markov(1)        P(s'|s), add-alpha=0.5
      P3 factored Markov        P(zL'|zL)*P(zR'|zR) -- the
                                channel-independent baseline
      P4 continuous persistence predict next gaze = current,
                                re-encode (uses continuous
                                features, not states)
      P5 continuous linear      x' = x_t + (x_t - x_{t-1}) per
        extrapolation           gaze channel, re-encode
  - Metrics: top-1 accuracy, log-loss, macro-F1; per-subject
    scores averaged, participant-bootstrap 95% CI.
  - Negative control: time-shuffled states within each test
    recording (joint Markov must collapse toward marginal).

Status labels: schema/encoding identities = EXACT_CERTIFICATE;
measured dataset results = NUMERIC; physiological interpretation
= OPEN. GazeBaseVR availability is NOT validation of Q6.

Usage:
  python3 scripts/audit_gazebasevr_q6.py --zip PATH \
      --out audits/GAZEBASEVR_Q6.json [--subjects 24] [--seed ...]
"""
import argparse
import io
import json
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
OUT_DEFAULT = REPO / "audits" / "GAZEBASEVR_Q6.json"

EDGES = np.array([0.17213258, 0.3258972, 0.5186336])  # certified
TASKS_PRIMARY = {"VRG", "PUR", "RAN"}
TASKS_ALL = {"VRG", "PUR", "VID", "TEX", "RAN"}
MAX_DT_MS = 24.0          # ~6 samples at 250 Hz
ALPHA = 0.5               # add-alpha smoothing for Markov
N_BOOT = 2000
RNG_SEED = 20261216

COL = {name: i for i, name in enumerate(
    ["n", "x", "y", "lx", "ly", "rx", "ry", "xT", "yT", "zT",
     "clx", "cly", "clz", "crx", "cry", "crz"])}


# ---------------- member parsing -------------------------------------
def parse_member(name):
    """data/S_<round><subject>_S<sess>_<tasknum>_<CODE>.csv"""
    base = name.rsplit("/", 1)[-1]
    if not (base.startswith("S_") and base.endswith(".csv")):
        return None
    parts = base[:-4].split("_")
    if len(parts) != 5 or parts[0] != "S":
        return None
    idpart, sess, _tnum, code = parts[1], parts[2], parts[3], parts[4]
    return {"idpart": idpart, "round": int(idpart[0]),
            "subject": int(idpart[1:]), "session": int(sess[1:]),
            "task": code}


def subject_key(p):
    return f"r{p['round']}s{p['subject']}"


def list_members(zf, tasks=TASKS_PRIMARY):
    out = []
    for info in zf.infolist():
        if not info.filename.endswith(".csv"):
            continue
        p = parse_member(info.filename)
        if p and p["task"] in tasks:
            out.append((info.filename, p))
    return out


# ---------------- geometry --------------------------------------------
def dva_to_dir(h_deg, v_deg):
    """(theta_H, theta_V) dva in degrees -> unit direction vector.

    Inverse of the published forward equations
    (Lohr et al. 2023, eqs. 1-2): gaze/globe direction with +Z
    forward, +X right, +Y up.
    """
    h = np.deg2rad(h_deg)
    v = np.deg2rad(v_deg)
    return np.stack([np.sin(h),
                     np.cos(h) * np.sin(v),
                     np.cos(h) * np.cos(v)], axis=-1)


def dir_to_dva(vec):
    """unit direction vector(s) -> (theta_H, theta_V) in degrees."""
    vec = np.asarray(vec, float)
    x, y, z = vec[..., 0], vec[..., 1], vec[..., 2]
    th = np.rad2deg(np.arctan2(x, np.sqrt(y * y + z * z)))
    tv = np.rad2deg(np.arctan2(y, z))
    return th, tv


def stimulus_dva_per_eye(d):
    """Per-eye stimulus (theta_H, theta_V) in dva.

    p_s = zT * d(xT,yT)  -- stimulus position in the head/camera
    frame (documented approximation: zT is depth, angles are rel.
    cyclopean eye). w_E = p_s - eye_pos_E; per-eye dva via the
    published forward equations.
    """
    xT, yT, zT = d[:, COL["xT"]], d[:, COL["yT"]], d[:, COL["zT"]]
    ds = dva_to_dir(xT, yT)                      # (N,3)
    ps = ds * zT[:, None]                        # head-frame pos
    out = {}
    for tag, ex, ey, ez in (("L", "clx", "cly", "clz"),
                            ("R", "crx", "cry", "crz")):
        eye = np.stack([d[:, COL[ex]], d[:, COL[ey]],
                        d[:, COL[ez]]], axis=1)
        w = ps - eye
        nrm = np.linalg.norm(w, axis=1)
        w = w / np.where(nrm[:, None] == 0, 1.0, nrm[:, None])
        out[tag] = dir_to_dva(w)
    return out


def eye_deviations(d):
    """Per-eye (h,v) angular deviation gaze-minus-stimulus, radians.

    h_E = lx - stimH_E ; v_E = ly - stimV_E   [dva -> rad]
    (documented approximation: gaze dva ~ gaze direction).
    """
    stim = stimulus_dva_per_eye(d)
    res = {}
    for tag, gx, gy in (("L", "lx", "ly"), ("R", "rx", "ry")):
        h = d[:, COL[gx]] - stim[tag][0]
        v = d[:, COL[gy]] - stim[tag][1]
        res[tag] = (np.deg2rad(h), np.deg2rad(v))
    return res, stim


# ---------------- encoding --------------------------------------------
def zone_index(h, v, edges=EDGES):
    """Certified zone->index: band(|h|)*2 + (v>=0), 0..7."""
    band = np.searchsorted(edges, np.abs(h))
    return band * 2 + (v >= 0).astype(int)


def gaze_zone_index(h_deg, v_deg, edges_deg):
    return zone_index(np.deg2rad(h_deg), np.deg2rad(v_deg),
                      np.deg2rad(edges_deg))


# ---------------- loading ----------------------------------------------
def load_recording(zf, member):
    with zf.open(member) as fh:
        return np.loadtxt(fh, delimiter=",", skiprows=1, ndmin=2)


def valid_mask(d, need_stimulus=True):
    cols = [COL["lx"], COL["ly"], COL["rx"], COL["ry"]]
    if need_stimulus:
        cols += [COL["xT"], COL["yT"], COL["zT"],
                 COL["clx"], COL["cly"], COL["clz"],
                 COL["crx"], COL["cry"], COL["crz"]]
    m = np.isfinite(d[:, cols]).all(axis=1)
    m &= np.isfinite(d[:, COL["n"]])
    return m


def recording_states(d):
    """Return per-sample joint Q6 state + features for valid rows.

    Returns dict with times (ms), state (0..63), per-eye zones,
    continuous deviations (hL,vL,hR,vR in radians) for the
    continuous baselines.
    """
    m = valid_mask(d)
    dv = d[m]
    dev, _stim = eye_deviations(dv)
    zL = zone_index(*dev["L"])
    zR = zone_index(*dev["R"])
    state = zL * 8 + zR
    return {
        "t": dv[:, COL["n"]],
        "state": state.astype(np.int64),
        "zL": zL.astype(np.int64),
        "zR": zR.astype(np.int64),
        "hL": dev["L"][0], "vL": dev["L"][1],
        "hR": dev["R"][0], "vR": dev["R"][1],
        "n_valid": int(m.sum()), "n_rows": int(d.shape[0]),
    }


def transitions(rec, max_dt_ms=MAX_DT_MS):
    """Consecutive valid pairs with dt <= max_dt_ms."""
    t, s = rec["t"], rec["state"]
    dt = np.diff(t)
    ok = (dt > 0) & (dt <= max_dt_ms)
    idx = np.nonzero(ok)[0]
    return {
        "s": s[idx], "sp": s[idx + 1],
        "zL": rec["zL"][idx], "zLp": rec["zL"][idx + 1],
        "zR": rec["zR"][idx], "zRp": rec["zR"][idx + 1],
        "feat_cur": np.stack([rec["hL"][idx], rec["vL"][idx],
                              rec["hR"][idx], rec["vR"][idx]],
                             axis=1),
        "feat_nxt": np.stack([rec["hL"][idx + 1],
                              rec["vL"][idx + 1],
                              rec["hR"][idx + 1],
                              rec["vR"][idx + 1]], axis=1),
        "dt": dt[ok],
    }


# ---------------- predictors ------------------------------------------
def fit_marginal_product(next_states):
    """P(zL') * P(zR') per-channel marginals of NEXT states."""
    zl = next_states // 8
    zr = next_states % 8
    pl = np.bincount(zl, minlength=8) + ALPHA
    pr = np.bincount(zr, minlength=8) + ALPHA
    pl /= pl.sum()
    pr /= pr.sum()
    joint = np.outer(pl, pr).reshape(-1)      # index zL*8+zR
    return joint / joint.sum()


def fit_joint_markov(train_s, train_sp, alpha=ALPHA):
    """P(s'|s) add-alpha over 64 states."""
    M = np.full((64, 64), alpha)
    np.add.at(M, (train_s, train_sp), 1.0)
    M /= M.sum(axis=1, keepdims=True)
    return M


def fit_factored_markov(train, alpha=ALPHA):
    """P(zL'|zL) * P(zR'|zR): channel-independent dynamics."""
    ML = np.full((8, 8), alpha)
    MR = np.full((8, 8), alpha)
    np.add.at(ML, (train["zL"], train["zLp"]), 1.0)
    np.add.at(MR, (train["zR"], train["zRp"]), 1.0)
    ML /= ML.sum(axis=1, keepdims=True)
    MR /= MR.sum(axis=1, keepdims=True)
    return ML, MR


def factored_logprob(ML, MR, s, sp):
    zl, zr = s // 8, s % 8
    zlp, zrp = sp // 8, sp % 8
    return np.log(ML[zl, zlp]) + np.log(MR[zr, zrp])


def continuous_predict(feat_cur, feat_prev, mode):
    """Predict next (hL,vL,hR,vR); encode via certified zone map.

    mode 'persist': next = current.
    mode 'linear':  next = cur + (cur - prev) per channel.
    feat columns are radians; EDGES are radians.
    """
    if mode == "persist":
        nxt = feat_cur
    else:
        nxt = feat_cur + (feat_cur - feat_prev)
    zL = zone_index(nxt[:, 0], nxt[:, 1])
    zR = zone_index(nxt[:, 2], nxt[:, 3])
    return (zL * 8 + zR).astype(np.int64)


# ---------------- metrics ----------------------------------------------
def score_rows(probs_rows, y):
    """probs_rows: (N,64) predicted distributions.
    Returns (accuracy, log_loss)."""
    p = np.clip(probs_rows[np.arange(len(y)), y], 1e-12, 1.0)
    ll = -float(np.mean(np.log(p)))
    acc = float(np.mean(probs_rows.argmax(axis=1) == y))
    return acc, ll


def macro_f1(pred, y, n_classes=64):
    f1s = []
    for c in range(n_classes):
        tp = int(np.sum((pred == c) & (y == c)))
        fp = int(np.sum((pred == c) & (y != c)))
        fn = int(np.sum((pred != c) & (y == c)))
        if tp + fp + fn == 0:
            continue
        prec = tp / (tp + fp) if tp + fp else 0.0
        rec = tp / (tp + fn) if tp + fn else 0.0
        f1s.append(2 * prec * rec / (prec + rec)
                   if prec + rec else 0.0)
    return float(np.mean(f1s)) if f1s else 0.0


def eval_predictors(train_pack, test_packs):
    """Train on pooled train transitions; evaluate per test subject.

    train_pack/test_packs: dicts with concatenated transition arrays
    plus per-subject grouping already applied by caller.
    """
    tr = train_pack
    pm = fit_marginal_product(tr["state_sp"])
    jm = fit_joint_markov(tr["state"], tr["state_sp"])
    ML, MR = fit_factored_markov(tr)
    # change-gated joint Markov: P(s'|s, s'!=s) -- answers "given a
    # change occurs, which state comes next" without self-loop mass
    tr_chg = tr["state"] != tr["state_sp"]
    jm_gated = fit_joint_markov(tr["state"][tr_chg],
                                tr["state_sp"][tr_chg])
    # uniform fallback for unseen current states in factored model
    results = {k: [] for k in
               ["persist", "marginal", "joint_markov",
                "factored_markov", "cont_persist", "cont_linear"]}
    chg = {k: [] for k in list(results) +
           ["joint_markov_gated"]}
    f1s = {"joint_markov": [], "factored_markov": []}
    for subj in test_packs:
        pk = test_packs[subj]
        s, sp = pk["state"], pk["state_sp"]
        mask = sp != s                     # change-only subset
        has_chg = bool(mask.sum() > 0)
        # P0 persistence
        pred_persist = s
        acc_p = float(np.mean(pred_persist == sp))
        # marginal product: prob of true next state
        ll_marg = -np.mean(np.log(np.clip(pm[sp], 1e-12, 1)))
        acc_marg = float(np.mean(pm.argmax() == sp))
        # joint markov
        rows = jm[s]
        acc_jm, ll_jm = score_rows(rows, sp)
        pred_jm = rows.argmax(axis=1)
        # factored markov: joint prob P(zL'|zL)*P(zR'|zR)
        zl = s // 8
        zr = s % 8
        PL = ML[zl]                      # (N,8) P(zL'|zL)
        PR = MR[zr]
        joint = (PL[:, :, None] * PR[:, None, :]
                 ).reshape(len(s), 64)
        acc_fm, ll_fm = score_rows(joint, sp)
        pred_fm = joint.argmax(axis=1)
        if has_chg:
            acc_jm_chg, ll_jm_chg = score_rows(rows[mask],
                                                  sp[mask])
            acc_fm_chg, ll_fm_chg = score_rows(joint[mask],
                                                  sp[mask])
        else:
            ll_jm_chg = acc_jm_chg = ll_fm_chg = acc_fm_chg = np.nan
        # continuous baselines need previous features
        fp = pk.get("feat_prev")
        if fp is not None and not np.isnan(fp).all():
            use = ~np.isnan(fp).any(axis=1)
            pred_cp = continuous_predict(
                pk["feat_cur"][use], pk["feat_cur"][use], "persist")
            pred_cl = continuous_predict(
                pk["feat_cur"][use], fp[use], "linear")
            acc_cp = float(np.mean(pred_cp == sp[use]))
            acc_cl = float(np.mean(pred_cl == sp[use]))
            chg_mask = mask[use]
            if chg_mask.sum() > 0:
                acc_cp_chg = float(np.mean(pred_cp[chg_mask]
                                           == sp[use][chg_mask]))
                acc_cl_chg = float(np.mean(pred_cl[chg_mask]
                                           == sp[use][chg_mask]))
            else:
                acc_cp_chg = acc_cl_chg = np.nan
        else:
            acc_cp = acc_cl = acc_cp_chg = acc_cl_chg = float("nan")
        results["persist"].append(acc_p)
        results["marginal"].append((acc_marg, ll_marg))
        results["joint_markov"].append((acc_jm, ll_jm))
        results["factored_markov"].append((acc_fm, ll_fm))
        results["cont_persist"].append(acc_cp)
        results["cont_linear"].append(acc_cl)
        # change-only metrics (skipped for subjects with no
        # state changes -- bootstrap runs over subjects that have)
        if has_chg:
            # gated: P(s'|s, change) evaluated on change subset
            rows_g = jm_gated[s[mask]]
            acc_g, ll_g = score_rows(rows_g, sp[mask])
            chg["persist"].append(
                float(np.mean(pred_persist[mask] == sp[mask])))
            chg["marginal"].append((
                float(np.mean(pm.argmax() == sp[mask])),
                float(-np.mean(np.log(np.clip(
                    pm[sp[mask]], 1e-12, 1))))))
            chg["joint_markov"].append((
                float(acc_jm_chg), float(ll_jm_chg)))
            chg["joint_markov_gated"].append((float(acc_g),
                                              float(ll_g)))
            chg["factored_markov"].append((
                float(acc_fm_chg), float(ll_fm_chg)))
            if not np.isnan(acc_cp_chg):
                um = mask[use]
                chg["cont_persist"].append(float(np.mean(
                    pred_cp[um] == sp[use][um])))
                chg["cont_linear"].append(float(np.mean(
                    pred_cl[um] == sp[use][um])))
        f1s["joint_markov"].append(macro_f1(pred_jm, sp))
        f1s["factored_markov"].append(macro_f1(pred_fm, sp))
    return results, chg, f1s


# ---------------- driver ------------------------------------------------
def select_subjects(members, n_subjects, seed):
    keys = sorted({subject_key(p) for _n, p in members})
    rng = np.random.default_rng(seed)
    if n_subjects >= len(keys):
        chosen = keys
    else:
        idx = rng.choice(len(keys), size=n_subjects,
                         replace=False)
        chosen = sorted(keys[i] for i in idx)
    return chosen


def subject_split(keys, frac_test=0.3, seed=RNG_SEED):
    rng = np.random.default_rng(seed)
    keys = sorted(keys)
    idx = rng.permutation(len(keys))
    n_test = max(1, int(round(len(keys) * frac_test)))
    test = sorted(keys[i] for i in idx[:n_test])
    train = sorted(keys[i] for i in idx[n_test:])
    return train, test


def pack_transitions(rec_list):
    """Concatenate transitions; keep feat_prev for linear baseline."""
    out = {"state": [], "state_sp": [], "zL": [], "zLp": [],
           "zR": [], "zRp": [], "feat_cur": [], "feat_nxt": [],
           "feat_prev": []}
    for rec in rec_list:
        tr = transitions(rec)
        out["state"].append(tr["s"])
        out["state_sp"].append(tr["sp"])
        out["zL"].append(tr["zL"])
        out["zLp"].append(tr["zLp"])
        out["zR"].append(tr["zR"])
        out["zRp"].append(tr["zRp"])
        out["feat_cur"].append(tr["feat_cur"])
        out["feat_nxt"].append(tr["feat_nxt"])
        out["feat_prev"].append(
            prev_features(rec, tr))
    return {k: np.concatenate(v) if v else np.array([])
            for k, v in out.items()}


def prev_features(rec, tr):
    """Feature vector of the sample BEFORE each transition's cur.

    transitions() uses index pairs (i, i+1) into the VALID arrays;
    we recompute the same index set here to fetch i-1 features.
    """
    t, s = rec["t"], rec["state"]
    dt = np.diff(t)
    ok = np.nonzero((dt > 0) & (dt <= MAX_DT_MS))[0]
    prev_idx = ok - 1
    valid_prev = prev_idx >= 0
    out = np.full((len(ok), 4), np.nan)
    cols = [rec["hL"], rec["vL"], rec["hR"], rec["vR"]]
    for j, c in enumerate(cols):
        out[valid_prev, j] = c[prev_idx[valid_prev]]
    return out


def entropy(counts):
    p = counts[counts > 0] / counts.sum()
    return float(-np.sum(p * np.log2(p)))


def occupancy_stats(all_states):
    zl = all_states // 8
    zr = all_states % 8
    joint_counts = np.bincount(all_states, minlength=64)
    pl = np.bincount(zl, minlength=8)
    pr = np.bincount(zr, minlength=8)
    Hj = entropy(joint_counts)
    Hl = entropy(pl)
    Hr = entropy(pr)
    # MI via joint entropy of (zL,zR) pair = same as joint state
    mi = Hl + Hr - Hj
    return {
        "n_samples": int(len(all_states)),
        "occupied_states": int(np.count_nonzero(joint_counts)),
        "of": 64,
        "H_joint_bits": Hj, "H_L_bits": Hl, "H_R_bits": Hr,
        "MI_LR_bits": float(mi),
        "top_states": joint_counts.argsort()[::-1][:10].tolist(),
    }


def bootstrap_ci(values, n_boot=N_BOOT, seed=RNG_SEED):
    v = np.asarray(values, float)
    v = v[~np.isnan(v)]
    if len(v) == 0:
        return {"mean": None, "ci95": [None, None]}
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(v), size=(n_boot, len(v)))
    means = v[idx].mean(axis=1)
    return {"mean": float(v.mean()),
            "ci95": [float(np.percentile(means, 2.5)),
                     float(np.percentile(means, 97.5))],
            "n": int(len(v))}


def summarize_metric(dict_lists):
    """dict_lists: name -> list of per-subject values (scalar or
    (acc,ll) tuple)."""
    out = {}
    for name, vals in dict_lists.items():
        vals = [v for v in vals if v is not None]
        if vals and isinstance(vals[0], (tuple, list)):
            accs = [v[0] for v in vals]
            lls = [v[1] for v in vals]
            out[name] = {"accuracy": bootstrap_ci(accs),
                         "log_loss": bootstrap_ci(lls)}
        else:
            out[name] = {"accuracy": bootstrap_ci(
                [float(v) for v in vals])}
    return out


def run(zip_path, n_subjects, seed, out_path):
    zf = zipfile.ZipFile(zip_path)
    members = list_members(zf)
    members_by_task = Counter(p["task"] for _n, p in members)
    chosen = select_subjects(members, n_subjects, seed)
    chosen_set = set(chosen)
    sel = [(n, p) for n, p in members
           if subject_key(p) in chosen_set]

    # load recordings
    recs = {}   # subj -> list of rec dicts (with task tag)
    skipped = Counter()
    for name, p in sel:
        key = subject_key(p)
        try:
            d = load_recording(zf, name)
        except Exception:
            skipped["load_error"] += 1
            continue
        if d.ndim != 2 or d.shape[1] < 16 or d.shape[0] < 100:
            skipped["too_short_or_bad"] += 1
            continue
        rec = recording_states(d)
        rec["task"] = p["task"]
        rec["member"] = name.split("/")[-1]
        recs.setdefault(key, []).append(rec)

    # transitions per subject
    subj_trans = {}
    for key, rl in recs.items():
        parts = [pack_transitions_single(r) for r in rl]
        subj_trans[key] = merge_packs(parts)

    train_keys, test_keys = subject_split(
        list(subj_trans.keys()), seed=seed)

    def pool(keys):
        packs = [subj_trans[k] for k in keys]
        return merge_packs(packs)

    train_pack = pool(train_keys)
    test_packs = {k: subj_trans[k] for k in test_keys}

    metrics, chg_metrics, f1s = eval_predictors(
        train_pack, test_packs)
    summary = summarize_metric(metrics)
    summary_change = summarize_metric(chg_metrics)
    for k in ("joint_markov", "factored_markov"):
        summary[k]["macro_f1"] = bootstrap_ci(f1s[k])

    # negative control: shuffle next-state within each test subject
    jm = fit_joint_markov(train_pack["state"],
                          train_pack["state_sp"])
    pm = fit_marginal_product(train_pack["state_sp"])
    ctl = {"joint_markov_shuffled": [], "marginal_shuffled": []}
    rng = np.random.default_rng(seed + 7)
    for k, pk in test_packs.items():
        sp = pk["state_sp"].copy()
        rng.shuffle(sp)
        rows = jm[pk["state"]]
        acc, _ll = score_rows(rows, sp)
        ctl["joint_markov_shuffled"].append(acc)
        ctl["marginal_shuffled"].append(
            float(np.mean(pm.argmax() == sp)))
    summary["negative_control"] = {
        "joint_markov_time_shuffled": bootstrap_ci(
            ctl["joint_markov_shuffled"]),
        "marginal_time_shuffled": bootstrap_ci(
            ctl["marginal_shuffled"]),
        "note": "shuffling s' within recordings destroys temporal "
                "pairing; joint Markov should fall toward the "
                "marginal-product level"}

    # occupancy per task (pooled test+train states)
    all_states = np.concatenate(
        [pk["state_sp"] for pk in subj_trans.values()])
    occ = occupancy_stats(all_states)

    # per-task breakdown of joint-state occupancy on transitions
    per_task = {}
    for task in TASKS_PRIMARY:
        sts = []
        for k, rl in recs.items():
            for r in rl:
                if r["task"] == task:
                    tr = transitions(r)
                    sts.append(tr["sp"])
        if sts:
            st = np.concatenate(sts)
            per_task[task] = occupancy_stats(st)

    out = {
        "audit": "GAZEBASEVR_Q6",
        "provenance": {
            "dataset": "GazeBaseVR",
            "paper_doi": "10.1038/s41597-023-02075-5",
            "figshare_doi": "10.6084/m9.figshare.21308391",
            "archive": str(zip_path),
        },
        "design": {
            "members_by_task": dict(members_by_task),
            "subjects_selected": len(chosen),
            "recordings_loaded": sum(len(v)
                                     for v in recs.values()),
            "skipped": dict(skipped),
            "tasks_primary": sorted(TASKS_PRIMARY),
            "tasks_excluded": {
                "VID": "no stimulus channel (xT,yT NaN) -> "
                       "deviation-from-fixation undefined",
                "TEX": "no stimulus channel (xT,yT NaN) -> "
                       "deviation-from-fixation undefined"},
            "zone_edges_rad": EDGES.tolist(),
            "edges_status": "certified zone->T map applied UNCHANGED "
                            "to per-eye deviation-from-stimulus; "
                            "units converted dva->rad",
            "max_dt_ms": MAX_DT_MS,
            "alpha": ALPHA,
            "seed": seed,
            "train_subjects": len(train_keys),
            "test_subjects": len(test_keys),
        },
        "limitations": [
            "gaze dva is eye-globe rotation, not ray direction; "
            "kappa-angle neglected (first-order approx, OPEN)",
            "stimulus position reconstructed as zT*d(xT,yT) rel. "
            "cyclopean eye; per-eye parallax via cl*/cr* positions",
            "zone edges certified for ball-trajectory |h| "
            "distribution; transfer to gaze deviations is an "
            "assumption (CONDITIONAL)",
            "subject subset is a seeded sample, not the full "
            "corpus; results are NUMERIC on this ensemble",
        ],
        "occupancy": occ,
        "occupancy_by_task": per_task,
        "prediction": summary,
        "prediction_change_only": {
            "note": "metrics restricted to transitions with "
                    "s' != s; persistence is identically 0 here "
                    "by construction -- this is where predictive "
                    "content beyond staying still is measured",
            "predictors": summary_change},
        "status": {
            "schema_encoding": "EXACT_CERTIFICATE",
            "dataset_results": "NUMERIC",
            "physiological_interpretation": "OPEN",
            "note": "GazeBaseVR availability is not validation of "
                    "Q6; claims limited to aggregate metrics above",
        },
    }
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(out, indent=2))
    return out


def pack_transitions_single(rec):
    return pack_transitions([rec])


def merge_packs(packs):
    keys = packs[0].keys()
    return {k: np.concatenate([p[k] for p in packs])
            for k in keys}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    ap.add_argument("--out", default=str(OUT_DEFAULT))
    ap.add_argument("--subjects", type=int, default=24)
    ap.add_argument("--seed", type=int, default=RNG_SEED)
    args = ap.parse_args()
    out = run(str(Path(args.zip).expanduser()), args.subjects,
              args.seed, args.out)
    print(json.dumps({"out": args.out,
                      "subjects": out["design"]["subjects_selected"],
                      "recordings":
                          out["design"]["recordings_loaded"],
                      "occupied": out["occupancy"]["occupied_states"],
                      "joint_markov_acc":
                          out["prediction"]["joint_markov"]
                          ["accuracy"]["mean"],
                      "persist_acc":
                          out["prediction"]["persist"]
                          ["accuracy"]["mean"]}, indent=2))


if __name__ == "__main__":
    sys.exit(main())
