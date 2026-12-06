"""Second-order compatibility audit for the labelled M_T endpoint kernel."""
from __future__ import annotations
import json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path: sys.path.insert(0, str(ROOT))
from scripts.audit_vesica_jitterbug_mt_endpoint_rank import endpoint_data, _unit
from scripts.audit_vesica_jitterbug_mt_revolute_jacobian import skew, joint_rows, configuration, rotation_vector
from scripts.audit_vesica_jitterbug_stachel_mt_reconstruction import reconstruct
from scripts.audit_vesica_jitterbug_mt_revolute_jacobian import skew, joint_rows

def _exp_so3(w):
    w=np.asarray(w,dtype=float); theta=float(np.linalg.norm(w)); W=skew(w)
    if theta<1e-8: return np.eye(3)+W+0.5*(W@W)
    return np.eye(3)+(np.sin(theta)/theta)*W+((1-np.cos(theta))/theta**2)*(W@W)

def _build():
    panels,joints=endpoint_data(); poses={}; records=[]; panel_frames={}
    for pid,panel in panels.items():
        tri=np.asarray(panel["vertices"],dtype=float); origin=tri.mean(axis=0)
        e1=_unit(tri[1]-tri[0]); normal=_unit(panel["normal"]); e2=_unit(np.cross(normal,e1))
        R=np.column_stack((e1,e2,normal)); poses[pid]=(origin,R); panel_frames[pid]=(origin,R)
    for ji,joint in enumerate(joints):
        p=np.asarray(joint["point"],dtype=float); d0,d1=(_unit(x) for x in joint["axes"])
        cosine=float(np.clip(d0@d1,-1,1)); sine=float(np.sqrt(max(0,1-cosine*cosine)))
        e2=_unit((d1-cosine*d0)/sine); e3=_unit(np.cross(d0,e2))
        Rd=np.column_stack((d0,e2,e3)); did=("dap",ji); poses[did]=(p,Rd)
        for pid,axis in zip(joint["panels"],joint["axes"]):
            po,Rp=panel_frames[pid]
            records.append({"panel_id":pid,"dap_id":did,
                "panel_local_point":Rp.T@(p-po),"dap_local_point":np.zeros(3),
                "panel_local_axis":_unit(Rp.T@axis),"dap_local_axis":_unit(Rd.T@axis),
                "world_axis":_unit(axis)})
    body_ids=sorted(poses,key=lambda x:(x[0],x[1])); index={b:i for i,b in enumerate(body_ids)}
    rows=[]
    for rec in records:
        p=poses[rec["panel_id"]][0]+poses[rec["panel_id"]][1]@rec["panel_local_point"]
        rows.append(joint_rows(poses,{**rec,"point":p},index))
    J=np.vstack(rows); G=np.zeros((6*len(body_ids),6))
    for i,b in enumerate(body_ids):
        o=poses[b][0]; G[6*i:6*i+3,:3]=np.eye(3); G[6*i:6*i+3,3:]=-skew(o); G[6*i+3:6*i+6,3:]=np.eye(3)
    Q,_=np.linalg.qr(G,mode="complete"); Z=Q[:,6:]
    _,s,Vh=np.linalg.svd(J@Z,full_matrices=True); tol=100*max(J.shape)*np.finfo(float).eps*s[0]
    rank=int(np.sum(s>tol)); K=Z@Vh[rank:].T
    return poses,records,body_ids,J,K,rank,tol

def _residual(poses,records):
    out=[]
    for r in records:
        op,Rp=poses[r["panel_id"]]; od,Rd=poses[r["dap_id"]]
        xp=op+Rp@r["panel_local_point"]; xd=od+Rd@r["dap_local_point"]
        ap=Rp@r["panel_local_axis"]; ad=Rd@r["dap_local_axis"]; axis=r["world_axis"]
        ref=np.array([1.,0,0]) if abs(float(axis@np.array([1.,0,0])))<=.8 else np.array([0.,1,0])
        q1=_unit(np.cross(axis,ref)); q2=_unit(np.cross(axis,q1))
        out.extend(xp-xd); c=np.cross(ap,ad); out.extend((-float(q1@c),-float(q2@c)))
    return np.asarray(out)

def _move(poses,bodies,direction,scale):
    result={}
    for i,b in enumerate(bodies):
        o,R=poses[b]; result[b]=(o+scale*direction[6*i:6*i+3],_exp_so3(scale*direction[6*i+3:6*i+6])@R)
    return result

def _H(poses,records,bodies,v,h):
    f0=_residual(poses,records)
    return (_residual(_move(poses,bodies,v,h),records)-2*f0+_residual(_move(poses,bodies,v,-h),records))/(h*h)

def _Hmix(poses,records,bodies,u,v,h):
    f=lambda d:_residual(_move(poses,bodies,d,h),records)
    return (f(u+v)-f(u-v)-f(-u+v)+f(-u-v))/(4*h*h)

def _compat(J,H):
    a,*_=np.linalg.lstsq(J,-H,rcond=None); r=J@a+H
    return {"obstruction_norm":float(np.linalg.norm(r)),"hessian_norm":float(np.linalg.norm(H)),
      "relative_obstruction":float(np.linalg.norm(r)/max(np.linalg.norm(H),1e-30)),
      "correction_norm":float(np.linalg.norm(a))}


def _quadratic_kernel_search(J, poses, records, bodies, dirs, stepsize=1e-4):
    # The left nullspace projects Hessians onto the cokernel of J.
    U, singular, _ = np.linalg.svd(J, full_matrices=True)
    rank = int(np.sum(singular > 100*max(J.shape)*np.finfo(float).eps*singular[0]))
    L = U[:, rank:]
    diag = [L.T @ _H(poses, records, bodies, v, stepsize) for v in dirs]
    cross = {}
    for i in range(3):
        for j in range(i+1, 3):
            cross[(i,j)] = L.T @ _Hmix(poses, records, bodies, dirs[i], dirs[j], stepsize)

    def value(x):
        q = sum((x[i]*x[i])*diag[i] for i in range(3))
        for (i,j), block in cross.items():
            q = q + 2*x[i]*x[j]*block
        return q

    def gradient(x, q):
        g = np.zeros(3)
        for i in range(3):
            g[i] = 2*x[i]*float(diag[i] @ q)
        for (i,j), block in cross.items():
            z = 2*float(block @ q)
            g[i] += x[j]*z
            g[j] += x[i]*z
        return g

    rng = np.random.default_rng(20261205)
    starts = [np.eye(3)[i] for i in range(3)]
    starts += [-np.eye(3)[i] for i in range(3)]
    starts += [rng.normal(size=3) for _ in range(96)]
    best = None
    for start in starts:
        x = start / np.linalg.norm(start)
        q = value(x)
        score = float(np.linalg.norm(q))
        for _ in range(1500):
            g = gradient(x, q)
            tangent = g - x*float(x@g)
            gn = float(np.linalg.norm(tangent))
            if gn < 1e-11:
                break
            direction = -tangent/gn
            alpha = 1.0
            accepted = False
            for _ in range(30):
                trial = x + alpha*direction
                trial /= np.linalg.norm(trial)
                qt = value(trial)
                st = float(np.linalg.norm(qt))
                if st < score - 1e-14:
                    x, q, score = trial, qt, st
                    accepted = True
                    break
                alpha *= 0.5
            if not accepted:
                break
        if best is None or score < best["projected_obstruction_norm"]:
            best = {"projected_obstruction_norm":score,"unit_kernel_coordinates":x.tolist(),
                    "stationarity_tangent_gradient_norm":float(np.linalg.norm(gradient(x,q)-x*float(x@gradient(x,q))))}
    return {"cokernel_dimension":int(L.shape[1]),"search_starts":len(starts),
            "best_candidate":best,
            "scope":"deterministic multistart optimization on the unit 2-sphere; not a certified global lower bound"}


def _branch_tangent_alignment(endpoint_bodies, candidate, deltas):
    _, endpoint_joints = endpoint_data()
    endpoint_pair_to_body = {frozenset(j["panels"]): ("dap", i) for i, j in enumerate(endpoint_joints)}
    body_to_pair = {("dap", i): frozenset(j["panels"]) for i, j in enumerate(endpoint_joints)}
    results = []
    candidate = candidate / np.linalg.norm(candidate)
    for delta in deltas:
        poses_near, _ = configuration(0.5-delta)
        poses_far, _ = configuration(0.5-2.0*delta)
        source_near = reconstruct(0.5-delta)
        source_far = reconstruct(0.5-2.0*delta)
        near_pair_to_body = {frozenset(("panel", pid) for pid in j["incident_panels"]): ("dap", i) for i, j in enumerate(source_near["joints"])}
        far_pair_to_body = {frozenset(("panel", pid) for pid in j["incident_panels"]): ("dap", i) for i, j in enumerate(source_far["joints"])}
        tangent = np.zeros(6*len(endpoint_bodies))
        for i, body in enumerate(endpoint_bodies):
            if body[0] == "panel":
                near_body = far_body = body
            else:
                pair = body_to_pair[body]
                near_body = near_pair_to_body[pair]
                far_body = far_pair_to_body[pair]
            on, Rn = poses_near[near_body]
            of, Rf = poses_far[far_body]
            tangent[6*i:6*i+3] = (of-on)/delta
            tangent[6*i+3:6*i+6] = rotation_vector(Rf @ Rn.T)/delta
        norm = float(np.linalg.norm(tangent))
        alignment = float(abs(candidate @ tangent)/max(norm,1e-30))
        results.append({"delta":float(delta),"tangent_norm":norm,"absolute_alignment_with_candidate":alignment})
    return results

def audit():
    poses,records,bodies,J,K,rank,tol=_build(); f0=_residual(poses,records)
    steps=(2e-4,1e-4,5e-5); dirs=[K[:,i] for i in range(K.shape[1])]
    directional={str(i):[{"h":h,**_compat(J,_H(poses,records,bodies,v,h))} for h in steps] for i,v in enumerate(dirs)}
    mixed={}
    for i in range(3):
        for j in range(i+1,3):
            mixed[f"{i}-{j}"]=[{"h":h,**_compat(J,_Hmix(poses,records,bodies,dirs[i],dirs[j],h))} for h in steps]
    quadratic_search=_quadratic_kernel_search(J,poses,records,bodies,dirs)
    candidate=sum(quadratic_search["best_candidate"]["unit_kernel_coordinates"][i]*dirs[i] for i in range(3))
    candidate_compatibility=[{"h":h,**_compat(J,_H(poses,records,bodies,candidate,h))} for h in steps]
    branch_alignment=_branch_tangent_alignment(bodies,candidate,(2e-4,1e-4,5e-5))
    eps=2e-7; eye=np.eye(J.shape[1]); cols=[]
    for k in range(J.shape[1]):
        cols.append((_residual(_move(poses,bodies,eye[:,k],eps),records)-_residual(_move(poses,bodies,eye[:,k],-eps),records))/(2*eps))
    Jfd=np.column_stack(cols); err=float(np.linalg.norm(Jfd-J)/max(np.linalg.norm(J),1e-30))
    return {"status":"PASS" if J.shape==(120,120) and rank==111 and K.shape==(120,3) and np.linalg.norm(f0)<1e-10 and err<2e-6 else "FAIL",
      "model":"labelled one-sided M_T endpoint, lambda=1/2","jacobian_shape":list(J.shape),"jacobian_rank":rank,
      "internal_kernel_dimension":int(K.shape[1]),"rank_tolerance":float(tol),
      "base_constraint_residual":float(np.linalg.norm(f0)),"finite_difference_jacobian_relative_error":err,
      "finite_difference_steps":list(steps),"directional_second_order_compatibility":directional,
      "mixed_second_order_compatibility":mixed,"all_direction_quadratic_search":quadratic_search,"best_candidate_direction_compatibility":candidate_compatibility,"interior_branch_tangent_alignment":branch_alignment,
      "mixed_second_order_compatibility":mixed,"all_direction_quadratic_search":quadratic_search,"best_candidate_direction_compatibility":candidate_compatibility,
      "interpretation":"Solve J a=-D2F[v,v] and J a_ij=-D2F[v_i,v_j]. Nonzero least-squares residuals are second-order obstructions in this coordinate chart; small residuals are necessary but not sufficient for finite integrability.",
      "epistemic_status":"NUMERICAL_SECOND_ORDER_COMPATIBILITY_TEST; NOT_FINITE_MOTION_PROOF"}

if __name__=="__main__":
    report=audit(); print(json.dumps(report,indent=2))
    if report["status"]!="PASS": raise SystemExit("endpoint second-order audit failed its Jacobian/model checks")
