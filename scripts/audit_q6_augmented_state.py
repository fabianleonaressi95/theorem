#!/usr/bin/env python3
"""Augmented-state Q6 dynamics: does adding velocity
(and spin) make the discrete dynamics predictive?

State levels:
  S0 = q6 zone pair                          (64 states)
  S1 = q6 x v_dir   (8 direction octants)    (512)
  S2 = q6 x (v_dir x speed_band x spin_band) (512*4*4)
  S3 = S1 with 2-step history                (512^2 too big
       -> use (q_t, q_{t-1}) compressed to
       transition-pair id)
  S2 = q6 x v_dir x speed_band x spin_band (64*8*4*4 = 8192)
  S3 = q_t x (vdir_t, vdir_{t-1})             (64*8*8 = 4096)

Velocity direction: octant of (vx,vy,vz) via
sign bits + dominant axis? Use 8 sectors =
sign(vx),sign(vy),sign(vz) -> 8 combos (each
nonzero-pattern). Speed band: log2(|v|) quartiles
fixed a priori (not fitted): edges at
5,10,20 m/s. Spin band: |omega| similar.

Markov P(s'|s) trained on traj A, tested on B:
- overall accuracy vs persistence baseline
- accuracy CONDITIONAL on real changes
- log-loss / Brier for probabilistic comparison

Output: audits/Q6_AUGMENTED_STATE.json
"""
import json
from pathlib import Path
import numpy as np

OUT=Path(__file__).resolve().parent.parent/"audits"/\
    "Q6_AUGMENTED_STATE.json"
res={}

m,R,g=0.057,0.033,9.81
rho,Cd,Cl=1.225,0.5,0.25
A_=np.pi*R**2; k_drag=0.5*rho*Cd*A_
S_mag=0.5*rho*Cl*A_*R**2
B,Z_EYE=0.065,1.6

def deriv(s,om,stage):
    x,y,z,vx,vy,vz=s
    v=np.array([vx,vy,vz]); sp=np.linalg.norm(v)
    acc=np.array([0.,0.,-g])
    if stage>=1 and sp>1e-12: acc+=-(k_drag/m)*sp*v
    if stage>=2 and np.linalg.norm(om)>1e-12 and sp>1e-12:
        acc+=(S_mag/m)*np.cross(om,v)
    return np.array([vx,vy,vz,*acc])

def simulate(y0,v0,om0,T,dt=0.002,stage=4,sd=None,
             ret_om=False):
    n=int(T/dt); tr=np.zeros((n+1,6)); OMs=np.zeros((n+1,3))
    tr[0]=np.concatenate([y0,v0]); om=np.array(om0,float)
    OMs[0]=om
    for i in range(n):
        s=tr[i]
        k1=deriv(s,om,stage);k2=deriv(s+.5*dt*k1,om,stage)
        k3=deriv(s+.5*dt*k2,om,stage);k4=deriv(s+dt*k3,om,stage)
        tr[i+1]=s+dt*(k1+2*k2+2*k3+k4)/6
        if sd: om*=np.exp(-sd*dt)
        OMs[i+1]=om
    if ret_om: return tr,OMs
    return tr

EDGES=np.array([0.17213258,0.3258972,0.5186336])
def zone(h,v): return int(np.searchsorted(EDGES,abs(h))*2+(v>=0))
def q6(traj):
    q=np.zeros(len(traj),int)
    for i,s in enumerate(traj):
        x,y,z=s[:3];zs=[]
        for se in (-1,1):
            h=np.arctan2(y-se*B/2,x);v=np.arctan2(z-Z_EYE,x)
            zs.append(zone(h,v))
        q[i]=zs[0]*8+zs[1]
    return q

# velocity descriptors (fixed a-priori bins)
def vdir(v):  # 8 octants: 3 sign bits
    return (int(v[0]>0)<<2)|(int(v[1]>0)<<1)|int(v[2]>0)
VB=np.array([5.,10.,20.])   # speed band edges m/s
def vband(sp): return int(np.searchsorted(VB,sp))
SB=np.array([10.,25.,50.])  # spin band rad/s
def sband(sp): return int(np.searchsorted(SB,sp))

def states(traj,oms,level):
    q=q6(traj); n=len(traj)
    V=traj[:,3:]; O=oms
    vd=np.array([vdir(v) for v in V])
    vb=np.array([vband(np.linalg.norm(v)) for v in V])
    sb=np.array([sband(np.linalg.norm(o)) for o in O])
    if level=="S0": return q
    if level=="S1": return q*8+vd
    if level=="S2": return (q*4+vb)*4+sb
    if level=="S3":
        # pair of consecutive S1 states -> need map;
        # compress: state = q*64 + (vd_t*8+vd_{t-1})
        s1=q*8+vd
        out=np.zeros(n,int); out[0]=s1[0]*64
        out[1:]=s1[1:]*64+s1[:-1]
        return out

def markov_eval(sA,sB):
    if level=="S2": return ((q*8+vd)*4+vb)*4+sb
    if level=="S3":
        # Current Q6 state plus current and previous velocity octant.
        # This is NOT the full pair (S1_t,S1_{t-1}); cardinality is 64*8*8.
        out=np.zeros(n,int)
        out[0]=q[0]*64+vd[0]*8+vd[0]
        out[1:]=q[1:]*64+vd[1:]*8+vd[:-1]
        return out

def markov_eval(sA,sB,n_states,alpha=0.5):
    # dict-based counts: handles large state spaces
    from collections import defaultdict
    trans=defaultdict(lambda: defaultdict(int))
    for a,b in zip(sA[:-1],sA[1:]): trans[a][b]+=1
    def pred_next(a):
        d=trans.get(a)
        if not d: return None
        return max(d.items(),key=lambda kv:kv[1])[0]
    def prob(a,b):
        d=trans.get(a)
        if not d: return 0.5  # smoothing floor
        tot=sum(d.values())+0.5*64
        return (d.get(b,0)+0.5)/tot
        if not d: return 1.0/n_states
        tot=sum(d.values())+alpha*n_states
        return (d.get(b,0)+alpha)/tot
    ch=np.where(sB[1:]!=sB[:-1])[0]
    preds=np.array([pred_next(sB[i]) for i in range(len(sB)-1)])
    acc=float(np.mean(preds==sB[1:]))
    pers=float(np.mean(sB[1:]==sB[:-1]))
    acc_c=float(np.mean(preds[ch]==sB[1:][ch])) if len(ch) else None
    ll=sum(np.log(max(prob(sB[i],sB[i+1]),1e-12)) for i in ch)
    return {"acc":acc,"persist":pers,
    _,countA=np.unique(sA,return_counts=True)
    _,countB=np.unique(sB,return_counts=True)
    return {"acc":acc,"persist":pers,"state_space":int(n_states),
            "coverage_A":float(len(countA)/n_states),
            "coverage_B":float(len(countB)/n_states),
            "max_visits_A":int(countA.max()),"max_visits_B":int(countB.max()),
            "singleton_states_A":int(np.sum(countA==1)),
            "singleton_states_B":int(np.sum(countB==1)),
            "repeated_states_A":int(np.sum(countA>1)),
            "repeated_states_B":int(np.sum(countB>1)),
            "acc_on_changes":acc_c,
            "n_changes":int(len(ch)),
            "mean_logp_change":float(ll/max(len(ch),1)),
            "states_A":int(len(np.unique(sA))),
            "states_B":int(len(np.unique(sB)))}

trajA,omA=simulate([0,0,1.0],[20,0,10],[0,0,30],3.0,
                   sd=0.5,ret_om=True)
trajB,omB=simulate([0,0,0.8],[15,-2,8],[10,0,25],3.5,
                   sd=0.4,ret_om=True)
for lv in ("S0","S1","S2","S3"):
    sA=states(trajA,omA,lv); sB=states(trajB,omB,lv)
    r=markov_eval(sA,sB); r["level"]=lv
STATE_SPACES={"S0":64,"S1":512,"S2":8192,"S3":4096}
for lv in ("S0","S1","S2","S3"):
    sA=states(trajA,omA,lv); sB=states(trajB,omB,lv)
    r=markov_eval(sA,sB,STATE_SPACES[lv]); r["level"]=lv
    res[lv]=r
    print(lv,"states",r["states_A"],"->",r["states_B"],
          "acc",round(r["acc"],4),"pers",round(r["persist"],4),
          "onChg",None if r["acc_on_changes"] is None else round(r["acc_on_changes"],4))

res["verdict"]={
 "question":"which augmented-state level makes Q6 "
   "dynamics predictive?",
 "results":"see S0-S3: acc vs persist vs acc_on_changes",
 "note":"S3 history-state space is large; smoothing "
   "alpha=0.5 used for unseen transitions",
 "note":"S2 includes all declared factors (q, v_dir, speed, spin); S3 stores q_t with current and previous velocity octants (4096 states), not the full S1 history pair. "
   "Dirichlet smoothing alpha=0.5 is scaled by the actual state-space cardinality. "
   "Per-state visit counts are summarized in S0-S3.",
 "status":"EXPERIMENT COMPLETE",
}
OUT.write_text(json.dumps(res,indent=2,default=str))
print(json.dumps(res["verdict"],indent=2))
