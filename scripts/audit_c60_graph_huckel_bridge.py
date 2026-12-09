#!/usr/bin/env python3
"""Pair C60 Stone-Wales dual-curvature spectra with one-orbital Huckel data."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np
from audit_c60_mmff94s_relaxed_coulomb import c60_ideal
from audit_c60_stone_wales import graph_from_bonds, oriented_faces, enumerate_switches
from audit_c60_sw_pi_density import model_metrics
from audit_c60_curvature_dual_spectrum import curvature_spectrum, dual_curvature_data

def audit_bridge():
    xyz,bonds=c60_ideal(); pristine=graph_from_bonds(len(xyz),bonds); faces0=oriented_faces(pristine)
    moves=enumerate_switches(pristine,faces0)
    if len(moves)!=30: raise AssertionError(f"expected 30 labelled SW moves, got {len(moves)}")
    h0=model_metrics(pristine,xyz); h0_gap=h0["H_minus_adjacency_hopping_t_1"]["HOMO_LUMO_gap_over_t"]
    h0_aniso=h0["site_population_covariance"]["anisotropy"]; alphas=[0.0,0.5,1.0,2.0]
    s0={str(a):curvature_spectrum(faces0,a) for a in alphas}; rows=[]
    for i,move in enumerate(moves):
        graph,faces=move["graph"],move["faces"]; hm=model_metrics(graph,xyz)
        gap=hm["H_minus_adjacency_hopping_t_1"]["HOMO_LUMO_gap_over_t"]
        aniso=hm["site_population_covariance"]["anisotropy"]; _,_,a55=dual_curvature_data(faces)
        sm={str(a):curvature_spectrum(faces,a) for a in alphas}; spectral={}
        for a in alphas:
            x=np.asarray(s0[str(a)]["spectrum"]); y=np.asarray(sm[str(a)]["spectrum"])
            spectral[str(a)]={"same_spectrum":bool(np.allclose(x,y,rtol=0,atol=1e-9)),"l2_distance":float(np.linalg.norm(x-y)),"max_abs_difference":float(np.max(np.abs(x-y)))}
        rows.append({"labelled_move":i,"huckel_gap_over_t":gap,"huckel_gap_drop_fraction":float((h0_gap-gap)/h0_gap),"site_population_anisotropy":aniso,"site_population_std":hm["site_population_covariance"]["population_std"],"pentagon_adjacencies":a55,"dual_spectral_distances":spectral})
    ref=rows[0]
    if not all(r["pentagon_adjacencies"]==2 for r in rows): raise AssertionError("expected two shared pentagon edges for this SW family")
    for r in rows[1:]:
        if abs(r["huckel_gap_over_t"]-ref["huckel_gap_over_t"])>1e-10: raise AssertionError("labelled representatives disagree in Huckel gap")
        if abs(r["site_population_anisotropy"]-ref["site_population_anisotropy"])>1e-10: raise AssertionError("labelled representatives disagree in pi anisotropy")
        for a in alphas:
            if r["dual_spectral_distances"][str(a)]["same_spectrum"]: raise AssertionError("pristine and SW dual spectra unexpectedly coincide")
            if abs(r["dual_spectral_distances"][str(a)]["l2_distance"]-ref["dual_spectral_distances"][str(a)]["l2_distance"])>1e-9:
                raise AssertionError("labelled SW representatives have inconsistent spectral distances")
    gap1=ref["huckel_gap_over_t"]
    return {"status":"computed_paired_graph_and_huckel_comparison","scope":"pristine C60 versus one unlabelled pyracylene Stone-Wales postgraph class; 30 labelled flips are symmetry-equivalent representatives",
      "pristine":{"huckel_gap_over_t":h0_gap,"site_population_anisotropy":h0_aniso,"site_population_std":h0["site_population_covariance"]["population_std"],"dual_spectra":s0},
      "stone_wales":{"labelled_moves":len(rows),"unlabelled_postgraph_classes":1,"pentagon_adjacencies":ref["pentagon_adjacencies"],"huckel_gap_over_t":gap1,"huckel_gap_drop_fraction":float((h0_gap-gap1)/h0_gap),"huckel_gap_drop_percent":float(100*(h0_gap-gap1)/h0_gap),"site_population_anisotropy":ref["site_population_anisotropy"],"site_population_std":ref["site_population_std"],"dual_spectral_distances":ref["dual_spectral_distances"],"labelled_move_spreads":{"huckel_gap_over_t":float(max(r["huckel_gap_over_t"] for r in rows)-min(r["huckel_gap_over_t"] for r in rows)),"site_population_anisotropy":float(max(r["site_population_anisotropy"] for r in rows)-min(r["site_population_anisotropy"] for r in rows))}},
      "interpretation":["The dual graph spectrum and Huckel gap both distinguish pristine C60 from this Stone-Wales postgraph.","These are different operators on different spaces: the dual Laplacian with curvature potential is not the pi-electron Hamiltonian.","The 30 labelled moves are one unlabelled graph-isomorphism class, not 30 independent observations; regression across them would be spurious.","The Huckel population tensor uses site populations on fixed ideal nuclear coordinates, not a continuous electron-density tensor.","The 57.9 percent gap reduction is specific to uniform nearest-neighbour one-orbital Huckel with t=1; it is not a DFT gap or experimental prediction."],
      "dft_next_step":{"recommended_protocol":"PBE0/def2-SVP single points on separately MMFF94s-relaxed pristine and SW geometries; neutral singlet; identical convergence thresholds; export real-space density cubes.","status":"not_run","reason":"The current CI does not install or execute a quantum-chemistry DFT engine; no DFT density or energy is claimed."}}

def main():
    p=argparse.ArgumentParser(); p.add_argument("--out",default="c60_stone_wales_audit/graph_huckel_bridge.json"); a=p.parse_args()
    r=audit_bridge(); out=Path(a.out); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8"); print(json.dumps(r,indent=2))
if __name__=="__main__": main()
