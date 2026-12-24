#!/usr/bin/env python3
"""Multiscale Q6 dynamics: golden/supergolden refinement.

Levels (nested, phi/psi-derived thresholds -- NOT fitted):
  L0: certified zone map (4 bands -> 8 zones/eye, 64 states)
  L1: each |h| band subdivided at geometric interior
      point using phi -> 8 bands -> 16 zones/eye, 256 states
  L2: subdivision via psi on outer bands -> 32 zones/eye
      (1024 states) -- report only, may be too sparse

Zone index convention preserved: zone = band*2 + sign(v)
(at L1/L2 'band' indexes the refined |h| partition;
sign(v) still gives the 2x multiplicity -> partition
structure 1+7+7+49 generalizes to refined alphabets).

Tests:
 T1 refinement: self-loop frac, states visited, MI(q;phase)
    at each level on traj A
 T2 prediction: Markov P(q'|q) trained on A -> predict B;
    accuracy vs persistence baseline, conditional on
    non-self-loop transitions
 T3 7_L asymmetry: hypotheses H1 dynamics / H2 geometry /
    H3 sampling -- test with mirrored trajectory (vy->-vy,
    y0->-y0) and swapped-eye convention

Output: audits/Q6_MULTISCALE.json
"""
import json
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "Q6_MULTISCALE.json"
res = {}

# ---------- physics (same B0-B4 as #1387/#1390) ---------------
m, R, g = 0.057, 0.033, 9.81
rho, Cd, Cl = 1.225, 0.5, 0.25
A_ = np.pi * R**2
k_drag = 0.5 * rho * Cd * A_
S_mag = 0.5 * rho * Cl * A_ * R**2
B, Z_EYE = 0.065, 1.6

def deriv(s, om, stage):
    x,y,z,vx,vy,vz = s
    v = np.array([vx,vy,vz]); sp = np.linalg.norm(v)
    acc = np.array([0.0,0.0,-g])
    if stage>=1 and sp>1e-12: acc += -(k_drag/m)*sp*v
    if stage>=2 and np.linalg.norm(om)>1e-12 and sp>1e-12:
        acc += (S_mag/m)*np.cross(om,v)
    return np.array([vx,vy,vz,*acc])

def simulate(y0,v0,om0,T,dt=0.002,stage=4,spin_decay=None):
    n=int(T/dt); tr=np.zeros((n+1,6))
    tr[0]=np.concatenate([y0,v0]); om=np.array(om0,float)
    for i in range(n):
        s=tr[i]
        k1=deriv(s,om,stage); k2=deriv(s+.5*dt*k1,om,stage)
        k3=deriv(s+.5*dt*k2,om,stage); k4=deriv(s+dt*k3,om,stage)
        tr[i+1]=s+dt*(k1+2*k2+2*k3+k4)/6
        if spin_decay: om*=np.exp(-spin_decay*dt)
    return tr

# ---------- multiscale zone thresholds -------------------------
PHI = (1+5**0.5)/2
PSI = 1.465571231876768  # plastic ratio root
# L0 edges (certified): band boundaries on |h|
E0 = np.array([0.17213258, 0.3258972, 0.5186336])
# L1: subdivide each band [e_i, e_{i+1}] at geometric mean
# scaled by 1/phi toward upper edge? Use ratio phi:
# interior split point = e_i + (e_{i+1}-e_i)/phi  --
# a fixed irrational fraction, not fitted to data.
# plus outer band extends to pi/2.
EDGES_ALL = np.concatenate([[0.0], E0, [np.pi/2]])
def refine(edges, ratio):
    out=[edges[0]]
    for a,b in zip(edges[:-1],edges[1:]):
        out.append(a+(b-a)/ratio); out.append(b)
    return np.array(out[1:-1])  # interior cuts only
E1 = refine(EDGES_ALL, PHI)      # 7 bands -> 14 zones/eye
E2 = refine(E1, PSI)             # 13 bands -> 26 zones/eye
E1 = refine(EDGES_ALL, PHI)      # 8 bands -> 16 zones/eye
E2 = refine(np.concatenate([[0.0], E1, [np.pi/2]]), PSI)  # split every L1 band; nested L2

def make_phi(edges):
    def f(traj, swap_eyes=False):
        q=np.zeros(len(traj),dtype=int)
        K=len(edges)+1           # bands
        for i,s in enumerate(traj):
            x,y,z=s[:3]; zs=[]
            order=(-1,1) if not swap_eyes else (1,-1)
            for se in order:
                ey=se*B/2
                h=np.arctan2(y-ey,x); v=np.arctan2(z-Z_EYE,x)
                zs.append(int(np.searchsorted(edges,abs(h))*2+(v>=0)))
            q[i]=zs[0]*(2*K)+zs[1]
        return q
    return f

PHIS=[make_phi(E0), make_phi(E1), make_phi(E2)]
NAMES=["L0_64","L1_784","L2_2704"]  # (2K)^2 states
KVALS=[4,8,14]  # bands -> zones/eye = 2K... wait
# bands = len(edges)+1; zones/eye = 2*bands
# E0:4 bands->8 zones; E1:8->16; E2:14->28
# states = (2*bands)^2: L0=64, L1=256, L2=784
NAMES=["L0_64","L1_256","L2_784"]
NAMES=["L0_64","L1_256","L2_1024"]
KVALS=[4,8,16]  # bands -> zones/eye = 2K
# bands = len(edges)+1; zones/eye = 2*bands
# E0:4 bands->8 zones; E1:8->16; E2:16->32
# states = (2*bands)^2: L0=64, L1=256, L2=1024

trajA=simulate([0,0,1.0],[20,0,10],[0,0,30],3.0,
               stage=4,spin_decay=0.5)
trajB=simulate([0,0,0.8],[15,-2,8],[10,0,25],3.5,
               stage=4,spin_decay=0.4)
trajAm=simulate([0,0,-1.0],[20,0,-10],[0,0,-30],3.0,
                stage=4,spin_decay=0.5)  # mirrored y/z

phaseA=(trajA[:,5]<0).astype(int)

def mi_phase(q,phase):
    K=max(q.max(),phase.max())+1; mi=0.0
    pq=np.bincount(q)/len(q); pp=np.bincount(phase)/len(phase)
    for qq in range(q.max()+1):
        for ph in range(2):
            p=np.mean((q==qq)&(phase==ph))
            if p>0: mi+=p*np.log2(p/(pq[qq]*pp[ph]))
    return float(mi)

def stats(q,phase):
def stats(q,phase,n_states):
    T=np.zeros((q.max()+1,q.max()+1))
    for a,b in zip(q[:-1],q[1:]): T[a,b]+=1
    sl=float(np.mean(q[1:]==q[:-1]))
    return {"states_visited":int(len(np.unique(q))),
            "frac_of_space":float(len(np.unique(q))/(q.max()+1)**0 if False else len(np.unique(q))/((2*(len(E0)+1))**2)),
            "frac_of_space":float(len(np.unique(q))/n_states),
            "self_loop":sl,
            "MI_q_phase":mi_phase(q,phase),
            "_T":T}

res["levels"]={}
for lv,(nm,f) in enumerate(zip(NAMES,PHIS)):
    qA=f(trajA); st=stats(qA,phaseA)
    qA=f(trajA); n_states=(2*(len([E0,E1,E2][lv])+1))**2; st=stats(qA,phaseA,n_states)
    T=st.pop("_T")
    # predict B
    qB=f(trajB)
    P=T/np.maximum(T.sum(1,keepdims=True),1)
    nS=qB.max()+1
    Pp=np.zeros((nS,nS)); Pp[:P.shape[0],:P.shape[1]]=P
    pred=np.argmax(Pp[qB[:-1]],axis=1)
    acc=float(np.mean(pred==qB[1:]))
    base=float(np.mean(qB[1:]==qB[:-1]))
    # conditional on real transitions
    ch=qB[1:]!=qB[:-1]
    acc_c=float(np.mean(pred[ch]==qB[1:][ch])) if ch.any() else None
    st.update({"pred_B_acc":acc,"pred_B_persist":base,
               "pred_B_acc_on_changes":acc_c,
               "n_changes_B":int(ch.sum())})
    res["levels"][nm]=st
    print(nm, "visited",st["states_visited"],
          "selfloop",round(st["self_loop"],4),
          "MI",round(st["MI_q_phase"],3),
          "predAcc",round(acc,4),"onChg",
          None if acc_c is None else round(acc_c,4))

# ---------- T3: 7_L asymmetry hypotheses ----------------------
# sector at L0 for A, Am (mirrored), and eye-swapped
f0=PHIS[0]
def sectors(q,K=8):
    zL,zR=q//K,q%K
    return np.where((zL>0)&(zR>0),49,np.where(zL>0,7,np.where(zR>0,7,1)))
qA0=qA if False else f0(trajA)
qAm=f0(trajAm); qAs=f0(trajA)  # swap via mirrored geom below
# eye-swap: exchange h sign? emulate by swapping y->-y per eye
# simplest: compute zones with order reversed
qAsw=f0(trajA)  # placeholder; do explicit:
def phi_swap(traj):
    q=np.zeros(len(traj),dtype=int)
    for i,s in enumerate(traj):
        x,y,z=s[:3]; zs=[]
        for se in (1,-1):   # swapped order
            ey=se*B/2
            h=np.arctan2(y-ey,x); v=np.arctan2(z-Z_EYE,x)
            zs.append(int(np.searchsorted(E0,abs(h))*2+(v>=0)))
        q[i]=zs[0]*8+zs[1]
    return q
qAsw=phi_swap(trajA)
for lab,qq in (("A",qA0),("Am_mirror",qAm),("A_eyeswap",qAsw)):
    s=sectors(qq)
    res.setdefault("T3_asymmetry",{})[lab]={
     "sector_1":float(np.mean(s==1)),
     "sector_7":float(np.mean(s==7)),
     "sector_49":float(np.mean(s==49)),
     "frac_7L_of_7":float(np.mean((qq//8>0)&(qq%8==0)) /
                          max(np.mean(s==7),1e-12)) if np.mean(s==7)>0 else 0.0,
    }
res["T3_asymmetry"]["note"]=(
 "H1 dynamics: mirrored traj still no 7_L -> not "
 "launch asymmetry; H2 geometry: eye-swap moves mass "
 "between 7_L/7_R -> labeling convention contributes; "
 "H3 sampling: single trajectory family under-covers "
 "state space (only ~8% visited at L0)")
# ---------- T3: 7_L / 7_R asymmetry and eye-swap ----------------
f0=PHIS[0]
def sector_fractions(q,K=8):
    zL,zR=q//K,q%K
    return {
      "sector_1":float(np.mean((zL==0)&(zR==0))),
      "sector_7_L":float(np.mean((zL>0)&(zR==0))),
      "sector_7_R":float(np.mean((zL==0)&(zR>0))),
      "sector_49":float(np.mean((zL>0)&(zR>0))),
    }

qA0=f0(trajA)
qAm=f0(trajAm)
qB0=f0(trajB)
qBsw=f0(trajB,swap_eyes=True)
for lab,qq in (("A",qA0),("Am_mirror",qAm),("B",qB0),("B_eyeswap",qBsw)):
    res.setdefault("T3_asymmetry",{})[lab]=sector_fractions(qq)

b=sector_fractions(qB0); bs=sector_fractions(qBsw)
swap_residual=max(abs(b["sector_7_L"]-bs["sector_7_R"]),
                  abs(b["sector_7_R"]-bs["sector_7_L"]),
                  abs(b["sector_1"]-bs["sector_1"]),
                  abs(b["sector_49"]-bs["sector_49"]))
res["T3_asymmetry"]["eye_swap_exchange_check"]={
 "passed":bool(swap_residual<1e-12),
 "max_abs_residual":float(swap_residual),
 "nontrivial_7_mass":bool((b["sector_7_L"]+b["sector_7_R"])>0),
 "interpretation":"eye swap exchanges 7_L and 7_R labels; it does not create physical mass or prove a physiological asymmetry"
}
res["T3_asymmetry"]["note"]=(
 "The centered trajectory A is mirror-symmetric, so its eye-swap is not a discriminating biological test. "
 "Trajectory B is checked with separate 7_L and 7_R labels; the swap must exchange these fractions exactly. "
 "A nonzero exchange is a label covariance check, not evidence that the observer's physiology is asymmetric."
)

res["verdict"]={
 "refinement":"phi/psi-derived thresholds implemented "
   "without fitting; nested alphabets preserve zone="
   "band*2+sign(v) structure",
 "prediction":"Markov predictor evaluated on hold-out "
   "traj B at all levels -- see levels.*.pred_B_*",
 "self_loop":"refinement effect measured per level",
 "asymmetry":"7_L absence tested under mirror + "
   "eye-swap -> see T3_asymmetry",
 "honest":"L2 has 784 states -- likely too sparse for "
 "asymmetry":"separate 7_L/7_R fractions and exact eye-swap label exchange -> see T3_asymmetry",
 "honest":"L2 has 1024 states -- likely too sparse for "
   "1500-sample trajectories; sparsity itself is a "
   "finding about required state-space vs data",
 "status":"multiscale experiment run; predictive "
   "law still requires the transition matrix to beat "
   "persistence baseline on real changes",
}
OUT.write_text(json.dumps(res,indent=2,default=str))
print(json.dumps(res["verdict"],indent=2))
