#!/usr/bin/env python3
"""Controlled synthetic binocular fusion/disparity stress diagnostics.

Regime labels are artificial latent-disparity bands, not clinical categories.
The operator is fitted only on the training partition of the earlier synthetic
depth benchmark; stress trials are evaluation-only.
"""
from __future__ import annotations
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import audit_q6_d6_sheaf_benchmark as base
from src.q6_learned_binocular_sheaf import fit_direction_shared_restrictions, learned_sheaf_laplacian
from src.q6_weitzenbock import block_bochner_weitzenboeck

SEED, N_PER_CLASS, N_OBS, NOISE = 20261220, 600, 24, 0.008
REG_GRID = (0.05, 0.2, 0.5, 1.0, 2.0)
BANDS = {"fusion_like": (0.0, 0.025), "fusible_disparity_like": (0.045, 0.095),
         "nonfusion_like": (0.145, 0.215)}

def auc_positive(scores, positive):
    s, p = np.asarray(scores, float), np.asarray(positive, bool)
    n1, n0 = int(p.sum()), int((~p).sum())
    if not n1 or not n0: return None
    order = np.argsort(s, kind="mergesort"); ranks = np.empty(len(s), float); i = 0
    while i < len(order):
        j = i+1
        while j < len(order) and s[order[j]] == s[order[i]]: j += 1
        ranks[order[i:j]] = 0.5*(i+1+j); i = j
    return float((ranks[p].sum()-n1*(n1+1)/2)/(n1*n0))

def trial(rng, band, frames):
    hc, vc = rng.uniform(-.25,.25), rng.uniform(-.16,.16)
    mag, ang = rng.uniform(*band), rng.uniform(0, 2*np.pi)
    dh, dv = mag*np.cos(ang), mag*np.sin(ang)
    hl, hr, vl, vr = hc-dh/2, hc+dh/2, vc-dv/2, vc+dv/2
    h_l, v_l = hl+rng.normal(0,NOISE,N_OBS), vl+rng.normal(0,NOISE,N_OBS)
    h_r, v_r = hr+rng.normal(0,NOISE,N_OBS), vr+rng.normal(0,NOISE,N_OBS)
    q = 8*base.zone_vec(h_l,v_l)+base.zone_vec(h_r,v_r)
    hmid, vmid, d_h, d_v = .5*(h_l+h_r), .5*(v_l+v_r), h_r-h_l, v_r-v_l
    x = np.zeros((64,2)); distort=[]
    for state in np.unique(q):
        m=q==state; fh,fv=frames[int(state)]
        transported=base.transport_batch(hmid[m],vmid[m],d_h[m],d_v[m],fh,fv)
        x[int(state)]=transported.mean(axis=0)
        distort.extend(np.linalg.norm(transported-np.column_stack((d_h[m],d_v[m])),axis=1))
    rl, rr = base.rays(h_l,v_l), base.rays(h_r,v_r)
    geo=np.arccos(np.clip(np.sum(rl*rr,axis=1),-1,1))
    return x.reshape(128), float(np.median(geo)), float(np.mean(distort))

def main():
    rng=np.random.default_rng(SEED)
    records, skipped=base.build_dataset()
    order=np.random.default_rng(base.SEED+1).permutation(len(records))
    nt,nv=int(.70*len(records)),int(.15*len(records))
    train,val=order[:nt],order[nt:nt+nv]
    frames,covered,_=base.fit_state_frames(records,train)
    X=base.build_features(records,frames)
    y=np.log(np.asarray([r["target_z"] for r in records]))
    best=None
    for reg in REG_GRID:
        p=fit_direction_shared_restrictions(X,train,regularization=reg)
        L=learned_sheaf_laplacian(p); tau=.9/float(np.linalg.eigvalsh(L)[-1])
        XF=X@(np.eye(128)-tau*L).T
        model=base.ridge_fit(XF[train],y[train],.01)
        rmse=float(np.sqrt(np.mean((base.ridge_predict(model,XF[val])-y[val])**2)))
        if best is None or rmse<best[0]: best=(rmse,reg,L)
    _,selected_reg,L=best
    split=block_bochner_weitzenboeck(L,2)
    spherical=base.laplacian_matrix(__import__("src.q6_d6_binocular",fromlist=["build_spherical_q6_sheaf"]).build_spherical_q6_sheaf(frames))
    sphsplit=block_bochner_weitzenboeck(spherical,2)
    rows=[]
    for label,band in BANDS.items():
        for _ in range(N_PER_CLASS):
            x,g,t=trial(rng,band,frames)
            rows.append({"label":label,"geodesic_disparity":g,"transport_distortion":t,
                         "sheaf_residual_energy":float(x@L@x),
                         "forman_signed_energy":float(x@split.forman@x),
                         "forman_absolute_block_energy":float(sum(abs(float(x[2*i:2*i+2]@b@x[2*i:2*i+2])) for i,b in enumerate(split.forman_blocks)))})
    metrics=("geodesic_disparity","transport_distortion","sheaf_residual_energy","forman_signed_energy","forman_absolute_block_energy")
    summary={}
    for label in BANDS:
        rr=[r for r in rows if r["label"]==label]
        summary[label]={"n":len(rr),**{m+"_median":float(np.median([r[m] for r in rr])) for m in metrics}}
    positive=[r["label"]=="nonfusion_like" for r in rows]
    report={"status":"NUMERIC_CONTROLLED_SYNTHETIC_DIAGNOSTIC",
      "protocol":{"seed":SEED,"trials_per_regime":N_PER_CLASS,"observations_per_trial":N_OBS,"noise_sigma_rad":NOISE,
        "regime_bands_rad":BANDS,"regime_definition":"artificial latent disparity magnitude bands; not clinical thresholds",
        "operator_fit":"12-parameter direction-shared restrictions on prior benchmark training rows only",
        "validation_selected_regularization":selected_reg,"stress_trials_used_for_fit":0,"training_states_observed":int(covered)},
      "q6":{"vertices":64,"edges":192,"partition":[1,7,7,49]},
      "class_medians":summary,
      "nonfusion_vs_other_auc":{m:auc_positive([r[m] for r in rows],positive) for m in metrics},
      "operator":{"laplacian_min_eigenvalue":float(np.linalg.eigvalsh(L)[0]),
        "bochner_min_eigenvalue":split.bochner_min_eigenvalue,
        "decomposition_reconstruction_error":split.reconstruction_error,
        "forman_frobenius_norm":float(np.linalg.norm(split.forman,"fro")),
        "forman_nonzero_vertex_blocks":int(sum(np.linalg.norm(b,"fro")>1e-9 for b in split.forman_blocks)),
        "spherical_control_forman_frobenius_norm":float(np.linalg.norm(sphsplit.forman,"fro"))},
      "epistemic_limits":{"clinical_classes":"NOT_MODELED","psychophysical_fusion_limits":"NOT_ESTIMATED",
        "human_eye_tracking":"NOT_USED","neural_data":"NOT_USED","physiological_claim":"NOT_MADE",
        "49_sector_mechanism":"NOT_ESTABLISHED",
        "auc_warning":"Labels are defined by latent disparity bands; AUC is a simulation sanity check, not biological evidence.",
        "forman_warning":"Forman energy is operator-dependent combinatorial data, not ocular curvature."}}
    if split.reconstruction_error>1e-8 or split.bochner_min_eigenvalue < -1e-8 or np.linalg.eigvalsh(L)[0] < -1e-8: raise AssertionError("PSD/decomposition audit failed")
    if np.linalg.norm(sphsplit.forman,"fro")>1e-8: raise AssertionError("orthogonal spherical control should have F=0")
    out=Path(__file__).resolve().parents[1]/"audits"/"Q6_D6_BINOCULAR_FUSION_DIAGNOSTICS.json"
    out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print(json.dumps(report,indent=2,sort_keys=True))

if __name__=="__main__": main()
