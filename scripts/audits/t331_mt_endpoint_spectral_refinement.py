#!/usr/bin/env python3
"""T331: refine the M_T endpoint spectral approach without extrapolating a proof."""
from __future__ import annotations
import json, sys
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))
from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t324_mt_frozen_variety_lift import audit_one_r, graph_data
from scripts.audits.t327_pseudo_arclength_frozen_variety import make_chart,residual_y,central_jacobian,null_tangent
from scripts.audits.t329_mt_distance_singular_monitor import align_global_gauge

SAMPLES=(0.49,0.495,0.4975,0.499,0.4995,0.4999)
TOL=2e-8
EXPECTED_RANK=113

def audit():
    body_ids,records=body_local_joint_data(0.5)
    nodes,edges,cube_nodes,cube_edges,mapping,iso_count=graph_data()
    anchor_result=audit_one_r(SAMPLES[0],body_ids,records,mapping,nodes,edges,True)
    anchor=anchor_result["_aligned_poses"][body_ids[0]]
    rows=[]
    for r in SAMPLES:
        lifted=audit_one_r(r,body_ids,records,mapping,nodes,edges,True)
        poses=align_global_gauge(lifted["_aligned_poses"],body_ids,anchor)
        _,_,_,expand,y=make_chart(poses,body_ids)
        F=residual_y(y,expand,body_ids,records)
        J=central_jacobian(lambda z: residual_y(z,expand,body_ids,records),y)
        tangent,rank,singular=null_tangent(J)
        rows.append({
            "r":r,"constraint_inf_norm":float(np.linalg.norm(F,np.inf)),
            "jacobian_shape":list(J.shape),"rank":int(rank),
            "nullity":int(J.shape[1]-rank),
            "smallest_retained_singular_value":float(singular[-2]),
            "smallest_singular_value":float(singular[-1]),
            "condition_proxy":float(singular[0]/max(singular[-2],1e-300)),
        })
    monotone=all(rows[i+1]["smallest_retained_singular_value"] < rows[i]["smallest_retained_singular_value"] for i in range(len(rows)-1))
    passed=(len(rows)==len(SAMPLES) and all(q["rank"]==EXPECTED_RANK and q["constraint_inf_norm"]<TOL for q in rows) and monotone)
    return {
      "status":"PASS" if passed else "FAIL",
      "task":"T331 M_T endpoint refined singular-spectrum audit",
      "samples":rows,
      "strictly_decreasing_smallest_retained_singular_value":monotone,
      "interpretation":"Numerical evidence of spectral softening along the sampled interior M_T parameter sequence only. No endpoint rank statement is inferred by extrapolation; no global component connection or complete singular-stratum classification is proved.",
      "epistemic_status":"NUMERIC_ENDPOINT_SPECTRAL_TREND_ON_FINITE_INTERIOR_SAMPLES; EXACT_ENDPOINT_AND_GLOBAL_CONNECTIVITY_REQUIRE_SEPARATE_CERTIFICATES"
    }
if __name__=="__main__":
    result=audit()
    print(json.dumps(result,indent=2))
    if result["status"]!="PASS": raise SystemExit("T331 endpoint spectral refinement failed")
