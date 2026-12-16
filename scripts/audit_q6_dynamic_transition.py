#!/usr/bin/env python3
"""Q6 dynamic audit: extended state (q_t, Delta q_t).

Independent follow-up to #1395 (threshold placement).
Keeps EVERYTHING fixed: certified zone edges, pinhole
geometry, B0-B4 dynamics, 64-state alphabet
q_t = (zL,zR) in T x T, z in {0..7} = F_2^3 vector
(band_hi, band_lo, v_sign) per the certified zone->T
map (note 28 / PR#1384).

Delta q_t = (dL_t, dR_t) with d_e = z_e[t] XOR z_e[t+1]
-- the canonical F_2^3 difference: d_e = 0 iff the eye's
zone is unchanged; the 8 symbols per eye are exactly the
cube vertices, so (dL,dR) lives in the SAME T x T = 64
alphabet and inherits the SAME sector decomposition
1 + 7 + 7 + 49 (reference / left-only / right-only /
mixed 7x7). IMPORTANT DISTINCTION: this is an exact
PARTITION of the 64 change-events into four classes --
NOT the orthogonal ANOVA decomposition
R^64 = V0 (+) VL (+) VR (+) VM, which would require the
projectors J(x)J, Q(x)J, J(x)Q, Q(x)Q. "7_L/7_R empty"
below means no observed EVENT falls in those classes; it
does NOT assert the ANOVA components VL, VR vanish --
that requires projecting data, done in the follow-up
audit (see PR notes).

Bijection note: z[t+1] = z[t] XOR d[t], so
(q_t, d_t) <-> (q_t, q_{t+1}); the extended state IS an
ordered pair of consecutive configurations, which
ALLOWS building a second-order predictor
P(q_{t+2} | q_t, q_{t+1}). This does NOT by itself prove
the process is second-order Markov: the Markov order
would have to be tested by comparing conditional
distributions across different history lengths (not
done here -- flagged as OPEN).

Trajectory ensemble {A,B,Am,Bm} identical to #1395
(deterministic sim -> robustness via trajectory
diversity, no seeds). Certified edges ONLY -- no golden
thresholds, no a-posteriori dynamics changes.

FIVE TESTS (per work order):
 T1 coverage: distinct q, distinct d, distinct (q,d)
    extended states, unique q->q' transitions
 T2 decomposition: sector distribution of d_t and
    entropy split (between-sector vs within-sector)
 T3 coupling: within M49 (both eyes changed), is
    (dL,dR) non-reconstructible from the marginals?
    MI(dL;dR | M49) + sector->sector transition table
 T4 prediction: q_{t+2} from (q_t,d_t) [extended,
    second-order] vs q_{t+1} [first-order Markov] vs
    persistence / majority / random; leave-one-out over
    all 12 ordered pairs; C1 uncovered handling with
    explicit backoff accounting
 T5 generalization: per-pair results incl. mirrors

Central quantity (operationalized): the literal
I(Delta q_{t+1}; M49 | M1,ML,MR) degenerates because
the four sectors PARTITION the change-alphabet (given
three, the fourth is determined). We report the
non-degenerate battery instead:
   I(d'; d), I(d'; q'), I(d'; sec(d)), I(d'; sec(q')),
   I(d'; (q,d))  [extended-state ceiling],
   I(d'; 1[sec(d)=49]),
   I(dL';dR' | M49)   [coupling inside the mixed sector]
and flag the degeneracy explicitly in the JSON.

PRECISION CORRECTIONS (post-review):
 - the 1+7+7+49 classification of d-events is an exact
   PARTITION of the 64 change-events, NOT the orthogonal
   ANOVA decomposition R^64 = V0(+)VL(+)VR(+)VM (needs
   projectors JxJ, QxJ, JxQ, QxQ). Empty 7_L/7_R classes
   do not prove VL,VR vanish -- projecting data is the
   follow-up audit's job.
 - the bijection permits a second-order predictor but
   does NOT prove the process is second-order Markov;
   Markov order needs conditional-distribution
   comparison across history lengths (OPEN).

Output: audits/Q6_DYNAMIC_TRANSITION.json
"""
import json
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "Q6_DYNAMIC_TRANSITION.json"
res = {}

# ---------- physics: same B0-B4 model as #1387/#1390 -------
m, R, g = 0.057, 0.033, 9.81
rho, Cd, Cl = 1.225, 0.5, 0.25
A_ = np.pi * R**2
k_drag = 0.5 * rho * Cd * A_
S_mag = 0.5 * rho * Cl * A_ * R**2
B, Z_EYE = 0.065, 1.6

def deriv(s, om, stage):
    x, y, z, vx, vy, vz = s
    v = np.array([vx, vy, vz]); sp = np.linalg.norm(v)
    acc = np.array([0.0, 0.0, -g])
    if stage >= 1 and sp > 1e-12:
        acc += -(k_drag/m) * sp * v
    if stage >= 2 and np.linalg.norm(om) > 1e-12 and sp > 1e-12:
        acc += (S_mag/m) * np.cross(om, v)
    return np.array([vx, vy, vz, *acc])

def simulate(y0, v0, om0, T, dt=0.002, stage=4,
             spin_decay=None):
    n = int(T/dt); tr = np.zeros((n + 1, 6))
    tr[0] = np.concatenate([y0, v0]); om = np.array(om0, float)
    for i in range(n):
        s = tr[i]
        k1 = deriv(s, om, stage)
        k2 = deriv(s + .5*dt*k1, om, stage)
        k3 = deriv(s + .5*dt*k2, om, stage)
        k4 = deriv(s + dt*k3, om, stage)
        tr[i+1] = s + dt*(k1+2*k2+2*k3+k4)/6
        if spin_decay:
            om *= np.exp(-spin_decay*dt)
    return tr

# ---------- trajectory ensemble (identical to #1395) -------
TRAJ = {
 "A":  simulate([0,0,1.0],  [20,0,10],    [0,0,30],   3.0,
                stage=4, spin_decay=0.5),
 "B":  simulate([0,0,0.8],  [15,-2,8],    [10,0,25],  3.5,
                stage=4, spin_decay=0.4),
 "Am": simulate([0,0,-1.0], [20,0,-10],   [0,0,-30],  3.0,
                stage=4, spin_decay=0.5),
 "Bm": simulate([0,0,-0.8], [15,2,-8],    [-10,0,-25],3.5,
                stage=4, spin_decay=0.4),
}
TRAJ_NAMES = list(TRAJ)

# ---------- certified zone map (unchanged) ------------------
EDGES = np.array([0.17213258, 0.3258972, 0.5186336])
B_, ZE = B, Z_EYE

def encode(traj):
    """traj -> (q, d, zL, zR): q=zL*8+zR state,
    d=dL*8+dR F_2^3 change pair."""
    n = len(traj)
    zL = np.zeros(n, int); zR = np.zeros(n, int)
    for i, s in enumerate(traj):
        x, y, z = s[:3]
        for k, se in enumerate((-1, +1)):
            h = np.arctan2(y - se*B_/2, x)
            v = np.arctan2(z - ZE, x)
            zz = int(np.searchsorted(EDGES, abs(h))*2
                     + (v >= 0))
            if k == 0: zL[i] = zz
            else:      zR[i] = zz
    q = zL*8 + zR
    dL = zL[:-1] ^ zL[1:]
    dR = zR[:-1] ^ zR[1:]
    d = dL*8 + dR
    return q, d, zL, zR

# ---------- sector helpers ----------------------------------
def sec_q(q):
    """static config sector: 1 / 7L / 7R / 49 (z==0 is the
    F_2^3 identity = 'central' role, matching note 28)."""
    zL, zR = q//8, q % 8
    return np.where((zL > 0) & (zR > 0), 3,
           np.where(zL > 0, 1, np.where(zR > 0, 2, 0)))
# codes: 0->'1', 1->'7L', 2->'7R', 3->'49'
SEC_NAMES = ["1", "7L", "7R", "49"]

def sec_d(d):
    """change sector: 1=(0,0) stay/stay, 7L/7R=one eye's
    F_2^3 label changed, 49=both changed (the 7x7 mixed
    modes). Same 1+7+7+49 shape on the change alphabet."""
    dL, dR = d//8, d % 8
    return np.where((dL > 0) & (dR > 0), 3,
           np.where(dL > 0, 1, np.where(dR > 0, 2, 0)))

def mi(xs, ys, kx=None, ky=None):
    """empirical MI in bits; xs,ys integer arrays."""
    if kx is None: kx = int(max(xs.max(), ys.max()))+1 \
        if len(xs) else 1
    if ky is None: ky = kx
    C = np.zeros((kx, ky))
    for a, b in zip(xs, ys):
        if 0 <= a < kx and 0 <= b < ky:
            C[a, b] += 1
    C /= C.sum()
    px = C.sum(1, keepdims=True); py = C.sum(0, keepdims=True)
    nz = C > 0
    return float(np.sum(C[nz] * np.log2(
        C[nz] / (px @ py)[nz])))

def entropy(x, k=None):
    if k is None: k = int(x.max())+1 if len(x) else 1
    p = np.bincount(x, minlength=k)/len(x)
    p = p[p > 0]
    return float(-np.sum(p*np.log2(p)))

# ---------- encode all trajectories -------------------------
ENC = {k: encode(TRAJ[k]) for k in TRAJ_NAMES}
Q = {k: ENC[k][0] for k in TRAJ_NAMES}
D = {k: ENC[k][1] for k in TRAJ_NAMES}

res["design"] = {
 "fixed": "certified zone edges, pinhole, B0-B4, "
          "64-state alphabet -- IDENTICAL to #1390/#1395",
 "delta_q": "d_e = z_e[t] XOR z_e[t+1] in F_2^3 "
            "(zone->T map, note 28): d_e=0 iff unchanged; "
            "(dL,dR) lives in the same T x T alphabet "
            "with sectors 1+7+7+49",
 "bijection": "z[t+1]=z[t] XOR d[t] -> (q_t,d_t) == "
              "(q_t,q_{t+1}); extended state = ordered "
              "pair of consecutive configurations; "
              "permits second-order predictor "
              "P(q''|q,q') -- does NOT prove the process "
              "is 2nd-order Markov",
 "ensemble": "{A,B,Am,Bm}, 12 ordered pairs, "
             "deterministic -> no seeds",
 "literal_MI_caveat": "I(Delta q'; M49 | M1,ML,MR) "
   "degenerates: the 4 change-sectors PARTITION the "
   "alphabet, so conditioning on 3 determines the 4th. "
   "Reported instead: full conditional-MI battery + "
   "I(d';1[sec49]) + coupling MI inside M49",
 "precision_corrections": "event classification is a "
   "PARTITION, not the ANOVA orthogonal decomposition; "
   "bijection permits 2nd-order predictor but does not "
   "prove 2nd-order Markov property",
}

# ---------- T1+T2+T3 per trajectory --------------------------
res["T1_coverage"] = {}
res["T2_decomposition"] = {}
res["T3_coupling"] = {}
for k in TRAJ_NAMES:
    q, d = Q[k], D[k]
    sd = sec_d(d)
    # T1
    res["T1_coverage"][k] = {
     "len": int(len(q)),
     "distinct_q": int(len(np.unique(q))),
     "distinct_d": int(len(np.unique(d))),
     "distinct_extended_qd": int(len(np.unique(
         q[:-1]*64 + d))),
     "unique_q_transitions": int(len(np.unique(
         list(zip(q[:-1], q[1:]))))),
     "d_nonzero_frac": float(np.mean(d != 0)),
    }
    # T2: sector distribution + entropy split
    cnt = np.bincount(sd, minlength=4)/len(sd)
    H_tot = entropy(sd, 4)
    H_within = 0.0
    for s in range(4):
        mask = sd == s
        if mask.any():
            H_within += cnt[s]*entropy(d[mask], 64)
    res["T2_decomposition"][k] = {
     "sector_frac": {SEC_NAMES[s]: float(cnt[s])
                     for s in range(4)},
     "H_sector_bits": H_tot,
     "H_d_given_sector_bits": float(H_within),
     "H_sector_plus_within_check": float(
         H_tot + H_within),
    }
    # T3: coupling inside M49 + sector->sector table
    m49 = sd == 3
    n49 = int(m49.sum())
    entry = {"n_M49_steps": n49,
             "M49_frac": float(m49.mean())}
    if n49 >= 2:
        dL = d[m49]//8; dR = d[m49] % 8
        entry["MI_dL_dR_given_M49_bits"] = mi(dL, dR, 8, 8)
        # independence check: joint vs product marginals
        C = np.zeros((8, 8))
        for a, b in zip(dL, dR): C[a, b] += 1
        C /= C.sum()
        px = C.sum(1); py = C.sum(0)
        # chi2-like dependence measure (normalized MI is
        # already reported; add max |joint-product|)
        entry["max_abs_joint_minus_product"] = float(
            np.abs(C - np.outer(px, py)).max())
    # sector -> next-sector transition counts
    nxt = np.roll(sd, -1); nxt[-1] = -1
    tab = np.zeros((4, 4), int)
    for a, b in zip(sd[:-1], nxt[:-1]):
        tab[a, b] += 1
    entry["sector_transition_counts"] = tab.tolist()
    res["T3_coupling"][k] = entry

# ---------- conditional-MI battery (pooled + per traj) -----
def battery(q, d):
    """d has len n-1 (transitions). Pairs (d[k],d[k+1])
    for k=0..n-2 -> len n-1... actually len(d)-1."""
    dn = d[1:]                      # d_{t+1}
    dc = d[:-1]                     # d_t
    qc = q[1:-1]                    # q_{t+1}: state at start
                                   # of the predicted
                                   # transition
    ext = q[:-2]*64 + d[:-1]        # (q_t, d_t) == (q_t,q_{t+1})
    sdc = sec_d(dc); sqc = sec_q(qc)
    is49 = (sdc == 3).astype(int)
    return {
     "I_dnext_dcur_bits": mi(dn, dc, 64, 64),
     "I_dnext_qcur_bits": mi(dn, qc, 64, 64),
     "I_dnext_secDcur_bits": mi(dn, sdc, 64, 4),
     "I_dnext_secQcur_bits": mi(dn, sqc, 64, 4),
     "I_dnext_extQD_bits": mi(dn, ext, 64, 4096),
     "I_dnext_is49cur_bits": mi(dn, is49, 64, 2),
     "n_pairs": int(len(dn)),
    }

res["MI_battery"] = {"pooled": None, "per_traj": {}}
# pooled: concatenate all (x,y) observations
allpairs = {kk: [] for kk in
            ("dn","dc","qc","ext","sdc","sqc","is49")}
for k in TRAJ_NAMES:
    q, d = Q[k], D[k]
    dn = d[1:]; dc = d[:-1]; qc = q[1:-1]
    ext = q[:-2]*64 + d[:-1]
    sdc = sec_d(dc); sqc = sec_q(qc); is49 = (sdc==3).astype(int)
    allpairs["dn"] += list(dn); allpairs["dc"] += list(dc)
    allpairs["qc"] += list(qc); allpairs["ext"] += list(ext)
    allpairs["sdc"] += list(sdc); allpairs["sqc"] += list(sqc)
    allpairs["is49"] += list(is49)
    res["MI_battery"]["per_traj"][k] = battery(q, d)
P = {kk: np.array(vv) for kk, vv in allpairs.items()}
res["MI_battery"]["pooled"] = {
 "I_dnext_dcur_bits": mi(P["dn"], P["dc"], 64, 64),
 "I_dnext_qcur_bits": mi(P["dn"], P["qc"], 64, 64),
 "I_dnext_secDcur_bits": mi(P["dn"], P["sdc"], 64, 4),
 "I_dnext_secQcur_bits": mi(P["dn"], P["sqc"], 64, 4),
 "I_dnext_extQD_bits": mi(P["dn"], P["ext"], 64, 4096),
 "I_dnext_is49cur_bits": mi(P["dn"], P["is49"], 64, 2),
 "n_pairs": int(len(P["dn"])),
}

# ---------- T4+T5: prediction, leave-one-out -----------------
def build_table(xs, ys, kx, ky):
    T = np.zeros((kx, ky))
    for a, b in zip(xs, ys):
        if 0 <= a < kx and 0 <= b < ky:
            T[a, b] += 1
    return T

res["T4_prediction"] = {}
pairs = {}
for tr in TRAJ_NAMES:
    for te in TRAJ_NAMES:
        if tr == te: continue
        qtr, dtr = Q[tr], D[tr]
        qte, dte = Q[te], D[te]
        # train tables
        T1 = build_table(qtr[1:-1], qtr[2:], 64, 64)
        P1 = T1 / np.maximum(T1.sum(1, keepdims=True), 1)
        T2 = build_table(qtr[:-2]*64 + dtr[:-1], qtr[2:],
                         4096, 64)
        # test features
        cur = qte[1:-1]; tgt = qte[2:]
        ext = qte[:-2]*64 + dte[:-1]
        ch = tgt != cur
        # P1 (first-order Markov)
        mass1 = T1.sum(1)
        unc1 = mass1[cur] == 0
        pred1 = P1[cur].argmax(1)
        # P2 raw (extended table only; uncovered -> -1)
        mass2 = T2.sum(1)
        unc2 = mass2[ext] == 0
        pred2raw = np.where(unc2, -1, T2[ext].argmax(1))
        # P2 backoff: ext -> P1 -> majority -> -1
        maj = int(np.argmax(np.bincount(qtr[2:], minlength=64)))
        fb1 = np.where(unc1, maj, pred1)
        pred2 = np.where(unc2, fb1, pred2raw)
        fully_unc = unc2 & unc1          # no info at all
        res_pair = {
         "n_test": int(len(tgt)),
         "n_changes": int(ch.sum()),
         "P1_markov": {
           "acc_all": float(np.mean(pred1 == tgt)),
           "acc_on_changes": float(np.mean(pred1[ch] == tgt[ch]))
             if ch.any() else None,
           "uncovered_frac": float(unc1.mean())},
         "P2_extended_raw": {
           "acc_covered_only": float(np.mean(
             pred2raw[~unc2] == tgt[~unc2]))
             if (~unc2).any() else None,
           "uncovered_frac": float(unc2.mean()),
           "n_uncovered": int(unc2.sum())},
         "P2_extended_backoff": {
           "acc_all": float(np.mean(pred2 == tgt)),
           "acc_on_changes": float(np.mean(pred2[ch] == tgt[ch]))
             if ch.any() else None,
           "frac_needed_P1_fallback": float(
             np.mean(unc2 & ~unc1)),
           "frac_fully_uncovered": float(fully_unc.mean())},
         "persistence": {
           "acc_all": float(np.mean(cur == tgt)),
           "acc_on_changes": 0.0},
         "majority_successor": {
           "state": maj,
           "acc_all": float(np.mean(
             np.full(len(tgt), maj) == tgt)),
           "acc_on_changes": float(np.mean(
             tgt[ch] == maj)) if ch.any() else None},
         "random_uniform64_expected": 1/64,
        }
        pairs[f"{tr}->{te}"] = res_pair
res["T4_prediction"]["pairs"] = pairs
# aggregate
for name, get in (
    ("P1_markov", lambda p: p["P1_markov"]),
    ("P2_extended_backoff", lambda p: p["P2_extended_backoff"]),
    ("persistence", lambda p: p["persistence"]),
    ("majority_successor", lambda p: p["majority_successor"])):
    accs = [get(p)["acc_all"] for p in pairs.values()]
    chc = [get(p)["acc_on_changes"] for p in pairs.values()
           if get(p)["acc_on_changes"] is not None]
    res["T4_prediction"].setdefault("aggregate", {})[name] = {
     "mean_acc_all": float(np.mean(accs)),
     "mean_acc_on_changes": float(np.mean(chc))
       if chc else None}
res["T4_prediction"]["aggregate"]["P2_extended_raw"] = {
 "mean_uncovered_frac": float(np.mean(
   [p["P2_extended_raw"]["uncovered_frac"]
    for p in pairs.values()])),
 "mean_acc_covered_only": float(np.mean(
   [p["P2_extended_raw"]["acc_covered_only"]
    for p in pairs.values()
    if p["P2_extended_raw"]["acc_covered_only"] is not None])),
}

res["verdict"] = {
 "T1_coverage": "see T1_coverage -- distinct d and "
   "extended (q,d) states per trajectory",
 "T2_decomposition": "see T2_decomposition -- sector "
   "fractions and entropy split of the change alphabet",
 "T3_coupling": "see T3_coupling -- MI(dL;dR|M49) and "
   "sector transition table; larger alphabet != more "
   "information, measured not assumed",
 "T4_prediction": "see T4_prediction.pairs/aggregate -- "
   "second-order (extended) vs first-order Markov vs "
   "baselines, leave-one-out, C1 uncovered explicit",
 "T5_generalization": "all 12 ordered pairs reported "
   "incl. mirrors; per-pair numbers in "
   "T4_prediction.pairs",
 "honest": "self-loop ~99.7% => d=0 dominates; M49 "
   "events are rare by construction. Any positive MI "
   "is evidence of structure in the FEW observed "
   "transitions, not a dynamical law",
 "status": "dynamic-transition audit run; predictive "
   "content of the 49 mixed modes: see numbers",
}
OUT.write_text(json.dumps(res, indent=2, default=str))
print("wrote", OUT)
for k in TRAJ_NAMES:
    print(k, res["T1_coverage"][k])
