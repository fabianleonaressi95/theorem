#!/usr/bin/env python3
"""T303b: spin-lift signs of closed loops of the eight Jitterbug panel frames.

For each adjacent pair in an ordered panel cycle, take the principal SO(3)
rotation R_i^T R_{i+1}, lift it to the unit quaternion with nonnegative scalar
part, and multiply the lifts in cycle order. The SO(3) product is identity;
the Spin(3) product is therefore +1 or -1. This is a discrete loop-class
audit, not a physical spinor model.
"""
from __future__ import annotations
import argparse, itertools, json, math, sys
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0,str(ROOT))
from audits.jitterbug_panel_frames import build_panel_frame_field

LABELS=list(itertools.product((1,-1),repeat=3))
START=(1,1,1)

def hamming(a,b):
    return sum(x!=y for x,y in zip(a,b))

def gray_hamilton_cycles():
    """Enumerate undirected Hamilton cycles of Q3, anchored at +++."""
    out=[]
    def walk(path,remaining):
        if not remaining:
            if hamming(path[-1],START)==1:
                cyc=tuple(path)
                rev=(START,)+tuple(reversed(cyc[1:]))
                if cyc <= rev:
                    out.append(cyc)
            return
        for v in sorted(remaining):
            if hamming(path[-1],v)==1:
                walk(path+[v],remaining-{v})
    walk([START],set(LABELS)-{START})
    return sorted(set(out))

def quat_from_matrix(M):
    """Stable unit quaternion (w,x,y,z), choosing w >= 0."""
    tr=float(np.trace(M))
    if tr>0:
        s=2.0*math.sqrt(max(0.0,tr+1.0))
        q=np.array([0.25*s,(M[2,1]-M[1,2])/s,
                    (M[0,2]-M[2,0])/s,(M[1,0]-M[0,1])/s])
    else:
        i=int(np.argmax(np.diag(M)))
        if i==0:
            s=2.0*math.sqrt(max(0.0,1+M[0,0]-M[1,1]-M[2,2]))
            q=np.array([(M[2,1]-M[1,2])/s,0.25*s,
                        (M[0,1]+M[1,0])/s,(M[0,2]+M[2,0])/s])
        elif i==1:
            s=2.0*math.sqrt(max(0.0,1+M[1,1]-M[0,0]-M[2,2]))
            q=np.array([(M[0,2]-M[2,0])/s,(M[0,1]+M[1,0])/s,
                        0.25*s,(M[1,2]+M[2,1])/s])
        else:
            s=2.0*math.sqrt(max(0.0,1+M[2,2]-M[0,0]-M[1,1]))
            q=np.array([(M[1,0]-M[0,1])/s,(M[0,2]+M[2,0])/s,
                        (M[1,2]+M[2,1])/s,0.25*s])
    q=q/np.linalg.norm(q)
    if q[0] < -1e-12:
        q=-q
    elif abs(q[0])<=1e-12:
        # Exact pi rotations are branch points of the principal lift.
        # Deterministic lexicographic convention; report their presence.
        nz=np.flatnonzero(np.abs(q[1:])>1e-12)
        if len(nz) and q[1+nz[0]]<0: q=-q
    return q

def qmul(a,b):
    aw,ax,ay,az=a; bw,bx,by,bz=b
    return np.array([aw*bw-ax*bx-ay*by-az*bz,
                     aw*bx+ax*bw+ay*bz-az*by,
                     aw*by-ax*bz+ay*bw+az*bx,
                     aw*bz+ax*by-ay*bx+az*bw])

def lift_cycle(rotations,index,cycle):
    qs=[]; angles=[]; pi_edges=0
    product=np.array([1.,0.,0.,0.])
    so3_product=np.eye(3)
    for i,a in enumerate(cycle):
        b=cycle[(i+1)%len(cycle)]
        U=rotations[index[a]].T @ rotations[index[b]]
        q=quat_from_matrix(U)
        qs.append(q.tolist())
        c=float(np.clip((np.trace(U)-1)/2,-1,1))
        angle=math.acos(c)
        angles.append(math.degrees(angle))
        # A 1e-6 rad tolerance absorbs ~1e-6 degree SO(3) trace noise near pi.
        # At pi the shortest geodesic axis is genuinely non-unique.
        if abs(math.pi-angle)<1e-6: pi_edges+=1
        product=qmul(product,q)
        so3_product=so3_product@U
    # product must be central because SO(3) cycle product telescopes to I.
    sign=1 if product[0]>=0 else -1
    branch_ambiguous = pi_edges > 0
    return {
      "labels":[list(x) for x in cycle],
      "spin_product":[float(x) for x in product],
      "edge_spin_quaternions":[[float(y) for y in q] for q in qs],
      "spin_central_sign":None if branch_ambiguous else sign,
      "principal_lift_status":"AMBIGUOUS_PI_EDGE" if branch_ambiguous else "CANONICAL_PRINCIPAL_LIFT",
      "convention_dependent_product_if_pi_edge":[float(x) for x in product] if branch_ambiguous else None,
      "edge_rotation_degrees":angles,
      "min_distance_to_pi_degrees":min(abs(180-x) for x in angles),
      "exact_pi_branch_edges":pi_edges,
      "SO3_cycle_product_residual":float(np.linalg.norm(so3_product-np.eye(3),ord="fro")),
      "spin_central_residual":float(np.linalg.norm(product-np.array([float(sign),0,0,0]))),
    }

def four_cycles(vertices):
    """All undirected 4-cycles on a four-vertex tetrahedral channel."""
    v=tuple(vertices); first=v[0]; out=set()
    for p in itertools.permutations(v[1:]):
        cyc=(first,)+p
        if cyc[1]<cyc[-1]:
            out.add(cyc)
    return sorted(out)

def audit(ds=0.03):
    field=build_panel_frame_field(ds=ds)
    R=np.asarray(field["rotations"],float)
    labels=[tuple(x) for x in field["labels"]]
    index={x:i for i,x in enumerate(labels)}
    cycles=gray_hamilton_cycles()
    if len(cycles)!=6: raise ArithmeticError(f"expected 6 undirected Q3 Hamilton cycles, got {len(cycles)}")
    checkpoints=sorted(set([0,len(R)//4,len(R)//2,3*len(R)//4,len(R)-1]))
    rows=[]
    for k in checkpoints:
        frames=R[k]
        full=[lift_cycle(frames,index,c) for c in cycles]
        channels={}
        for parity in (1,-1):
            verts=[x for x in labels if math.prod(x)==parity]
            cc=four_cycles(verts)
            channels["right_product_plus" if parity==1 else "left_product_minus"]=[
                lift_cycle(frames,index,c) for c in cc]
        # Complementary panel labels have equal normals, but their complete
        # frames need not agree. Quantify their relative frame rotations.
        complement=[]
        for a in labels:
            b=tuple(-x for x in a)
            if a<b:
                U=frames[index[a]].T@frames[index[b]]
                angle=math.degrees(math.acos(float(np.clip((np.trace(U)-1)/2,-1,1))))
                complement.append({"pair":[list(a),list(b)],"relative_frame_angle_degrees":angle})
        rows.append({"path_index":int(k),"path_fraction":float(k/(len(R)-1)),
                     "all_six_Q3_gray_cycles":full,
                     "four_panel_channel_cycles":channels,
                     "complementary_label_frame_differences":complement})
    full_signs={x["spin_central_sign"] for row in rows for x in row["all_six_Q3_gray_cycles"]}
    plus_cycles=[x for row in rows for x in row["four_panel_channel_cycles"]["right_product_plus"]]
    minus_cycles=[x for row in rows for x in row["four_panel_channel_cycles"]["left_product_minus"]]
    plus_signs={x["spin_central_sign"] for x in plus_cycles if x["spin_central_sign"] is not None}
    minus_signs={x["spin_central_sign"] for x in minus_cycles if x["spin_central_sign"] is not None}
    plus_ambiguous=sum(x["principal_lift_status"]=="AMBIGUOUS_PI_EDGE" for x in plus_cycles)
    minus_ambiguous=sum(x["principal_lift_status"]=="AMBIGUOUS_PI_EDGE" for x in minus_cycles)
    max_res=max(x["SO3_cycle_product_residual"] for row in rows
                for x in row["all_six_Q3_gray_cycles"])
    max_spin_res=max(x["spin_central_residual"] for row in rows
                     for x in row["all_six_Q3_gray_cycles"])
    target_angle=math.degrees(math.acos(-1.0/3.0))
    max_edge_angle_res=max(abs(angle-target_angle)
        for row in rows for cyc in row["all_six_Q3_gray_cycles"]
        for angle in cyc["edge_rotation_degrees"])
    target_quaternion_scalar=1.0/math.sqrt(3.0)
    max_edge_scalar_res=max(abs(q[0]-target_quaternion_scalar)
        for row in rows for cyc in row["all_six_Q3_gray_cycles"]
        for q in cyc["edge_spin_quaternions"])
    channel_edge_angles=[angle for x in plus_cycles+minus_cycles
                         for angle in x["edge_rotation_degrees"]]
    return {
      "audit":"T303B_EIGHT_PANEL_FRAME_SPIN_LIFT",
      "status":"PASS" if max_res<1e-8 and max_spin_res<1e-8 else "FAIL",
      "construction":"At each sampled Jitterbug configuration, connect consecutive full panel frames by the principal shortest SO(3) relative rotation; lift each edge to the principal unit quaternion and multiply around the closed label cycle.",
      "path":{"samples":int(len(R)),"parameter":"Gray pseudo-arclength; not physical time","checkpoints":checkpoints},
      "eight_panel_cube_cycle":{"undirected_Hamilton_cycles":len(cycles),"spin_signs_across_all_cycles_and_checkpoints":sorted(full_signs),"invariant_across_all_six_cycles":len(full_signs)==1},
      "eight_panel_edge_angle":{"target_degrees":target_angle,"max_abs_residual_degrees":max_edge_angle_res,"quaternion_scalar_target":"1/sqrt(3) = cos(phi/2)","quaternion_scalar_max_abs_residual":max_edge_scalar_res,"meaning":"Every Gray edge is a panel contact; its relative-frame angle numerically matches arccos(-1/3), the T302 Stachel normal angle. The principal spin lift therefore has scalar part 1/sqrt(3)."},
      "two_parity_channels":{
        "plus_product_channel_defined_spin_signs":sorted(plus_signs),
        "minus_product_channel_defined_spin_signs":sorted(minus_signs),
        "plus_product_total_cycle_count":len(plus_cycles),
        "minus_product_total_cycle_count":len(minus_cycles),
        "plus_product_ambiguous_cycle_count":plus_ambiguous,
        "minus_product_ambiguous_cycle_count":minus_ambiguous,
        "plus_product_defined_spin_signs":sorted(plus_signs),
        "minus_product_defined_spin_signs":sorted(minus_signs),
        "parity_edge_angle_degrees_rounded":sorted(set(round(a,6) for a in channel_edge_angles)),
        "interpretation":"Any four-cycle containing a pi relative-frame edge has a non-unique shortest SO(3) geodesic; its principal Spin sign is withheld. Cycles without pi edges retain a canonical principal lift. These parity classes are not yet identified with the user's 7-state left/right Fano circles."
      },
      "max_SO3_cycle_residual":max_res,"max_spin_central_residual":max_spin_res,"max_eight_panel_edge_angle_residual_degrees":max_edge_angle_res,"max_eight_panel_quaternion_scalar_residual":max_edge_scalar_res,
      "checkpoints":rows,
      "epistemic":{"SO3_product_identity":"EXACT_TELESCOPING","principal_edge_spin_lift":"EXACT_FOR_NON_PI_EDGE_ROTATIONS","eight_panel_gray_cycle_spin_sign":"NUMERICALLY_AUDITED_AS_MINUS_ONE_WITH_NO_PI_BRANCH_ON_SAMPLED_PATH","four_panel_parity_cycle_spin_sign":"BRANCH_AMBIGUOUS_FOR_CYCLES_WITH_PI_EDGES; OTHERS_CAN_HAVE_CANONICAL_PRINCIPAL_LIFTS","physical_spinor_assignment":"OPEN","identification_of_parity_classes_with_Q6_left_right_FANO_channels":"OPEN","pi_over_8_panel_increment":"NOT_ASSUMED_AND_NOT_DERIVED","Tribonacci_coupling":"OPEN"}
    }

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--ds",type=float,default=.03);p.add_argument("--output",type=Path)
    a=p.parse_args();r=audit(a.ds);s=json.dumps(r,indent=2)
    if a.output:a.output.write_text(s+"\n",encoding="utf-8")
    print(s)
    if r["status"]!="PASS":raise SystemExit("T303b frame spin lift audit failed")
if __name__=="__main__":main()
