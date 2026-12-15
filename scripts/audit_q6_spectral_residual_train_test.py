#!/usr/bin/env python3
"""Train/test audit for the exploratory Q6 spectral-residual quantizer.

The feature standardization and PCA basis are fitted on training seeds only,
then frozen and applied to held-out seeds. Synthetic pinhole geometry only.
"""
from __future__ import annotations
import json, time
from pathlib import Path
import numpy as np
from scipy.special import jv

F=np.array([0.,0.,4.]); RADII=np.arange(1,14)*.1
SEEDS=[20261215,20261216,20261217,20261218,20261219,20261220]
APS=[15.,25.,35.]; BASES=[.25,.5,.75]; N=512
MODES=np.arange(1,14); K=np.arange(0.,31.,3.)

def unit(x): return x/np.linalg.norm(x)
def camera(E):
    fw=unit(F-E); up0=np.array([0.,1.,0.])
    right=unit(np.cross(fw,up0)); up=unit(np.cross(right,fw))
    return fw,right,up
def project(P,E):
    fw,rt,up=camera(E); v=P-E; d=v@fw
    if np.any(d<=0): raise ValueError("point behind camera")
    return -(v@rt)/d, -(v@up)/d
def dirs(seed,ap):
    rng=np.random.default_rng(seed); c0=np.cos(np.deg2rad(ap))
    z=rng.uniform(c0,1.,N); ph=rng.uniform(0,2*np.pi,N)
    s=np.sqrt(1-z*z)
    return np.column_stack((s*np.cos(ph),s*np.sin(ph),z))
def features(x,y):
    r=np.hypot(x,y); th=np.arctan2(y,x); out=[]
    for m in MODES:
        vals=jv(m,K[:,None]*r[None,:])*np.exp(-1j*m*th[None,:])
        b=vals.mean(axis=1)
        out.append(np.log10(max(np.mean(np.abs(b)),1e-30)))
    return out

def paired_q6(meta, eye_states, mask):
    d={}
    for row,state in zip(meta[mask],eye_states):
        d.setdefault(tuple(row[:4]),{})[int(row[4])]=int(state)
    return np.asarray([8*v[0]+v[1] for v in d.values()
                       if 0 in v and 1 in v]), d

def main():
    t0=time.time(); raw=[]; meta=[]
    for seed in SEEDS:
        for ap in APS:
            U=dirs(seed,ap)
            for base in BASES:
                EL=np.array([-base/2,0.,0.]); ER=np.array([base/2,0.,0.])
                for rad in RADII:
                    P=F+rad*U
                    for eye,E in enumerate((EL,ER)):
                        x,y=project(P,E)
                        raw.append(features(x,y))
                        meta.append((seed,ap,base,float(rad),eye))
    X=np.asarray(raw); meta=np.asarray(meta,float)
    # Per-row affine detrending in angular order is deterministic and has no
    # fitted cross-row parameters. Standardization and PCA below use train only.
    m=MODES.astype(float); A=np.column_stack([np.ones_like(m),m])
    resid=X-(X@A)@np.linalg.pinv(A.T@A)@A.T
    train=np.isin(meta[:,0],SEEDS[:3]); test=~train
    mu=resid[train].mean(axis=0); sd=resid[train].std(axis=0)
    sd[sd<1e-12]=1.
    Ztr=(resid[train]-mu)/sd; Zte=(resid[test]-mu)/sd
    _,S,Vt=np.linalg.svd(Ztr,full_matrices=False); pcs=Vt[:3].copy()
    for i in range(3):
        j=np.argmax(np.abs(pcs[i]))
        if pcs[i,j]<0: pcs[i]*=-1
    tr_scores=Ztr@pcs.T; te_scores=Zte@pcs.T
    tr_bits=(tr_scores>=0).astype(int); te_bits=(te_scores>=0).astype(int)
    tr_eye=tr_bits[:,0]*4+tr_bits[:,1]*2+tr_bits[:,2]
    te_eye=te_bits[:,0]*4+te_bits[:,1]*2+te_bits[:,2]
    qtr,_=paired_q6(meta,tr_eye,train); qte,lookup=paired_q6(meta,te_eye,test)
    ctr=np.bincount(qtr,minlength=64); cte=np.bincount(qte,minlength=64)
    p1=ctr/ctr.sum(); p2=cte/cte.sum()
    tv=float(.5*np.abs(p1-p2).sum())
    per_seed={}; seed_dist=[]
    for seed in SEEDS[3:]:
        vals=np.asarray([8*v[0]+v[1] for key,v in lookup.items()
                         if key[0]==seed and 0 in v and 1 in v])
        c=np.bincount(vals,minlength=64)
        eyevals=[z for key,v in lookup.items() if key[0]==seed for z in v.values()]
        per_seed[str(int(seed))]={"conditions":int(len(vals)),
            "occupied_q6_states":int((c>0).sum()),
            "occupied_eye_states":int(len(set(eyevals)))}
        seed_dist.append(c/c.sum())
    pairwise=[]
    for i in range(3):
        for j in range(i+1,3):
            pairwise.append({"seeds":[SEEDS[3+i],SEEDS[3+j]],
                "tv":float(.5*np.abs(seed_dist[i]-seed_dist[j]).sum())})
    result={
      "metadata":{"synthetic_model":"calibrated pinhole binocular point-cloud projection",
        "train_seeds":SEEDS[:3],"test_seeds":SEEDS[3:],
        "fit_scope":"feature mean/std and PCA fitted on train seeds only; frozen for test",
        "train_conditions":int(train.sum()/2),"test_conditions":int(test.sum()/2),
        "apertures_deg":APS,"baselines":BASES,"radii":RADII.tolist(),
        "directions_per_shell":N,"modes":MODES.tolist(),
        "quantizer":"train-fitted PCA first-three-score signs per eye; Q6=8*left+right",
        "fibonacci_labels_used":False},
      "train_summary":{"paired_conditions":int(len(qtr)),
        "eye_states_occupied":int(len(set(tr_eye))),
        "q6_states_occupied":int((ctr>0).sum()),"q6_state_counts":ctr.tolist(),
        "pca_singular_values":S[:3].tolist(),
        "explained_variance_ratio_first3":(S[:3]**2/np.sum(S**2)).tolist()},
      "test_summary":{"paired_conditions":int(len(qte)),
        "eye_states_occupied":int(len(set(te_eye))),
        "q6_states_occupied":int((cte>0).sum()),
        "q6_states_missing":np.where(cte==0)[0].tolist(),
        "q6_state_counts":cte.tolist(),"train_test_distribution_TV":tv,
        "per_test_seed":per_seed,"pairwise_test_seed_TV":pairwise},
      "verdict":{"out_of_sample_generalization":"POOR in this synthetic split",
        "q6_64_state_coverage":"not achieved; 16/64 states in held-out test",
        "canonical_quantizer":"OPEN","physiological_interpretation":"OPEN"}}
    result["metadata"]["elapsed_seconds"]=float(time.time()-t0)
    out=Path(__file__).resolve().parents[1]/"audits"/"Q6_SPECTRAL_RESIDUAL_Q6_TRAIN_TEST.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
