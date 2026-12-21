#!/usr/bin/env python3
"""T302d: spherical normal-bundle holonomy of the six Vesica-labelled panels.

Unlike the product of full frame changes (which telescopes), this uses the
Levi-Civita connection on S^2: adjacent panel normals are joined by the
shortest great-circle arc, and tangent vectors are parallel-transported along
that arc. The ordered six-edge loop has genuine spherical holonomy.
"""
from __future__ import annotations
import argparse, json, math, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from audits.jitterbug_panel_frames import build_panel_frame_field
from scripts.audit_t302_vesica_triphase_jessen_panels import vesica_phase_panel_map

def unit(v):
    v=np.asarray(v,dtype=float); n=np.linalg.norm(v)
    if n < 1e-12: raise ValueError("zero vector")
    return v/n

def minimal_rotation(a,b):
    """Shortest SO(3) rotation carrying unit a to unit b."""
    a,b=unit(a),unit(b)
    c=float(np.clip(a@b,-1,1))
    v=np.cross(a,b); s=float(np.linalg.norm(v))
    if s < 1e-12:
        if c > 0: return np.eye(3)
        raise ValueError("antipodal normals: shortest geodesic is not unique")
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
    return np.eye(3)+K+K@K*((1-c)/(s*s))

def signed_axis_angle(H,axis):
    axis=unit(axis)
    # H fixes axis; read its oriented action on the orthogonal tangent plane.
    c=float(np.clip((np.trace(H)-1)/2,-1,1))
    s=float(axis @ np.array([H[2,1]-H[1,2],H[0,2]-H[2,0],H[1,0]-H[0,1]])/2)
    return math.atan2(s,c)

def spherical_holonomy(normals):
    ns=[unit(n) for n in normals]
    H=np.eye(3)
    edge_angles=[]
    for i in range(len(ns)):
        a,b=ns[i],ns[(i+1)%len(ns)]
        R=minimal_rotation(a,b)
        H=R@H
        edge_angles.append(math.acos(float(np.clip(a@b,-1,1))))
    angle=signed_axis_angle(H,ns[0])
    orth=float(np.linalg.norm(H.T@H-np.eye(3),ord="fro"))
    det=float(abs(np.linalg.det(H)-1))
    fixed=float(np.linalg.norm(H@ns[0]-ns[0]))
    return {"holonomy_matrix":H.tolist(),"signed_angle_rad":angle,
            "signed_angle_degrees":math.degrees(angle),
            "absolute_angle_degrees":abs(math.degrees(angle)),
            "edge_angles_degrees":[math.degrees(x) for x in edge_angles],
            "SO3_orthogonality_residual":orth,"SO3_determinant_residual":det,
            "base_normal_fixed_residual":fixed}

def audit(ds=0.03):
    field=build_panel_frame_field(ds=ds)
    R=np.asarray(field["rotations"],float)
    labels=[tuple(x) for x in field["labels"]]
    index={x:i for i,x in enumerate(labels)}
    cycle=[tuple(x) for x in vesica_phase_panel_map()["panel_sign_cycle"]]
    samples=sorted(set([0,len(R)//4,len(R)//2,3*len(R)//4,len(R)-1]))
    rows=[]
    for k in samples:
        normals=[R[k,index[e],:,2] for e in cycle]
        h=spherical_holonomy(normals)
        h.update({"path_index":int(k),"path_fraction":float(k/(len(R)-1))})
        rows.append(h)
    angles=[x["signed_angle_degrees"] for x in rows]
    # Adjacent-normal dot products should reproduce the T302 Stachel contact invariant.
    overlaps=[]
    for k in range(len(R)):
        ns=[R[k,index[e],:,2] for e in cycle]
        overlaps.extend(float(ns[i]@ns[(i+1)%6]) for i in range(6))
    target=22.5
    diffs=[abs(abs(a)-target) for a in angles]
    return {
      "audit":"T302D_SPHERICAL_NORMAL_CONNECTION_HOLONOMY",
      "status":"PASS" if max(x["SO3_orthogonality_residual"] for x in rows)<1e-8 and max(x["SO3_determinant_residual"] for x in rows)<1e-8 and max(x["base_normal_fixed_residual"] for x in rows)<1e-8 else "FAIL",
      "connection":"Levi-Civita parallel transport on the unit sphere; each edge is the unique shortest great-circle arc between consecutive oriented panel normals",
      "cycle_panel_labels":[list(x) for x in cycle],
      "path":{"samples":int(len(R)),"parameter":"Gray pseudo-arclength, not physical time","closed_base_loop":False,"closed_fiber_loop":True},
      "normal_contact_invariant":{"target_dot":-1/3,"min_dot":min(overlaps),"max_dot":max(overlaps),"max_abs_residual":max(abs(x+1/3) for x in overlaps)},
      "spherical_holonomy_samples":rows,
      "angle_summary":{"min_signed_degrees":min(angles),"max_signed_degrees":max(angles),"mean_signed_degrees":float(np.mean(angles)),"min_abs_difference_from_22_5_degrees":min(diffs)},
      "pi_over_8":{"target_degrees":22.5,"observed_at_any_checkpoint_within_1e-6":any(x<1e-6 for x in diffs),"interpretation":"A spherical normal-bundle holonomy is geometrically meaningful; it is not the same as the telescoping full-frame product. It is not a closed Jitterbug configuration-space loop because the base path remains open."},
      "tribonacci":{"root_polynomial":"x^3-x^2-x-1","root_approx":1.8392867552141612,"relation_to_holonomy":"not assumed; compare only after holonomy is computed","status":"OPEN"},
      "epistemic":{"Levi_Civita_edge_transport":"EXACT_FORMULA","sampled_spherical_holonomy":"NUMERIC","pi_over_8_identification":"OPEN_UNLESS_NUMERICALLY_MATCHED_AND_GEOMETRICALLY_EXPLAINED","physical_actuator_twist":"OPEN","Tribonacci_coupling":"OPEN"}
    }

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--ds",type=float,default=0.03); p.add_argument("--output",type=Path)
    a=p.parse_args(); r=audit(a.ds); out=json.dumps(r,indent=2)
    if a.output: a.output.write_text(out+"\n",encoding="utf-8")
    print(out)
    if r["status"]!="PASS": raise SystemExit("T302d spherical holonomy audit failed")
if __name__=="__main__": main()
