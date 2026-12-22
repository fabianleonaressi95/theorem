#!/usr/bin/env python3
"""T303d: continuously transport quaternion lifts along the Jitterbug path.

Unlike the pointwise principal-quaternion convention, this chooses one
deterministic lift at the initial pseudo-arclength sample and then transports
each edge lift by continuity. The initial sign is a gauge choice; subsequent
signs are fixed by path lifting. This resolves branch flips along the sampled
path, but does not create an intrinsic sign independent of the initial gauge.
"""
from __future__ import annotations
import itertools, json, math, sys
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

def four_cycles(vertices):
    v=tuple(vertices); first=v[0]; out=set()
    for p in itertools.permutations(v[1:]):
        cyc=(first,)+p
        if cyc[1]<cyc[-1]:
            out.add(cyc)
    return sorted(out)

def quat_from_matrix(M):
    """Deterministic unit quaternion candidate; final sign is a gauge."""
    tr=float(np.trace(M))
    if tr>0:
        s=2*math.sqrt(max(0.0,tr+1))
        q=np.array([.25*s,(M[2,1]-M[1,2])/s,
                    (M[0,2]-M[2,0])/s,(M[1,0]-M[0,1])/s])
    else:
        i=int(np.argmax(np.diag(M)))
        if i==0:
            s=2*math.sqrt(max(0.0,1+M[0,0]-M[1,1]-M[2,2]))
            q=np.array([(M[2,1]-M[1,2])/s,.25*s,
                        (M[0,1]+M[1,0])/s,(M[0,2]+M[2,0])/s])
        elif i==1:
            s=2*math.sqrt(max(0.0,1+M[1,1]-M[0,0]-M[2,2]))
            q=np.array([(M[0,2]-M[2,0])/s,(M[0,1]+M[1,0])/s,
                        .25*s,(M[1,2]+M[2,1])/s])
        else:
            s=2*math.sqrt(max(0.0,1+M[2,2]-M[0,0]-M[1,1]))
            q=np.array([(M[1,0]-M[0,1])/s,(M[0,2]+M[2,0])/s,
                        (M[1,2]+M[2,1])/s,.25*s])
    q=q/np.linalg.norm(q)
    # Initial gauge: nonnegative scalar; at pi, lexicographically positive axis.
    if q[0] < -1e-12:
        q=-q
    elif abs(q[0])<=1e-12:
        nz=np.flatnonzero(np.abs(q[1:])>1e-12)
        if len(nz) and q[1+nz[0]]<0: q=-q
    return q

def qmul(a,b):
    aw,ax,ay,az=a; bw,bx,by,bz=b
    return np.array([aw*bw-ax*bx-ay*by-az*bz,
                     aw*bx+ax*bw+ay*bz-az*by,
                     aw*by-ax*bz+ay*bw+az*bx,
                     aw*bz+ax*by-ay*bx+az*bw])

def lift_edge_path(rotations, ia, ib):
    """Lift U(s)=R_a(s)^T R_b(s) from one fixed initial quaternion."""
    lifted=[]; min_dot=1.0; max_step=0.0
    prev=None
    for frames in rotations:
        U=frames[ia].T@frames[ib]
        q=quat_from_matrix(U)
        if prev is not None:
            dot=float(np.dot(prev,q))
            min_dot=min(min_dot,abs(dot))
            if dot<0: q=-q
            step=2*math.acos(float(np.clip(abs(dot),-1,1)))
            max_step=max(max_step,step)
        prev=q
        lifted.append(q)
    return np.asarray(lifted),min_dot,max_step

def audit(ds=.03):
    field=build_panel_frame_field(ds=ds)
    R=np.asarray(field["rotations"],float)
    labels=[tuple(x) for x in field["labels"]]
    index={x:i for i,x in enumerate(labels)}
    results={}
    global_min_dot=1.0; global_max_step=0.0
    for parity in (1,-1):
        verts=[x for x in labels if math.prod(x)==parity]
        cycle_rows=[]
        for cyc in four_cycles(verts):
            edge_lifts=[]; edge_mins=[]; edge_steps=[]
            for j,a in enumerate(cyc):
                b=cyc[(j+1)%4]
                qs,mn,st=lift_edge_path(R,index[a],index[b])
                edge_lifts.append(qs); edge_mins.append(mn); edge_steps.append(st)
            products=[]
            vector_res=[]; scalar_abs=[]
            for k in range(len(R)):
                p=np.array([1.,0.,0.,0.])
                for qs in edge_lifts:
                    p=qmul(p,qs[k])
                products.append(p)
                vector_res.append(float(np.linalg.norm(p[1:])))
                scalar_abs.append(abs(float(p[0])))
            signs=[1 if p[0]>=0 else -1 for p in products]
            global_min_dot=min(global_min_dot,*edge_mins)
            global_max_step=max(global_max_step,*edge_steps)
            cycle_rows.append({
              "cycle":[list(x) for x in cyc],
              "continuous_spin_sign_at_initial_gauge":signs[0],
              "spin_signs_over_path":signs,
              "spin_sign_constant":len(set(signs))==1,
              "max_noncentral_residual":max(vector_res),
              "min_abs_adjacent_lift_dot":min(edge_mins),
              "max_lift_step_degrees":math.degrees(max(edge_steps)),
              "initial_gauge":"nonnegative scalar; at exact pi, lexicographically positive axis",
            })
        key="product_plus" if parity==1 else "product_minus"
        results[key]=cycle_rows
    all_cycles=[x for v in results.values() for x in v]
    all_constant=all(x["spin_sign_constant"] for x in all_cycles)
    max_vec=max(x["max_noncentral_residual"] for x in all_cycles)
    max_step=global_max_step
    return {
      "audit":"T303D_CONTINUOUS_PATH_LIFT_OF_PARITY_CYCLES",
      "status":"PASS" if all_constant and max_vec<1e-7 and global_min_dot>1e-5 else "FAIL",
      "path":{"samples":int(len(R)),"parameter":"Gray pseudo-arclength; not physical time","ds":ds},
      "method":"For each relative frame edge U_ab(s)=R_a(s)^T R_b(s), choose one deterministic quaternion over the initial sample and propagate the sign by requiring positive inner product with the preceding sample. This is discrete path lifting on S^3 -> SO(3).",
      "initial_gauge":"At the initial sample choose q with nonnegative scalar part; if scalar is zero, choose the lexicographically positive axis. This convention is a basepoint gauge, not an intrinsic equivariant axis orientation.",
      "results":results,
      "summary":{"four_cycles":len(all_cycles),"all_cycle_signs_constant_along_sampled_path":all_constant,
                 "max_cycle_product_noncentral_residual":max_vec,
                 "minimum_adjacent_lift_dot_abs":global_min_dot,
                 "maximum_adjacent_lift_step_degrees":math.degrees(max_step)},
      "epistemic":{"continuous_lift_given_initial_quaternion":"EXACT_COVERING_SPACE_PATH_LIFTING_THEOREM",
                   "sampled_numerical_transport":"NUMERICALLY_AUDITED",
                   "initial_sign_independent_of_gauge":"NOT_CLAIMED",
                   "canonical_equivariant_axis_from_pi_matrix_alone":"IMPOSSIBLE_BY_T303C",
                   "identification_with_Q6_left_right_FANO_channels":"OPEN",
                   "physical_spinor_assignment":"OPEN"}
    }

if __name__=="__main__":
    r=audit()
    print(json.dumps(r,indent=2,sort_keys=True))
    raise SystemExit(0 if r["status"]=="PASS" else 1)
