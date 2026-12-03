"""Extract hinge-rate data from the unique non-rigid HEUREKA M_O Jacobian mode."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))
from scripts.audit_vesica_jitterbug_revolute_jacobian import branch_tangent, configuration, jacobian_at, unit

def _twists(t,eps):
    tangent,_,ids=branch_tangent(t,eps=eps)
    _,poses,pose_ids=jacobian_at(t)
    if ids!=pose_ids: raise AssertionError("body ordering changed")
    out={}
    for i,bid in enumerate(ids):
        out[bid]={"v":tangent[6*i:6*i+3],"w":tangent[6*i+3:6*i+6],"o":poses[bid][0]}
    return out

def audit_sample(t,eps=2e-6):
    twists=_twists(t,eps)
    poses,joints=configuration(t)
    rates=[]; point_res=[]; transverse_res=[]; alignments=[]; details=[]
    for j in range(0,len(joints),2):
        pair=joints[j:j+2]
        if len(pair)!=2 or pair[0]["dap_id"]!=pair[1]["dap_id"]:
            raise AssertionError("expected two revolute axes per DAP body")
        p=np.asarray(pair[0]["point"],float); local=[]; panel_w=[]; panel_o=[]
        for rec in pair:
            A=twists[rec["panel_id"]]; B=twists[rec["dap_id"]]
            u=unit(rec["world_axis"])
            va=A["v"]+np.cross(A["w"],p-A["o"])
            vb=B["v"]+np.cross(B["w"],p-B["o"])
            rel=A["w"]-B["w"]; rate=float(u@rel)
            point_res.append(float(np.linalg.norm(va-vb)))
            transverse_res.append(float(np.linalg.norm(rel-rate*u)))
            rates.append(rate); local.append(rate)
            panel_w.append(A["w"]); panel_o.append(A["o"])
        ra=unit(panel_o[0]-p); rb=unit(panel_o[1]-p)
        ray=np.cross(ra,rb); rel=panel_w[1]-panel_w[0]
        if np.linalg.norm(ray)>1e-12 and np.linalg.norm(rel)>1e-12:
            align=float(abs(unit(ray)@unit(rel))); alignments.append(align)
        else: align=None
        details.append({"joint_index":j//2,"signed_hinge_rates_per_dt":local,
          "relative_panel_spin_norm_per_dt":float(np.linalg.norm(rel)),
          "centroid_ray_vs_mechanical_spin_axis_abs_cosine":align})
    return {"t":float(t),"eps":float(eps),"body_count":len(poses),
      "revolute_joints":len(joints)//2,"hinge_axis_count":len(rates),
      "signed_hinge_rates_per_dt":rates,
      "max_joint_point_velocity_mismatch":max(point_res),
      "max_transverse_relative_angular_velocity":max(transverse_res),
      "ray_mechanical_axis_alignment_abs_cosine_range":
        [min(alignments),max(alignments)] if alignments else None,
      "joint_details":details}

def audit():
    ts=[.25,(3-np.sqrt(5))/2,.5,(np.sqrt(5)-1)/2,.75]
    coarse=[audit_sample(t,2e-6) for t in ts]
    fine=[audit_sample(t,1e-6) for t in ts]
    diffs=[float(np.max(np.abs(np.asarray(a["signed_hinge_rates_per_dt"])-np.asarray(b["signed_hinge_rates_per_dt"])))) for a,b in zip(coarse,fine)]
    ok=(all(x["hinge_axis_count"]==24 for x in coarse)
      and max(x["max_joint_point_velocity_mismatch"] for x in coarse)<2e-5
      and max(x["max_transverse_relative_angular_velocity"] for x in coarse)<2e-5
      and max(diffs)<2e-5)
    return {"status":"PASS" if ok else "FAIL",
      "model":"Stachel HEUREKA M_O; 20 bodies, 24 revolute joints",
      "parameter_warning":"All derivatives are with respect to branch parameter t, not physical time.",
      "interpretation":"24 gauge-invariant signed hinge rates extracted from the non-rigid Jacobian-kernel tangent. The centroid-ray/mechanical-spin comparison is diagnostic only; it does not identify a finite connection.",
      "finite_difference_refinement":{"eps_coarse":2e-6,"eps_fine":1e-6,"max_abs_hinge_rate_difference":max(diffs),"per_sample":diffs},
      "max_joint_point_velocity_mismatch":max(x["max_joint_point_velocity_mismatch"] for x in coarse),
      "max_transverse_relative_angular_velocity":max(x["max_transverse_relative_angular_velocity"] for x in coarse),
      "samples":coarse,
      "epistemic_status":"NUMERICALLY_RECONSTRUCTED_KINEMATIC_TANGENT_AND_HINGE_RATES; NOT_A_FINITE_CARTAN_CONNECTION; NO_CURVATURE_OR_PHYSICAL_DYNAMICS_CLAIM"}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--t",type=float); p.add_argument("--output",type=Path); a=p.parse_args()
    result=audit() if a.t is None else audit_sample(a.t)
    out=json.dumps(result,indent=2)
    if a.output:a.output.write_text(out+chr(10),encoding="utf-8")
    print(out)
    if result.get("status")=="FAIL":raise SystemExit("mechanical transport audit failed")
if __name__=="__main__":main()
