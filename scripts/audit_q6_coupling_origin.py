#!/usr/bin/env python3
"""Q6 coupling origin: physical vs geometric vs encoding.

Follow-up to #1397 (dynamic audit). There we found that
on trajectories {A,B,Am,Bm} ALL observed zone changes
land in the M49 event class (both eyes change together);
7_L/7_R event classes were empty. Review correctly noted:
that is a PARTITION statement about events, not a proof
that the ANOVA components V_L, V_R vanish, and not proof
of physical coupling -- the cause could be (a) physics,
(b) trajectory/baseline geometry, or (c) quantization
resolution.

This audit separates the three hypotheses:

 H_phys : the two observers are genuinely constrained
          to move together
 H_geom : trajectory geometry + baseline produce
          correlated changes (but independent
          perturbations should break it)
 H_enc  : single-eye variations EXIST continuously but
          are hidden by the 8-zone quantization

METHOD -- measure at three levels, same trajectories:
 L1 continuous: per-eye (h_e, v_e); successive
    differences; Pearson correlations; per-step
    zone-boundary crossings per eye (|h| edges + v=0)
 L2 quantized (certified): zone_e -> d_e = XOR change;
    event partition 1/7L/7R/49; sector fractions
 L3 ANOVA: histogram of d (and q) as a vector in R^64,
    projected by the TRUE orthogonal projectors
      J8=(1/8)11^T, Q8=I-J8 per eye;
      P00=JxJ, P10=QxJ (left), P01=JxQ (right),
      P11=QxQ (mixed)  -> energies ||P_S h||^2
    (decisive criterion: ||P_L Dq||^2, ||P_R Dq||^2,
     ||P_M Dq||^2 -- computed, not assumed)
 L4 resolution test: SAME pipeline at refined
    quantization (each certified band split -> 8 bands,
    16 zones/eye, 256 states): do single-eye changes
    appear that certified resolution merges?

TRAJECTORY ENSEMBLE: baseline A,B plus perturbations
designed to break eye symmetry / populate boundary
straddling:
  LATP/LATM : lateral offset y0=+-1.5 -> |h| ~0.1-0.3,
              sustained near band edges
  VERT     : high launch z0=2.4 -> v excursions
  OFF      : generic offset IC
  BASYM    : trajectory B observed with asymmetric eye
              geometry (right eye +3cm height, +1cm
              lateral) -> v_R/h_R systematically shifted
Everything else identical: B0-B4 dynamics, pinhole,
certified edges for L2/L3.

Output: audits/Q6_COUPLING_ORIGIN.json
"""
import json
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "Q6_COUPLING_ORIGIN.json"
res = {}

# ---------- physics: same B0-B4 model -----------------------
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
        k2 = deriv(s+.5*dt*k1, om, stage)
        k3 = deriv(s+.5*dt*k2, om, stage)
        k4 = deriv(s+dt*k3, om, stage)
        tr[i+1] = s+dt*(k1+2*k2+2*k3+k4)/6
        if spin_decay: om *= np.exp(-spin_decay*dt)
    return tr

# ---------- trajectory ensemble -----------------------------
TRAJ = {
 "A":    simulate([0,0,1.0],  [20,0,10],  [0,0,30],  3.0,
                  stage=4, spin_decay=0.5),
 "B":    simulate([0,0,0.8],  [15,-2,8],  [10,0,25], 3.5,
                  stage=4, spin_decay=0.4),
 "LATP": simulate([0,1.5,1.0],[18,0,8],   [0,0,20],  3.5,
                  stage=4, spin_decay=0.4),
 "LATM": simulate([0,-1.5,1.0],[18,0,-8], [0,0,-20], 3.5,
                  stage=4, spin_decay=0.4),
 "VERT": simulate([0,0,2.4],  [16,0,6],   [5,0,15],  3.5,
                  stage=4, spin_decay=0.4),
 "OFF":  simulate([0.4,0.6,1.3],[14,3,7], [8,0,18],   3.0,
                  stage=4, spin_decay=0.5),
}
# BASYM reuses B's ball trajectory with asymmetric observer
# geometry -- handled at encode level (eye offsets).
EYE_OFF = {"default": ({0.0,0.0},{0.0,0.0}),
           "BASYM":   ({0.0,0.01},{0.0,0.03})}
# per-eye (dy,dz) offsets: left,right ; L=(0,0), R=(+0.01,+0.03)

EDGES = np.array([0.17213258, 0.3258972, 0.5186336])
EDGES2 = np.sort(np.concatenate([EDGES,
    (EDGES[:-1]+EDGES[1:])/2,
    [EDGES[0]/2, (EDGES[-1]+np.pi/2)/2]]))
# Split ALL four certified bands, including the outer band:
# 7 interior edges -> 8 bands -> 16 zones/eye -> 256 pair states.
assert len(EDGES2) == 7

def observables(traj, eye_off=(0.0, 0.0)):
    """per-eye continuous (h,v); eye_off=(dy,dz) added to
    the eye position for BOTH eyes (scalar shift) -- for
    asymmetric case call per eye separately."""
    n = len(traj)
    h = np.zeros((n, 2)); v = np.zeros((n, 2))
    for i, s in enumerate(traj):
        x, y, z = s[:3]
        for k, se in enumerate((-1, +1)):
            ey = se*B/2 + eye_off[0]
            ez = Z_EYE + eye_off[1]
            h[i, k] = np.arctan2(y-ey, x)
            v[i, k] = np.arctan2(z-ez, x)
    return h, v

def zone_idx(h, v, edges):
    return (np.searchsorted(edges, np.abs(h))*2
            + (v >= 0).astype(int))

def analyze(traj, name, asym=False):
    """Full L1-L4 pipeline for one trajectory."""
    out = {"name": name}
    if asym:
        # per-eye observer offsets: left nominal,
        # right eye shifted (+1cm y, +3cm z)
        h = np.zeros((len(traj), 2)); v = np.zeros((len(traj), 2))
        offs = [(0.0,0.0),(0.01,0.03)]
        for i, s in enumerate(traj):
            x, y, z = s[:3]
            for k, se in enumerate((-1,+1)):
                dy, dz = offs[k]
                ey = se*B/2 + dy; ez = Z_EYE + dz
                h[i,k] = np.arctan2(y-ey, x)
                v[i,k] = np.arctan2(z-ez, x)
    else:
        h, v = observables(traj)
    n = len(traj)
    # ---- L1 continuous ------------------------------------
    dh = np.diff(h, axis=0); dv = np.diff(v, axis=0)
    def pc(a, b):
        if a.std() < 1e-15 or b.std() < 1e-15: return 0.0
        return float(np.corrcoef(a, b)[0, 1])
    out["L1_continuous"] = {
     "corr_dh_L_R": pc(dh[:,0], dh[:,1]),
     "corr_dv_L_R": pc(dv[:,0], dv[:,1]),
     "corr_h_L_R":  pc(h[:-1,0], h[:-1,1]),
     "corr_v_L_R":  pc(v[:-1,0], v[:-1,1]),
     "sign_dh_agree_frac": float(np.mean(
        np.sign(dh[:,0]) == np.sign(dh[:,1]))),
     "median_abs_dh": [float(np.median(np.abs(dh[:,k])))
                      for k in (0,1)],
     "median_abs_dv": [float(np.median(np.abs(dv[:,k])))
                      for k in (0,1)],
    }
    # per-step boundary crossings per eye (continuous
    # precursor, resolution-free): count |h| edge
    # crossings + v=0 crossings in the step
    def crossings(hh, vv):
        cr = np.zeros(len(hh)-1, int)
        ah = np.abs(hh)
        for e in EDGES:
            cr += ((ah[:-1]-e)*(ah[1:]-e) < 0).astype(int)
        cr += ((vv[:-1])*(vv[1:]) < 0).astype(int)  # v=0
        return cr
    cL = crossings(h[:,0], v[:,0]); cR = crossings(h[:,1], v[:,1])
    asym_steps = ((cL > 0) != (cR > 0))
    both_steps = ((cL > 0) & (cR > 0))
    out["L1_continuous"]["crossings"] = {
     "steps_L_only": int(np.sum((cL>0)&(cR==0))),
     "steps_R_only": int(np.sum((cL==0)&(cR>0))),
     "steps_both": int(np.sum((cL>0)&(cR>0))),
     "frac_any_asym": float(np.mean(
        (cL>0)!=(cR>0))),
    }
    # ---- L2 quantized certified ----------------------------
    z = np.stack([zone_idx(h[:,k], v[:,k], EDGES)
                  for k in (0,1)], 1)          # (n,2)
    q = z[:,0]*8 + z[:,1]
    dL = z[:-1,0] ^ z[1:,0]; dR = z[:-1,1] ^ z[1:,1]
    d = dL*8 + dR
    chL = (dL != 0); chR = (dR != 0)
    idxL = np.flatnonzero(chL & ~chR)
    idxR = np.flatnonzero(~chL & chR)
    adjacent_pairs = [(int(i),int(j)) for i in idxL for j in idxR
                      if abs(int(i)-int(j)) == 1]
    nearest_gap = (int(min(abs(int(i)-int(j))
                           for i in idxL for j in idxR))
                   if len(idxL) and len(idxR) else None)
    out["L2_quantized"] = {
     "sector_frac": {
       "1": float(np.mean(~chL & ~chR)),
       "7L": float(np.mean(chL & ~chR)),
       "7R": float(np.mean(~chL & chR)),
       "49": float(np.mean(chL & chR))},
     "distinct_d": int(len(np.unique(d))),
     "n_change_steps": int(np.sum(chL | chR)),
     "temporal_pairing": {
       "n_7L": int(len(idxL)), "n_7R": int(len(idxR)),
       "counts_equal": bool(len(idxL)==len(idxR)),
       "adjacent_opposite_pairs": int(len(adjacent_pairs)),
       "nearest_step_gap": nearest_gap,
       "interpretation": "equal marginal counts do not imply adjacent temporal pairing"
     },
    }
    # ---- L3 ANOVA projections on R^64 ----------------------
    J8 = np.ones((8,8))/8; Q8 = np.eye(8)-J8
    P = {"V0": np.kron(J8,J8), "VL": np.kron(Q8,J8),
         "VR": np.kron(J8,Q8), "VM": np.kron(Q8,Q8)}
    def energies(hist):
        h64 = hist/ hist.sum()
        e = {k: float(np.sum((P[k]@h64)**2)) for k in P}
        return {k: e[k]/sum(e.values()) for k in e}
    hd = np.bincount(d, minlength=64).astype(float)
    hq = np.bincount(q, minlength=64).astype(float)
    # conditional-on-change histogram (exclude d=0 mass)
    hd_nc = hd.copy(); hd_nc[0] = 0
    out["L3_anova"] = {
     "d_hist_energy_frac": energies(hd),
     "q_hist_energy_frac": energies(hq),
     "d_nonzero_hist_energy_frac":
        energies(hd_nc) if hd_nc.sum() > 0 else None,
     "n_nonzero_d": int((d != 0).sum()),
    }
    # ---- L4 refined resolution (8 bands -> 16 zones) -------
    z2 = np.stack([zone_idx(h[:,k], v[:,k], EDGES2)
                   for k in (0,1)], 1)
    dL2 = z2[:-1,0] ^ z2[1:,0]; dR2 = z2[:-1,1] ^ z2[1:,1]
    chL2 = dL2 != 0; chR2 = dR2 != 0
    out["L4_refined"] = {
     "edges": EDGES2.tolist(),
     "bands_per_eye": int(len(EDGES2)+1),
     "zones_per_eye": int(2*(len(EDGES2)+1)),
     "pair_state_space": int((2*(len(EDGES2)+1))**2),
     "sector_frac": {
       "1": float(np.mean(~chL2 & ~chR2)),
       "single_eye": float(np.mean(chL2 ^ chR2)),
       "both": float(np.mean(chL2 & chR2))},
     "n_change_steps": int(np.sum(chL2 | chR2)),
     "distinct_d2": int(len(np.unique(dL2*16+dR2))),
    }
    return out

res["design"] = {
 "levels": "L1 continuous observables -> L2 certified "
           "quantization -> L3 true ANOVA projections "
           "(J,Q per eye, Kronecker) -> L4 refined "
           "resolution (8 bands, 16 zones/eye)",
 "hypotheses": {"H_phys": "eyes physically constrained",
   "H_geom": "trajectory+baseline geometry correlates",
   "H_enc": "quantization hides single-eye variation"},
 "perturbations": "LATP/LATM lateral offsets populate "
   "band-edge straddling; VERT vertical eccentricity; "
   "OFF generic IC; BASYM asymmetric observer geometry "
   "(right eye +1cm y, +3cm z)",
 "decisive_criterion": "||P_L Dq||^2, ||P_R Dq||^2, "
   "||P_M Dq||^2 computed on the d-histogram; "
   "single-eye changes appearing at L4 but not L2 "
   "=> encoding; absent at L1 too => geometric/physical",
 "L4_refinement_correction": "outer certified band "
   "[EDGES[-1], pi/2] is split as well: EDGES2 has 7 "
   "cuts -> 8 bands -> 16 zones/eye -> 256 pair states; "
   "L4 values recomputed with this corrected edge list",
 "temporal_pairing_correction": "L/R single-eye event "
   "counts happen to be equal per trajectory, but the "
   "explicit step-index audit finds zero opposite-label "
   "pairs at adjacent steps (nearest gaps 2-6); do NOT "
   "describe them as adjacent-step pairs",
 "anova_caveat": "d-histogram energies include the huge "
   "d=0 persistence mass; conditional-on-nonzero "
   "energies are descriptive estimates on 4-9 changes "
   "per trajectory, not stable physical coefficients",
}

for name, tr in TRAJ.items():
    res[name] = analyze(tr, name)
res["BASYM"] = analyze(TRAJ["B"], "BASYM", asym=True)

# ---------- aggregate ---------------------------------------
rows = []
for name in list(TRAJ) + ["BASYM"]:
    e = res[name]
    l3 = e["L3_anova"]["d_hist_energy_frac"]
    l3nc = e["L3_anova"]["d_nonzero_hist_energy_frac"]
    rows.append({
     "traj": name,
     "L2_7L": e["L2_quantized"]["sector_frac"]["7L"],
     "L2_7R": e["L2_quantized"]["sector_frac"]["7R"],
     "L2_49": e["L2_quantized"]["sector_frac"]["49"],
     "L4_single_eye": e["L4_refined"]["sector_frac"]
        ["single_eye"],
     "VL_energy": l3["VL"], "VR_energy": l3["VR"],
     "VM_energy": l3["VM"],
     "VL_energy_nonzero": None if l3nc is None
        else l3nc["VL"],
     "VR_energy_nonzero": None if l3nc is None
        else l3nc["VR"],
    })
res["aggregate"] = rows

res["verdict"] = {
 "question": "are empty 7_L/7_R event classes due to "
   "physics, geometry, or encoding?",
 "reading": "compare L1 crossings vs L2 sectors vs L3 "
   "ANOVA energies vs L4 refined resolution per "
   "trajectory; see aggregate table",
 "L4": "corrected 16 zones/eye (7 cuts, 8 bands, 256 "
   "pair states); compare recomputed single-eye event "
   "rates per trajectory in aggregate",
 "status": "coupling-origin audit run",
}
OUT.write_text(json.dumps(res, indent=2, default=str))
print("wrote", OUT)
for r in rows:
    print(r["traj"], "7L", round(r["L2_7L"],4),
          "7R", round(r["L2_7R"],4),
          "49", round(r["L2_49"],4),
          "L4single", round(r["L4_single_eye"],4),
          "VL", round(r["VL_energy"],4),
          "VR", round(r["VR_energy"],4))
