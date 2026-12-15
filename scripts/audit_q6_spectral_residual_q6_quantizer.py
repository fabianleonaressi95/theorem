#!/usr/bin/env python3
"""Exploratory Q6 quantizer from non-Fibonacci spectral residual features.

The 8x8 state space is constructed from three PCA-sign bits per eye.
PCA is fitted without Fibonacci labels. Synthetic pinhole geometry only.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scipy.special import jv

F=np.array([0.,0.,4.]); RADII=np.arange(1,14)*.1
SEEDS=[20261215,20261216,20261217,20261218,20261219,20261220]
APERTURES=[15.,25.,35.]; BASELINES=[.25,.5,.75]
N=512; MODES=np.arange(1,14); K=np.arange(0.,31.,3.)

def unit(x): return x/np.linalg.norm(x)
def camera(E):
    fw=unit(F-E); up0=np.array([0.,1.,0.]); right=unit(np.cross(fw,up0)); up=unit(np.cross(right,fw))
    return fw,right,up
def project(P,E):
    fw,rt,up=camera(E); v=P-E; d=v@fw
    if np.any(d<=0): raise ValueError("point behind camera")
    return -(v@rt)/d, -(v@up)/d
def dirs(seed,ap):
    rng=np.random.default_rng(seed); c0=np.cos(np.deg2rad(ap))
    z=rng.uniform(c0,1.,N); ph=rng.uniform(0,2*np.pi,N); s=np.sqrt(1-z*z)
    return np.column_stack((s*np.cos(ph),s*np.sin(ph),z))
def spectrum(x,y):
    r=np.hypot(x,y); th=np.arctan2(y,x)
    b=np.empty((len(K),len(MODES)),complex)
    for i,k in enumerate(K):
        for j,m in enumerate(MODES):
            b[i,j]=np.mean(jv(int(m),k*r)*np.exp(-1j*int(m)*th))
    return b
def main():
    # One row per eye and geometric condition. Features are log mean modal
    # amplitude, then detrended against angular order m before PCA.
    raw=[]; meta=[]; parity=[]
    for seed in SEEDS:
      for ap in APERTURES:
       U=dirs(seed,ap)
       for base in BASELINES:
        EL=np.array([-base/2,0.,0.]); ER=np.array([base/2,0.,0.])
        for rad in RADII:
         P=F+rad*U
         for eye,E in enumerate((EL,ER)):
          x,y=project(P,E); b=spectrum(x,y)
          amp=np.mean(np.abs(b),axis=0)
          raw.append(np.log10(np.maximum(amp,1e-30)))
          meta.append((seed,ap,base,float(rad),eye))
          bt=spectrum(-x,-y); parity.append(float(np.max(np.abs(bt-b*((-1.)**MODES)[None,:]))))
    X=np.asarray(raw); meta=np.asarray(meta,dtype=float)
    # Remove per-row affine dependence on m; no Fibonacci labels enter here.
    m=MODES.astype(float); A=np.column_stack([np.ones_like(m),m])
    resid=X-(X@A)@np.linalg.pinv(A.T@A)@A.T
    # Standardize each mode residual before PCA; deterministic sign convention.
    mu=resid.mean(axis=0); sd=resid.std(axis=0); sd[sd<1e-12]=1.
    Z=(resid-mu)/sd
    _,S,Vt=np.linalg.svd(Z,full_matrices=False)
    pcs=Vt[:3].copy()
    for i in range(3):
        j=np.argmax(np.abs(pcs[i]))
        if pcs[i,j]<0: pcs[i]*=-1
    scores=Z@pcs.T
    bits=(scores>=0).astype(int)
    eye_state=bits[:,0]*4+bits[:,1]*2+bits[:,2]
    # Pair left/right by identical condition key and shell.
    lookup={}
    for i,row in enumerate(meta):
        key=tuple(row[:4].tolist())
        lookup.setdefault(key,{})[int(row[4])]=int(eye_state[i])
    pair_states=[]
    for key,v in lookup.items():
        if 0 in v and 1 in v: pair_states.append(8*v[0]+v[1])
    counts=np.bincount(pair_states,minlength=64)
    # Quantizer state association with radial shell: contingency and MI.
    shell_ids=np.array([int(round(k[3]/.1))-1 for k in lookup.keys()])
    ps=np.asarray(pair_states,dtype=int)
    joint=np.zeros((64,13),float)
    for q,r in zip(ps,shell_ids): joint[q,r]+=1
    prob=joint/joint.sum(); pq=prob.sum(axis=1); pr=prob.sum(axis=0)
    mi=0.
    for q in range(64):
      for r in range(13):
       if prob[q,r]>0: mi+=prob[q,r]*np.log2(prob[q,r]/(pq[q]*pr[r]))
    # Split-half state stability on same condition keys: fit PCA globally above,
    # then compare distributions across first/second half of seeds.
    seeds=np.array([k[0] for k in lookup.keys()])
    first=np.isin(seeds,SEEDS[:3]); second=~first
    c1=np.bincount(ps[first],minlength=64); c2=np.bincount(ps[second],minlength=64)
    p1=c1/c1.sum(); p2=c2/c2.sum()
    tv=float(.5*np.abs(p1-p2).sum())
    result={
      "metadata":{"synthetic_model":"calibrated pinhole binocular point-cloud projection","seeds":SEEDS,
        "apertures_deg":APERTURES,"baselines":BASELINES,"radii":RADII.tolist(),
        "directions_per_shell":N,"feature":"per-eye log mean |Fourier-Bessel coefficient| for m=1..13",
        "residualization":"per-eye affine least-squares trend in m removed; standardize modes",
        "quantizer":"PCA on pooled eye residual vectors; sign of first three PC scores gives 3-bit state per eye; Q6 pair=8*left+right",
        "labels_used_in_fit":"none; no Fibonacci/Zeckendorf labels used"},
      "summary":{"paired_conditions":int(len(ps)),"eye_state_count":8,"Q6_state_count":64,
        "Q6_states_occupied":int(np.sum(counts>0)),"Q6_states_missing":np.where(counts==0)[0].tolist(),
        "Q6_state_counts":counts.tolist(),"radial_shell_mutual_information_bits":float(mi),
        "split_half_total_variation_distance":tv,"split_half_occupied_states":[int(np.sum(c1>0)),int(np.sum(c2>0))],
        "pca_singular_values":S[:3].tolist(),"explained_variance_ratio_first3":(S[:3]**2/np.sum(S**2)).tolist()},
      "checks":{"max_retinal_parity_error":max(parity),"passed":max(parity)<1e-10},
      "verdict":{"Q6_quantizer":"EXPLICIT EXPLORATORY DATA-DEPENDENT CONSTRUCTION; not canonical",
        "64_state_coverage":"NUMERIC; report occupancy, no surjectivity claim",
        "Fibonacci_preference":"NOT TESTED; no Fibonacci labels enter fitting",
        "physiological_interpretation":"OPEN","generalization":"OPEN"}}
    out=Path(__file__).resolve().parents[1]/"audits"/"Q6_SPECTRAL_RESIDUAL_Q6_QUANTIZER.json"
    out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
