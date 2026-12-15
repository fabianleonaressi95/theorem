#!/usr/bin/env python3
"""Deterministic 100-trajectory Latin-hypercube stability audit for Q6 binocular coupling.

Synthetic point-mass + drag + Magnus trajectories observed by pinhole eyes.
Bootstrap uncertainty is computed over trajectories, never over pooled time steps.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np

SEED, N_TRAJ, DT, T_MAX, BOOTSTRAPS = 20261215, 100, 0.002, 2.5, 3000
OUT = Path(__file__).resolve().parent.parent / "audits" / "Q6_COUPLING_STABILITY.json"
EDGES = np.array([0.17213258, 0.32589720, 0.51863360])
EDGES2 = np.sort(np.concatenate([EDGES, (EDGES[:-1]+EDGES[1:])/2,
    [EDGES[0]/2, (EDGES[-1]+np.pi/2)/2]]))
assert len(EDGES) == 3 and len(EDGES2) == 7
assert 2*(len(EDGES2)+1) == 16

PARAMS = {
 "y0":(-1.5,1.5), "z0":(0.8,1.8), "vx0":(14.,20.), "vy0":(-3.,3.),
 "vz0":(5.,11.), "omega_z":(-25.,25.), "eye_sep":(0.055,0.075),
 "eye_height":(1.50,1.70), "right_eye_dy":(-0.010,0.010),
 "right_eye_dz":(-0.030,0.030),
}
m,R,g=0.057,0.033,9.81
rho,Cd,Cl=1.225,0.5,0.25
area=np.pi*R**2
k_drag=0.5*rho*Cd*area
S_mag=0.5*rho*Cl*area*R**2
SPIN_DECAY=0.4

def lhs(n,d,seed):
 rng=np.random.default_rng(seed); u=np.empty((n,d))
 for j in range(d): u[:,j]=(rng.permutation(n)+rng.random(n))/n
 return u

def deriv(s,omega):
 x,y,z,vx,vy,vz=s; vel=np.array([vx,vy,vz]); speed=np.linalg.norm(vel)
 acc=np.array([0.,0.,-g])
 if speed>1e-12:
  acc+=-(k_drag/m)*speed*vel
  if np.linalg.norm(omega)>1e-12: acc+=(S_mag/m)*np.cross(omega,vel)
 return np.array([vx,vy,vz,*acc])

def simulate(p):
 s=np.array([0.,p["y0"],p["z0"],p["vx0"],p["vy0"],p["vz0"]])
 om=np.array([0.,0.,p["omega_z"]]); states=[s.copy()]; t=0.
 while t<T_MAX-1e-12 and s[2]>R:
  h=min(DT,T_MAX-t)
  k1=deriv(s,om); k2=deriv(s+.5*h*k1,om)
  k3=deriv(s+.5*h*k2,om); k4=deriv(s+h*k3,om)
  s=s+h*(k1+2*k2+2*k3+k4)/6
  om*=np.exp(-SPIN_DECAY*h); t+=h; states.append(s.copy())
 return np.asarray(states)

def observables(states,p):
 x,y,z=states[:,0],states[:,1],states[:,2]; half=p["eye_sep"]/2
 ey=np.array([-half,half+p["right_eye_dy"]])
 ez=np.array([p["eye_height"],p["eye_height"]+p["right_eye_dz"]])
 return np.arctan2(y[:,None]-ey[None,:],x[:,None]),np.arctan2(z[:,None]-ez[None,:],x[:,None])

def zone_idx(h,v,edges):
 return np.searchsorted(edges,np.abs(h),side="left")*2+(v>=0).astype(int)

def anova_energy(hist):
 if hist.sum()<=0: return None
 j=np.ones((8,8))/8; q=np.eye(8)-j
 ps={"V0":np.kron(j,j),"VL":np.kron(q,j),"VR":np.kron(j,q),"VM":np.kron(q,q)}
 x=hist.astype(float)/hist.sum()
 e={k:float(np.sum((P@x)**2)) for k,P in ps.items()}; total=sum(e.values())
 return {k:v/total for k,v in e.items()} if total else None

def analyze(p):
 states=simulate(p); h,v=observables(states,p); dh,dv=np.diff(h,axis=0),np.diff(v,axis=0)
 def corr(a,b):
  return float(np.corrcoef(a,b)[0,1]) if np.std(a)>1e-15 and np.std(b)>1e-15 else None
 z=np.column_stack([zone_idx(h[:,k],v[:,k],EDGES) for k in range(2)])
 dl,dr=z[:-1,0]^z[1:,0],z[:-1,1]^z[1:,1]
 cl,cr=dl!=0,dr!=0; d=dl*8+dr
 hist=np.bincount(d,minlength=64); hnz=hist.copy(); hnz[0]=0
 z2=np.column_stack([zone_idx(h[:,k],v[:,k],EDGES2) for k in range(2)])
 d2l,d2r=z2[:-1,0]^z2[1:,0],z2[:-1,1]^z2[1:,1]
 c2l,c2r=d2l!=0,d2r!=0
 return {
  "n_steps":len(states)-1,"L1_corr_dh_LR":corr(dh[:,0],dh[:,1]),"L1_corr_dv_LR":corr(dv[:,0],dv[:,1]),
  "L2_single_eye_rate":float(np.mean(cl^cr)),"L2_7L_rate":float(np.mean(cl&~cr)),
  "L2_7R_rate":float(np.mean(~cl&cr)),"L2_both_rate":float(np.mean(cl&cr)),
  "L2_nonzero_change_steps":int(np.sum(cl|cr)),
  "L3_full_hist_energy":anova_energy(hist),"L3_nonzero_hist_energy":anova_energy(hnz),
  "L4_single_eye_rate":float(np.mean(c2l^c2r)),"L4_both_rate":float(np.mean(c2l&c2r)),
  "L4_nonzero_change_steps":int(np.sum(c2l|c2r)),
}

def boot(x,seed):
 x=np.asarray(x,float); x=x[np.isfinite(x)]
 if not len(x): return {"n":0,"mean":None,"median":None,"q10":None,"q90":None,"bootstrap_mean_ci95":None}
 rng=np.random.default_rng(seed); draws=rng.integers(0,len(x),size=(BOOTSTRAPS,len(x)))
 means=x[draws].mean(axis=1)
 return {"n":int(len(x)),"mean":float(x.mean()),"median":float(np.median(x)),
  "q10":float(np.quantile(x,.1)),"q90":float(np.quantile(x,.9)),
  "bootstrap_mean_ci95":[float(np.quantile(means,.025)),float(np.quantile(means,.975))]}

def main():
 names=list(PARAMS); u=lhs(N_TRAJ,len(names),SEED); samples=[]
 for i in range(N_TRAJ):
  samples.append({name:PARAMS[name][0]+u[i,j]*(PARAMS[name][1]-PARAMS[name][0]) for j,name in enumerate(names)})
 rows=[analyze(p) for p in samples]
 metrics=["L1_corr_dh_LR","L1_corr_dv_LR","L2_single_eye_rate","L2_7L_rate","L2_7R_rate",
  "L2_both_rate","L2_nonzero_change_steps","L4_single_eye_rate","L4_both_rate"]
 summary={k:boot([r[k] for r in rows],SEED+i+1) for i,k in enumerate(metrics)}
 for comp in ("V0","VL","VR","VM"):
  summary[f"L3_full_{comp}"]=boot([r["L3_full_hist_energy"][comp] for r in rows if r["L3_full_hist_energy"]],SEED+100+len(summary))
  summary[f"L3_nonzero_{comp}"]=boot([r["L3_nonzero_hist_energy"][comp] for r in rows if r["L3_nonzero_hist_energy"]],SEED+200+len(summary))
 paired={
  "L2_7L_minus_7R":boot([r["L2_7L_rate"]-r["L2_7R_rate"] for r in rows],SEED+301),
  "L3_full_VL_minus_VR":boot([r["L3_full_hist_energy"]["VL"]-r["L3_full_hist_energy"]["VR"] for r in rows],SEED+302),
  "L3_nonzero_VL_minus_VR":boot([r["L3_nonzero_hist_energy"]["VL"]-r["L3_nonzero_hist_energy"]["VR"] for r in rows],SEED+303),
 }
 strata={}
 for j,name in enumerate(names):
  counts=np.bincount(np.floor(u[:,j]*N_TRAJ).astype(int),minlength=N_TRAJ)
  strata[name]={"all_100_strata_occupied_once":bool(np.all(counts==1)),"min_occupancy":int(counts.min()),"max_occupancy":int(counts.max())}
 sensitivity={}
 for name in names:
  px=np.array([p[name] for p in samples]); sensitivity[name]={}
  for metric in ("L2_single_eye_rate","L4_single_eye_rate"):
   my=np.array([r[metric] for r in rows])
   sensitivity[name][metric]=float(np.corrcoef(px,my)[0,1]) if np.std(px)>0 and np.std(my)>0 else None
 coverage={
  "n_with_any_L2_single_eye_event":int(sum(r["L2_single_eye_rate"]>0 for r in rows)),
  "n_with_any_L4_single_eye_event":int(sum(r["L4_single_eye_rate"]>0 for r in rows)),
  "min_L2_nonzero_change_steps":int(min(r["L2_nonzero_change_steps"] for r in rows)),
  "max_L2_nonzero_change_steps":int(max(r["L2_nonzero_change_steps"] for r in rows)),
  "n_with_negative_L1_horizontal_correlation":int(sum(r["L1_corr_dh_LR"]<0 for r in rows)),
  "min_L1_horizontal_correlation":float(min(r["L1_corr_dh_LR"] for r in rows)),
 }
 out={
  "metadata":{"title":"Q6 binocular coupling stability audit","status":"NUMERIC synthetic-model ensemble; not physiological validation",
   "seed":SEED,"n_trajectories":N_TRAJ,"dt_s":DT,"max_flight_time_s":T_MAX,"bootstrap_replicates":BOOTSTRAPS,
   "sampling":"deterministic NumPy Latin hypercube; one jittered point per stratum per parameter",
   "uncertainty_unit":"trajectory (not pooled time steps)",
   "model":"drag+Magnus pinhole model; spin decay 0.4/s; observation stops at z<=R or T_MAX",
   "certified_edges":EDGES.tolist(),"refined_edges":EDGES2.tolist(),
   "refined_resolution":{"bands_per_eye":8,"zones_per_eye":16,"pair_state_space":256},
   "parameter_ranges":{k:list(v) for k,v in PARAMS.items()},"latin_hypercube_strata_check":strata,
   "limitations":["synthetic point-mass trajectory and pinhole observers, not a physiological eye model",
    "one Latin-hypercube design and one fixed seed; repeat-seed stability remains OPEN",
    "bootstrap intervals quantify trajectory-sample uncertainty conditional on this parameter box, not model uncertainty",
    "ANOVA energies are computed per-trajectory from event histograms; sparse nonzero transitions can make conditional energies unstable",
    "Pearson parameter-response correlations are descriptive and not causal or partial effects"]},
  "summary":summary,"paired_differences":paired,"parameter_sensitivity_pearson_descriptive":sensitivity,
  "trajectory_coverage":coverage}
 OUT.parent.mkdir(parents=True,exist_ok=True)
 OUT.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n",encoding="utf-8")
 print("wrote",OUT,"N",N_TRAJ,"seed",SEED)
 for k in ("L1_corr_dh_LR","L1_corr_dv_LR","L2_single_eye_rate","L4_single_eye_rate","L3_full_VL","L3_nonzero_VL","L3_nonzero_VM"): print(k,summary[k])
 print("trajectories with any L2/L4 single-eye event",coverage["n_with_any_L2_single_eye_event"],coverage["n_with_any_L4_single_eye_event"])

if __name__=="__main__": main()
