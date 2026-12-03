#!/usr/bin/env python3
"""Curvature-decorated face-dual spectral audit for C60 Stone-Wales flips."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
from audit_c60_stone_wales import graph_from_bonds, oriented_faces, enumerate_switches, topology
from audit_c60_mmff94s_relaxed_coulomb import c60_ideal


def dual_curvature_data(faces):
    n=len(faces); edge_to_faces={}
    for i,face in enumerate(faces):
        for u,v in zip(face,face[1:]+face[:1]):
            edge_to_faces.setdefault(tuple(sorted((u,v))),[]).append(i)
    A=np.zeros((n,n),dtype=np.int64)
    for incident in edge_to_faces.values():
        if len(incident)!=2: raise ValueError("each edge must border two faces")
        i,j=incident; A[i,j]+=1; A[j,i]+=1
    sizes=np.asarray([len(f) for f in faces],dtype=np.int64)
    kappa=6-sizes
    if not np.array_equal(A.sum(axis=1),sizes):
        raise AssertionError("dual degree differs from primal face size")
    if int(kappa.sum())!=12: raise AssertionError("curvature sum != 12")
    p=(sizes==5).astype(np.int64)
    return A,kappa,int(p@A@p//2)


def curvature_spectrum(faces,alpha):
    A,kappa,a55=dual_curvature_data(faces)
    L=np.diag(A.sum(axis=1))-A
    H=L.astype(float)+float(alpha)*np.diag(kappa.astype(float))
    eig=np.linalg.eigvalsh(H)
    return {"alpha":float(alpha),"curvature_sum":int(kappa.sum()),
      "curvature_census":{str(int(k)):int(v) for k,v in zip(*np.unique(kappa,return_counts=True))},
      "pentagon_adjacencies":a55,"spectrum":eig.tolist(),"trace":float(np.trace(H))}


def run_audit():
    xyz,bonds=c60_ideal(); g=graph_from_bonds(len(xyz),bonds)
    f0=oriented_faces(g); t0=topology(g,f0)
    expected=(60,90,32,12,20,2)
    observed=(t0["V"],t0["E"],t0["F"],t0["pentagons"],t0["hexagons"],t0["euler"])
    if observed!=expected or set(t0["degrees"])!={3}: raise AssertionError(t0)
    candidates=enumerate_switches(g,f0)
    if len(candidates)!=30: raise AssertionError(f"expected 30 labelled flips, got {len(candidates)}")
    alphas=[0.0,0.5,1.0,2.0]
    baseline={str(a):curvature_spectrum(f0,a) for a in alphas}
    rows=[]
    for i,c in enumerate(candidates):
        h,faces=c["graph"],c["faces"]; t=topology(h,faces)
        got=(t["V"],t["E"],t["F"],t["pentagons"],t["hexagons"],t["euler"])
        if got!=expected or set(t["degrees"])!={3}: raise AssertionError((i,t))
        rows.append({"index":i,"switch":{k:v for k,v in c.items() if k not in ("graph","faces")},
                     "spectra":{str(a):curvature_spectrum(faces,a) for a in alphas}})
    for a in alphas:
        ref=np.asarray(rows[0]["spectra"][str(a)]["spectrum"])
        for row in rows[1:]:
            if not np.allclose(ref,row["spectra"][str(a)]["spectrum"],rtol=0,atol=1e-9):
                raise AssertionError(f"SW spectra differ among labelled flips at alpha={a}")
    separation={}
    for a in alphas:
        x=np.asarray(baseline[str(a)]["spectrum"])
        y=np.asarray(rows[0]["spectra"][str(a)]["spectrum"])
        separation[str(a)]={"same_spectrum":bool(np.allclose(x,y,rtol=0,atol=1e-9)),
          "max_abs_eigenvalue_difference":float(np.max(np.abs(x-y))),
          "l2_eigenvalue_difference":float(np.linalg.norm(x-y))}
    return {"status":"computed_curvature_dual_spectrum_audit","starting_topology":t0,
      "admissible_labelled_flips":len(candidates),"alphas":alphas,"baseline":baseline,
      "representative_sw":rows[0],"all_30_candidate_spectra_equal_within_1e-9":True,
      "baseline_vs_sw_spectral_comparison":separation,
      "interpretation":["Curvature sum 12 is an exact Euler-cubicity identity.",
        "The decorated dual spectrum is invariant under relabelling, but is not a complete graph-isomorphism invariant.",
        "Equality across the 30 labelled flips is a numerical observation consistent with their one symmetry orbit.",
        "A graph spectrum alone does not establish an energetic or electronic response."]}


def main():
    p=argparse.ArgumentParser(); p.add_argument("--out-dir",default="c60_curvature_spectrum_audit")
    a=p.parse_args(); out=Path(a.out_dir); out.mkdir(parents=True,exist_ok=True)
    report=run_audit()
    (out/"curvature_dual_spectrum.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))

if __name__=="__main__": main()
