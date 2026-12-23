#!/usr/bin/env python3
"""T335: exact rational-polynomial derivation of the frozen T333 witness.

The selected T333 matrix entry is a distance between two labelled hinge
points. T324's DAP body origins are precisely the corresponding tetrahedral
edge points. This script traces the fixed labels through the finite incidence
map and proves the squared-distance numerator by integer polynomial algebra;
it does not call Kabsch, SVD, or a numerical optimizer.
"""
from __future__ import annotations
import json
import math
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.audits.t312_stachel_mt_finite_pose import build as mt_build
from scripts.audits.t323_nonlinear_se20_constraint_map import body_local_joint_data
from scripts.audits.t324_mt_frozen_variety_lift import graph_data

LABEL_A = (("panel", (-1, -1, -1)), ("dap", 3))
LABEL_B = (("panel", (1, -1, -1)), ("dap", 5))
ANCHOR_R = 0.25
RAW_TETRA = ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))

def trim(p):
    p = tuple(int(x) for x in p)
    while len(p) > 1 and p[-1] == 0:
        p = p[:-1]
    return p

def add(a,b):
    n=max(len(a),len(b))
    return trim(tuple((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)))

def neg(a):
    return tuple(-x for x in a)

def sub(a,b):
    return add(a,neg(b))

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return trim(out)

def resolve_source_joint(target_label,joints,mapping,target_records):
    target_panel,target_dap=target_label
    inverse_panel={tuple(target):source for source,target in mapping.items()}
    source_panel=inverse_panel[tuple(target_panel[1])]
    mo_edge_to_dap={}
    for dap_id in {rec["dap_id"] for rec in target_records}:
        endpoints=frozenset(rec["panel_id"][1] for rec in target_records if rec["dap_id"]==dap_id)
        if len(endpoints)!=2:
            raise AssertionError("each target DAP must join exactly two panels")
        mo_edge_to_dap[endpoints]=dap_id
    source_joint_to_target_dap={}
    for jidx,joint in enumerate(joints):
        source_panels=[inc[0] for inc in joint["incidences"]]
        mapped_panels=[tuple(mapping[p]) for p in source_panels]
        target_edge=frozenset(mapped_panels)
        if target_edge not in mo_edge_to_dap:
            raise AssertionError(f"source joint {jidx} has no target DAP edge")
        source_joint_to_target_dap[jidx]=mo_edge_to_dap[target_edge]
    matches=[]
    for jidx,joint in enumerate(joints):
        if source_joint_to_target_dap[jidx]!=target_dap:
            continue
        if any(inc[0]==source_panel for inc in joint["incidences"]):
            matches.append(jidx)
    if len(matches)!=1:
        raise AssertionError(f"expected one source joint for {target_label}, got {matches}")
    return matches[0],source_panel

def edge_point_polynomials(joint):
    lo,hi,frac_numeric=joint["edge_fraction_key"]
    if abs(float(frac_numeric)-ANCHOR_R)<1e-8:
        frac=(0,1)
        frac_name="r"
    elif abs(float(frac_numeric)-(1-ANCHOR_R))<1e-8:
        frac=(1,-1)
        frac_name="1-r"
    else:
        raise AssertionError(f"unexpected edge fraction {joint['edge_fraction_key']}")
    one_minus=sub((1,),frac)
    coords=[]
    for k in range(3):
        coords.append(add(tuple(RAW_TETRA[lo][k]*x for x in one_minus),
                          tuple(RAW_TETRA[hi][k]*x for x in frac)))
    return {"lo":int(lo),"hi":int(hi),"fraction":frac_name,
            "coordinate_numerators":[list(x) for x in coords],
            "denominator":"2*sqrt(2)*sqrt(3*r^2-3*r+1)"}

def audit():
    _,target_records=body_local_joint_data(0.5)
    mt_nodes,mt_edges,_,_,mapping,iso_count=graph_data()
    _,joints,_=mt_build(ANCHOR_R)
    if iso_count!=48 or len(mt_edges)!=12 or len(joints)!=12:
        raise AssertionError("T324 incidence graph audit changed")
    ia,pa=resolve_source_joint(LABEL_A,joints,mapping,target_records)
    ib,pb=resolve_source_joint(LABEL_B,joints,mapping,target_records)
    if ia==ib:
        raise AssertionError("frozen labels resolve to the same source joint")
    a=edge_point_polynomials(joints[ia])
    b=edge_point_polynomials(joints[ib])
    diff=[sub(a["coordinate_numerators"][k],b["coordinate_numerators"][k]) for k in range(3)]
    squared=(0,)
    for component in diff:
        squared=add(squared,mul(component,component))
    expected=(0,0,8)
    if trim(squared)!=expected:
        raise AssertionError(f"expected exact numerator 8*r^2, got {squared}")
    observed=math.dist(joints[ia]["point"],joints[ib]["point"])
    q=3*ANCHOR_R*ANCHOR_R-3*ANCHOR_R+1
    predicted=ANCHOR_R/math.sqrt(q)
    if abs(observed-predicted)>2e-12:
        raise AssertionError("floating-point source-point spot check failed")
    return {
        "status":"PASS","frozen_T333_labels":[LABEL_A,LABEL_B],
        "source_joint_indices":[ia,ib],"source_panels":[pa,pb],
        "source_edge_keys":[joints[ia]["edge_fraction_key"],joints[ib]["edge_fraction_key"]],
        "exact_source_points":[a,b],"coordinate_difference_numerators":[list(x) for x in diff],
        "sum_of_squared_coordinate_numerators":list(squared),
        "exact_identity":"sum_k (N_Ak(r)-N_Bk(r))^2 = 8*r^2",
        "common_coordinate_denominator":"2*sqrt(2)*sqrt(q(r))",
        "derived_distance":"r/sqrt(3*r^2-3*r+1)",
        "numeric_spot_check_r":ANCHOR_R,"numeric_observed_distance":observed,
        "numeric_predicted_distance":predicted,"graph_isomorphism_count":iso_count,
        "epistemic_status":"EXACT_INTEGER_POLYNOMIAL_COORDINATE_IDENTITY; EXACT_FIXED_LABEL_INCIDENCE_TRACE; NUMERIC_SPOT_CHECK_ONLY_FOR_FLOAT_IMPLEMENTATION",
        "scope":"This proves the selected scalar distance formula for the two tetrahedral hinge points identified by the fixed T333 labels. It does not prove a global M_O-to-M_T path or connectedness of the full 20-body configuration variety."
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2))
