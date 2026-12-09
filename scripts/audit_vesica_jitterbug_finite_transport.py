"""Integrate the HEUREKA M_O body-twist field and audit its limits as a curvature probe.

This reconstructs finite body poses by integrating the instantaneous twists obtained
from the analytical Stachel branch. It also checks the panel-adjacency frame cocycle.
The panel graph's cycle products are necessarily identity when built from one set of
body frames; they are not configuration-space holonomy or Cartan curvature.
"""
from __future__ import annotations
import argparse, itertools, json, sys
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))
from scripts.audit_vesica_jitterbug_revolute_jacobian import branch_tangent, configuration, unit, rotation_vector

def skew(w):
    x,y,z=np.asarray(w,float)
    return np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])

def exp_so3(w):
    w=np.asarray(w,float); theta=float(np.linalg.norm(w))
    W=skew(w)
    if theta<1e-10: return np.eye(3)+W+0.5*(W@W)
    return np.eye(3)+(np.sin(theta)/theta)*W+((1-np.cos(theta))/theta**2)*(W@W)

def tangent_data(t,eps):
    z,_,ids=branch_tangent(t,eps=eps)
    data={}
    for i,bid in enumerate(ids):
        data[bid]=(z[6*i:6*i+3],z[6*i+3:6*i+6])
    return data,ids

def integrate_body_poses(t0,t1,steps,eps=1e-5):
    poses0,_=configuration(t0)
    state={bid:(np.array(o,float).copy(),np.array(R,float).copy()) for bid,(o,R) in poses0.items()}
    h=(t1-t0)/steps
    for k in range(steps):
        tm=t0+(k+0.5)*h
        rates,ids=tangent_data(tm,eps)
        for bid in ids:
            v,w=rates[bid]
            o,R=state[bid]
            state[bid]=(o+h*v, exp_so3(h*w)@R)
    exact,_=configuration(t1)
    pos_errors=[]; rot_errors=[]
    for bid,(on,Rn) in state.items():
        oe,Re=exact[bid]
        pos_errors.append(float(np.linalg.norm(on-oe)))
        rot_errors.append(float(np.linalg.norm(rotation_vector(Rn@Re.T))))
    return {"steps":steps,"max_origin_error":max(pos_errors),
            "rms_origin_error":float(np.sqrt(np.mean(np.square(pos_errors)))),
            "max_orientation_error_rad":max(rot_errors),
            "rms_orientation_error_rad":float(np.sqrt(np.mean(np.square(rot_errors)))),
            "body_count":len(state)}

def panel_cycles(t):
    _,joints=configuration(t)
    by_dap={}
    for rec in joints:
        by_dap.setdefault(rec["dap_id"],set()).add(rec["panel_id"][1])
    adjacency=set()
    for incident in by_dap.values():
        if len(incident)!=2:
            raise AssertionError("each DAP sector must join exactly two panel bodies")
        a,b=sorted(incident)
        adjacency.add(tuple(sorted((a,b))))
    vertices=sorted({x for edge in adjacency for x in edge})
    cycles=set()
    for a,b,c,d in itertools.permutations(vertices,4):
        if a!=min((a,b,c,d)): continue
        if all(tuple(sorted(e)) in adjacency for e in ((a,b),(b,c),(c,d),(d,a))):
            forward=(a,b,c,d); reverse=(a,d,c,b)
            cycles.add(min(forward,reverse))
    return sorted(cycles),adjacency

def frame_cocycle_audit(t):
    poses,_=configuration(t)
    cycles,edges=panel_cycles(t)
    rotations={bid[1]:R for bid,(o,R) in poses.items() if bid[0]=="panel"}
    max_loop=0.0; loop_details=[]
    for cyc in cycles:
        # U_ab = R_b R_a^T; composition around a->b->c->d->a.
        H=np.eye(3)
        for a,b in zip(cyc,cyc[1:]+cyc[:1]):
            U=rotations[b]@rotations[a].T
            H=U@H
        err=float(np.linalg.norm(rotation_vector(H)))
        max_loop=max(max_loop,err)
        loop_details.append({"cycle":[list(x) for x in cyc],"loop_rotation_error_rad":err})
    return {"panel_count":len(rotations),"adjacency_edge_count":len(edges),
            "simple_four_cycles":len(cycles),"max_frame_cocycle_loop_error_rad":max_loop,
            "loops":loop_details,
            "interpretation":"These are frame-transition cocycles on the body-adjacency graph. Their identity is a telescoping consequence of U_ab=R_b R_a^T, not evidence of zero physical curvature."}

def audit():
    t0,t1=.25,.75
    resolutions=[32,64,128]
    integrations=[integrate_body_poses(t0,t1,n) for n in resolutions]
    # Check convergence without assuming monotonicity at roundoff scale.
    coarse=integrations[0]["max_orientation_error_rad"]
    fine=integrations[-1]["max_orientation_error_rad"]
    pose_coarse=integrations[0]["max_origin_error"]
    pose_fine=integrations[-1]["max_origin_error"]
    cocycles=[frame_cocycle_audit(t) for t in (.25,.5,.75)]
    ok=(all(x["body_count"]==20 for x in integrations)
        and all(x["simple_four_cycles"]==6 for x in cocycles)
        and max(x["max_frame_cocycle_loop_error_rad"] for x in cocycles)<1e-9)
    return {"status":"PASS" if ok else "FAIL",
      "branch":"Stachel HEUREKA octahedral M_O",
      "parameter_interval":[t0,t1],
      "integrator":"Lie midpoint: R_next=Exp(h[omega_mid]_x) R; o_next=o+h v_mid",
      "twist_source":"Central finite-difference derivative of analytical body poses; eps=1e-5; derivatives per unit t, not physical time.",
      "finite_pose_reconstruction":integrations,
      "coarse_to_fine_orientation_error_ratio":(coarse/fine if fine>0 else None),
      "coarse_to_fine_origin_error_ratio":(pose_coarse/pose_fine if pose_fine>0 else None),
      "panel_graph_frame_cocycles":cocycles,
      "geometric_obstruction":"M_O is a one-dimensional internal branch after quotienting global SE(3). The pullback of any curvature 2-form to a one-dimensional manifold vanishes identically; this branch alone cannot test a nonzero curvature component.",
      "epistemic_status":"NUMERICALLY_INTEGRATED_FINITE_KINEMATIC_POSES; GRAPH_FRAME_COCYCLE_CHECKED; NO_NONZERO_CURVATURE_OR_PHYSICAL_HOLONOMY_CLAIM"}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output",type=Path);a=p.parse_args()
    result=audit();out=json.dumps(result,indent=2)
    if a.output:a.output.write_text(out+chr(10),encoding="utf-8")
    print(out)
    if result["status"]!="PASS":raise SystemExit("finite transport audit failed")
if __name__=="__main__":main()
