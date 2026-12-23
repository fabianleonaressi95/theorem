#!/usr/bin/env python3
"""Finite Stachel M_O joint-transform and open-path Spin(3) audit."""
from __future__ import annotations
import json, math, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration

def rotation_angle(R):
    return float(math.acos(np.clip((np.trace(R)-1.0)/2.0, -1.0, 1.0)))

def matrix_to_quaternion(R):
    tr=float(np.trace(R))
    if tr>0:
        s=2*math.sqrt(tr+1.0)
        q=np.array([.25*s,(R[2,1]-R[1,2])/s,(R[0,2]-R[2,0])/s,(R[1,0]-R[0,1])/s])
    elif R[0,0]>R[1,1] and R[0,0]>R[2,2]:
        s=2*math.sqrt(1+R[0,0]-R[1,1]-R[2,2])
        q=np.array([(R[2,1]-R[1,2])/s,.25*s,(R[0,1]+R[1,0])/s,(R[0,2]+R[2,0])/s])
    elif R[1,1]>R[2,2]:
        s=2*math.sqrt(1+R[1,1]-R[0,0]-R[2,2])
        q=np.array([(R[0,2]-R[2,0])/s,(R[0,1]+R[1,0])/s,.25*s,(R[1,2]+R[2,1])/s])
    else:
        s=2*math.sqrt(1+R[2,2]-R[0,0]-R[1,1])
        q=np.array([(R[1,0]-R[0,1])/s,(R[0,2]+R[2,0])/s,(R[1,2]+R[2,1])/s,.25*s])
    return q/np.linalg.norm(q)

def qmul(a,b):
    w,x,y,z=a; W,X,Y,Z=b
    return np.array([w*W-x*X-y*Y-z*Z,
        w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W])

def pose_and_records(t):
    return configuration(float(t))

def local_signature(records):
    return np.asarray([np.concatenate((
        np.asarray(r["panel_local_point"],float),
        np.asarray(r["panel_local_axis"],float),
        np.asarray(r["dap_local_point"],float),
        np.asarray(r["dap_local_axis"],float))) for r in records])

def audit_local_joint_geometry(records):
    by_dap={}; by_panel={}
    for r in records:
        by_dap.setdefault(r["dap_id"],[]).append(r)
        by_panel.setdefault(r["panel_id"],[]).append(r)
    edge_err=axis_err=0.0
    for rs in by_panel.values():
        pts=[np.asarray(r["panel_local_point"]) for r in rs]
        axes=[np.asarray(r["panel_local_axis"]) for r in rs]
        for i in range(3):
            for j in range(i+1,3):
                edge_err=max(edge_err,abs(float(np.linalg.norm(pts[i]-pts[j]))-1.0))
        for axis in axes:
            axis_err=max(axis_err,float(np.linalg.norm(axis-np.array([0.,0.,1.]))))
    dap_angle_err=dap_origin_err=0.0
    for rs in by_dap.values():
        assert len(rs)==2
        p0=np.asarray(rs[0]["dap_local_point"]); p1=np.asarray(rs[1]["dap_local_point"])
        dap_origin_err=max(dap_origin_err,float(np.linalg.norm(p0)),float(np.linalg.norm(p1)))
        u0=np.asarray(rs[0]["dap_local_axis"]); u0=u0/np.linalg.norm(u0)
        u1=np.asarray(rs[1]["dap_local_axis"]); u1=u1/np.linalg.norm(u1)
        dap_angle_err=max(dap_angle_err,abs(float(u0@u1)-1.0/3.0))
    return {"panel_face_links":len(by_panel),"binary_DAP_links":len(by_dap),
        "revolute_joint_records":len(records),
        "max_panel_local_edge_length_error":edge_err,
        "max_panel_local_axis_error":axis_err,
        "max_DAP_local_joint_origin_error":dap_origin_err,
        "max_DAP_local_axis_dot_error_from_1_over_3":dap_angle_err}

def continuous_spin_lifts(sample_count):
    ts=np.linspace(1e-6,1.0-1e-6,sample_count)
    poses0,_=pose_and_records(ts[0])
    body_ids=sorted(poses0,key=lambda x:(x[0],x[1]))
    qtot={b:np.array([1.,0.,0.,0.]) for b in body_ids}
    initial={b:poses0[b] for b in body_ids}
    previous={b:poses0[b][1] for b in body_ids}
    for t in ts[1:]:
        poses,_=pose_and_records(t)
        for b in body_ids:
            R=poses[b][1]
            dq=matrix_to_quaternion(R@previous[b].T)
            if dq[0]<0: dq=-dq
            qtot[b]=qmul(dq,qtot[b]); qtot[b]/=np.linalg.norm(qtot[b])
            previous[b]=R
    final,_=pose_and_records(ts[-1])
    panels=[]; daps=[]
    for b in body_ids:
        o0,R0=initial[b]; o1,R1=final[b]
        rec={"body":[b[0],list(b[1]) if b[0]=="panel" else b[1]],
            "endpoint_quaternion_lift":qtot[b].tolist(),
            "endpoint_rotation_angle_rad":rotation_angle(R1@R0.T),
            "origin_displacement":float(np.linalg.norm(o1-o0))}
        (panels if b[0]=="panel" else daps).append(rec)
    return {"parameter_interval":[float(ts[0]),float(ts[-1])],"samples":sample_count,
        "panel_links":panels,"DAP_links":daps,
        "max_panel_endpoint_angle_error_from_2pi_over_3":max(abs(r["endpoint_rotation_angle_rad"]-2*math.pi/3) for r in panels),
        "max_panel_origin_displacement":max(r["origin_displacement"] for r in panels),
        "max_DAP_endpoint_rotation_angle":max(r["endpoint_rotation_angle_rad"] for r in daps),
        "min_DAP_origin_displacement":min(r["origin_displacement"] for r in daps),
        "max_DAP_origin_displacement":max(r["origin_displacement"] for r in daps)}

def audit(sample_count=2401):
    ts=np.linspace(1e-6,1.0-1e-6,sample_count)
    _,ref_records=pose_and_records(.5)
    ref=local_signature(ref_records)
    maxres=0.0; count_error=0
    for t in ts:
        _,records=pose_and_records(t)
        sig=local_signature(records)
        count_error=max(count_error,abs(len(records)-len(ref)))
        maxres=max(maxres,float(np.max(np.abs(sig-ref))))
    geometry=audit_local_joint_geometry(ref_records)
    spin=continuous_spin_lifts(sample_count)
    assert len(ref_records)==24 and count_error==0
    assert maxres<2e-10,maxres
    assert geometry["panel_face_links"]==8 and geometry["binary_DAP_links"]==12
    assert geometry["revolute_joint_records"]==24
    assert max(geometry[k] for k in (
        "max_panel_local_edge_length_error","max_panel_local_axis_error",
        "max_DAP_local_joint_origin_error","max_DAP_local_axis_dot_error_from_1_over_3"))<2e-10
    assert spin["max_panel_endpoint_angle_error_from_2pi_over_3"]<2e-5
    assert spin["max_panel_origin_displacement"]<2e-10
    assert spin["max_DAP_endpoint_rotation_angle"]<2e-5
    assert abs(spin["min_DAP_origin_displacement"]-1.0)<2e-5
    assert abs(spin["max_DAP_origin_displacement"]-1.0)<2e-5
    return {"status":"PASS","model":"20-body Stachel HEUREKA octahedral branch M_O",
        "finite_joint_compatibility":{"reference_configuration_t":.5,"sample_count":sample_count,
            "max_fixed_body_local_joint_transform_residual":maxres,**geometry,
            "interpretation":"All 24 revolute attachment points and axis directions are constant in both incident body frames along the sampled M_O path."},
        "spin_lift":spin,
        "closure_classification":{"full_labeled_20_body_pose_path_is_closed":False,
            "reason":"Each panel returns to its centroid with a 120-degree material-frame rotation; each DAP frame returns to the same orientation but its intersection-point origin moves by one unit.",
            "closed_loop_spin_holonomy":"NOT_DEFINED_FOR_THIS_OPEN_FULL_LINKAGE_PATH",
            "isolated_panel_2pi_monodromy":"NOT_TRANSFERRED_TO_THE_FULL_STACHEL_M_O_LINKAGE"},
        "epistemic_status":{"finite_revolute_joint_compatibility":"NUMERICALLY_VERIFIED_FROM_ANALYTIC_STACHEL_POSE_CURVE",
            "local_joint_geometry":"EXACT_FROM_BODY_FRAME_CONSTRUCTION; NUMERICALLY_CHECKED",
            "individual_body_open_path_SU2_lifts":"NUMERICALLY_TRACKED",
            "full_linkage_closed_loop_holonomy":"OPEN_NOT_APPLICABLE_TO_M_O_INTERVAL_ENDPOINTS",
            "physical_CAD_and_dynamics":"OPEN"}}

if __name__=="__main__":
    result=audit()
    print("T312 finite Stachel M_O joint-transform / Spin lift audit: PASS")
    for key,value in result.items(): print(f"{key}: {value}")
