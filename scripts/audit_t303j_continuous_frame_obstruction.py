#!/usr/bin/env python3
"""T303j: compare continuous complementary Jitterbug frames with discrete Fano frames.

The relative panel orientation H_e(s)=R_e(s)^T R_-e(s) is an SO(3)-valued
continuous geometric datum. A Fano frame identification M, by contrast, lies
in the finite discrete group GL(3,2). A continuous map from a connected path
into this finite set must be constant. The audit measures H_e(s), while
recording this exact topological obstruction to treating a changing H_e(s)
as a changing GL(3,2)-valued M(s).
"""
from __future__ import annotations
import itertools, json, math, sys
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0,str(ROOT))
from audits.jitterbug_panel_frames import build_panel_frame_field

def rotation_angle(Q):
    c=float(np.clip((np.trace(Q)-1.0)/2.0,-1.0,1.0))
    return math.acos(c)

def audit(ds=0.02):
    field=build_panel_frame_field(ds=ds)
    R=np.asarray(field["rotations"],dtype=float)
    labels=[tuple(x) for x in field["labels"]]
    index={x:i for i,x in enumerate(labels)}
    pairs=[]
    for eps in labels:
        comp=tuple(-x for x in eps)
        if eps < comp:
            pairs.append((eps,comp))
    assert len(pairs)==4

    rows=[]
    max_orth=0.0
    max_det=0.0
    max_step=0.0
    max_total=0.0
    for a,b in pairs:
        ia,ib=index[a],index[b]
        H=np.asarray([frame[ia].T@frame[ib] for frame in R])
        orth=max(float(np.linalg.norm(q.T@q-np.eye(3))) for q in H)
        det=max(abs(float(np.linalg.det(q))-1.0) for q in H)
        steps=[rotation_angle(H[k].T@H[k+1]) for k in range(len(H)-1)]
        total=[rotation_angle(H[0].T@q) for q in H]
        step=max(steps,default=0.0)
        excursion=max(total,default=0.0)
        max_orth=max(max_orth,orth); max_det=max(max_det,det)
        max_step=max(max_step,step); max_total=max(max_total,excursion)
        rows.append({
          "panel":list(a),"complement":list(b),
          "samples":len(H),
          "max_SO3_orthogonality_residual":orth,
          "max_SO3_determinant_residual":det,
          "max_adjacent_relative_rotation_degrees":math.degrees(step),
          "max_deviation_from_initial_relative_frame_degrees":math.degrees(excursion),
          "relative_frame_is_sampled_constant":excursion<1e-10
        })

    # Exact theorem: GL(3,2) is finite and discrete. A continuous map from
    # a connected interval into it is constant. Numerics are not used here.
    finite_group_order=168
    result={
      "audit":"T303J_CONTINUOUS_SO3_FRAME_VS_DISCRETE_FANO_IDENTIFICATION",
      "status":"PASS" if max_orth<1e-8 and max_det<1e-8 else "FAIL",
      "path":{"samples":int(len(R)),"parameter":"Gray pseudo-arclength; not physical time","ds":ds},
      "complementary_frame_pairs":rows,
      "summary":{
        "complementary_pairs":len(rows),
        "max_relative_frame_SO3_orthogonality_residual":max_orth,
        "max_relative_frame_SO3_determinant_residual":max_det,
        "max_adjacent_relative_frame_step_degrees":math.degrees(max_step),
        "max_relative_frame_excursion_degrees":math.degrees(max_total),
        "at_least_one_relative_frame_varies_on_sampled_path":any(not x["relative_frame_is_sampled_constant"] for x in rows)
      },
      "exact_finite_topology":{
        "GL3_2_order":finite_group_order,
        "GL3_2_is_discrete_finite_set":True,
        "continuous_map_from_connected_interval_to_GL3_2_is_constant":True,
        "consequence":"A continuously varying SO(3) relative frame cannot itself be a continuously varying GL(3,2)-valued Fano identification. Any such identification along a connected path is locally constant; a nontrivial change requires a discrete relabelling, a singularity, or an additional non-discrete moduli space."
      },
      "interpretation":{
        "geometric_relative_frame":"SO(3)-valued and numerically sampled from complementary Jitterbug panel frames",
        "Fano_relative_identification":"GL(3,2)-valued finite combinatorial datum",
        "identification_between_them":"No canonical map is defined by the present construction",
        "next_geometric_candidate":"Enlarge the relative-frame moduli from the finite incidence automorphisms to a continuous ambient frame space, then specify which subgroup preserves the Fano incidence"
      },
      "epistemic":{
        "relative_SO3_frame_samples":"NUMERICALLY_AUDITED",
        "SO3_membership_of_relative_frames":"NUMERICALLY_AUDITED",
        "connected_path_to_finite_GL3_2_is_constant":"EXACT_TOPOLOGICAL_THEOREM",
        "canonical_Jitterbug_to_GL3_2_intertwiner":"OPEN",
        "physical_spin_or_actuator_interpretation":"OPEN"
      }
    }
    return result

if __name__=="__main__":
    report=audit()
    print(json.dumps(report,indent=2,sort_keys=True))
    raise SystemExit(0 if report["status"]=="PASS" else 1)
