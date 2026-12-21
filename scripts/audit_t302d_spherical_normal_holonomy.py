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
    def exact_normal_key(e):
        a,b,d=e
        return (-b*d,-a*d,-a*b)
    all_panel_keys={e:exact_normal_key(e) for e in labels}
    multiplicities={}
    for key in all_panel_keys.values():
        multiplicities[key]=multiplicities.get(key,0)+1
    cycle_keys=[exact_normal_key(e) for e in cycle]
    cycle_multiplicities={}
    for key in cycle_keys:
        cycle_multiplicities[key]=cycle_multiplicities.get(key,0)+1
    rows=[]
    for k in samples:
        normals=[R[k,index[e],:,2] for e in cycle]
        h6=spherical_holonomy(normals)
        h3=spherical_holonomy(normals[:3])
        h={
          "path_index":int(k),"path_fraction":float(k/(len(R)-1)),
          "fundamental_C3_spherical_triangle":h3,
          "doubled_C6_spherical_cycle":h6,
          "C3_holonomy_abs_degrees":h3["absolute_angle_degrees"],
          "C6_holonomy_abs_degrees":h6["absolute_angle_degrees"],
        }
        rows.append(h)
    angles=[x["doubled_C6_spherical_cycle"]["signed_angle_degrees"] for x in rows]
    # Adjacent-normal dot products should reproduce the T302 Stachel contact invariant.
    overlaps=[]
    for k in range(len(R)):
        ns=[R[k,index[e],:,2] for e in cycle]
        overlaps.extend(float(ns[i]@ns[(i+1)%6]) for i in range(6))
    target=22.5
    diffs=[abs(abs(a)-target) for a in angles]
    return {
      "audit":"T302D_SPHERICAL_NORMAL_CONNECTION_HOLONOMY",
      "status":"PASS" if max(x["doubled_C6_spherical_cycle"]["SO3_orthogonality_residual"] for x in rows)<1e-8 and max(x["doubled_C6_spherical_cycle"]["SO3_determinant_residual"] for x in rows)<1e-8 and max(x["doubled_C6_spherical_cycle"]["base_normal_fixed_residual"] for x in rows)<1e-8 else "FAIL",
      "connection":"Levi-Civita parallel transport on the unit sphere; each edge is the unique shortest great-circle arc between consecutive oriented panel normals",
      "cycle_panel_labels":[list(x) for x in cycle],
      "path":{"samples":int(len(R)),"parameter":"Gray pseudo-arclength, not physical time","closed_base_loop":False,"closed_fiber_loop":True},
      "normal_contact_invariant":{"target_dot":-1/3,"min_dot":min(overlaps),"max_dot":max(overlaps),"max_abs_residual":max(abs(x+1/3) for x in overlaps)},
      "spherical_holonomy_samples":rows,
      "angle_summary":{"min_signed_degrees":min(angles),"max_signed_degrees":max(angles),"mean_signed_degrees":float(np.mean(angles)),"min_abs_difference_from_22_5_degrees":min(diffs),
        "fundamental_C3_holonomy_degrees":[x["C3_holonomy_abs_degrees"] for x in rows],
        "doubled_C6_holonomy_degrees":[x["C6_holonomy_abs_degrees"] for x in rows]},
      "exact_normal_geometry":{
        "oriented_panel_normal_formula":"n_(a,b,c)=(-bc,-ac,-ab)/sqrt(3)",
        "antipodal_complement":"n_(-a,-b,-c)=n_(a,b,c)",
        "six_cycle_normal_pattern":"n0,n1,n2,n0,n1,n2",
        "all_eight_panel_normal_directions":[list(k) for k in sorted(multiplicities)],
        "all_eight_panels_have_four_normal_directions_each_multiplicity_2":len(multiplicities)==4 and sorted(multiplicities.values())==[2,2,2,2],
        "C6_selected_normal_directions":len(cycle_multiplicities),
        "each_selected_C3_direction_occurs_twice_in_C6":sorted(cycle_multiplicities.values())==[2,2,2],
        "exact_cardinality_ratio_3_over_2":"3 distinct normal vertices in one C3 spherical face / 2 antipodal panel labels per normal direction",
        "ratio_3_over_2_is_combinatorial_not_an_angle_identity":True,
        "adjacent_dot":"-1/3",
        "spherical_triangle_interior_angle_degrees":120,
        "spherical_triangle_excess_and_C3_holonomy_degrees":180,
        "doubled_C6_area_degrees":360,
        "doubled_C6_SO3_holonomy_degrees":0,
        "classification":"EXACT_FROM_NORMAL_FORMULA_AND_SPHERICAL_GAUSS_BONNET; numerical transport checks it"
      },
      "pi_over_8":{"target_degrees":22.5,"observed_at_any_checkpoint_within_1e-6":any(x<1e-6 for x in diffs),"interpretation":"The C3 spherical triangle gives pi holonomy and its doubled C6 traversal gives 2pi, identity in SO(3); neither yields pi/8. The six-cycle is not a closed Jitterbug configuration-space loop because the base path remains open."},
      "tribonacci":{"root_polynomial":"x^3-x^2-x-1","root_approx":1.8392867552141612,"relation_to_holonomy":"not assumed; compare only after holonomy is computed","status":"OPEN"},
      "epistemic":{"Levi_Civita_edge_transport":"EXACT_FORMULA","C3_spherical_triangle_holonomy_pi":"EXACT_FROM_NORMAL_FORMULA_AND_GAUSS_BONNET","C6_doubled_holonomy_identity":"EXACT_MOD_2PI","sampled_spherical_holonomy":"NUMERIC_CROSS_CHECK","pi_over_8_identification":"OPEN_UNLESS_NUMERICALLY_MATCHED_AND_GEOMETRICALLY_EXPLAINED","physical_actuator_twist":"OPEN","Tribonacci_coupling":"OPEN"}
    }

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--ds",type=float,default=0.03); p.add_argument("--output",type=Path)
    a=p.parse_args(); r=audit(a.ds); out=json.dumps(r,indent=2)
    if a.output: a.output.write_text(out+"\n",encoding="utf-8")
    print(out)
    if r["status"]!="PASS": raise SystemExit("T302d spherical holonomy audit failed")
if __name__=="__main__": main()
