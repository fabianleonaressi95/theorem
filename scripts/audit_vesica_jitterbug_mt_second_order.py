"""Second-order compatibility audit for Stachel's tetrahedral HEUREKA branch M_T."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.audit_vesica_jitterbug_stachel_mt_reconstruction import tetrahedron, oriented_faces

def unit(x):
    x=np.asarray(x,float); n=np.linalg.norm(x)
    if n<=1e-14: raise ValueError("zero-length vector")
    return x/n
def skew(v):
    x,y,z=v
    return np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
def exp_so3(w):
    t=float(np.linalg.norm(w)); W=skew(w)
    if t<1e-10: return np.eye(3)+W+0.5*W@W
    return np.eye(3)+np.sin(t)/t*W+(1-np.cos(t))/t**2*(W@W)
def log_so3(R):
    t=float(np.arccos(np.clip((np.trace(R)-1)/2,-1,1)))
    v=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]])
    return 0.5*v if t<1e-8 else t/(2*np.sin(t))*v

def build(lam):
    if not 0<lam<0.5: raise ValueError("lambda must lie in (0,1/2)")
    V=tetrahedron(); faces=oriented_faces(V)
    scale=1/np.sqrt(3*lam*lam-3*lam+1)
    panels={}; incid={}
    for fi,face in enumerate(faces):
        for branch,s in enumerate((lam,1-lam)):
            tri=np.array([(1-s)*V[face[k]]+s*V[face[(k+1)%3]] for k in range(3)])*scale
            n=unit(np.cross(tri[1]-tri[0],tri[2]-tri[0]))
            if n@tri.mean(axis=0)<0: n=-n
            n*=1 if branch==0 else -1
            pid=f"F{fi}_B{branch}"; panels[pid]=(tri,n)
            for k,p in enumerate(tri):
                edge=tuple(sorted((face[k],face[(k+1)%3])))
                incid.setdefault(tuple(np.round(p,11)),[]).append((pid,p.copy(),n.copy()))
    assert len(panels)==8 and len(incid)==12 and all(len(r)==2 for r in incid.values())
    poses={}; local={}
    for pid,(tri,n) in panels.items():
        o=tri.mean(axis=0); e1=unit(tri[0]-o); e3=unit(n); e2=unit(np.cross(e3,e1))
        R=np.column_stack((e1,e2,e3)); assert np.linalg.det(R)>1-1e-10
        poses[("panel",pid)]=(R,o); local[pid]=[R.T@(p-o) for p in tri]
    C=1/3; S=np.sqrt(1-C*C); a1=np.array([0.,0.,1.]); a2=np.array([S,0.,C])
    U=np.column_stack((a1,[1.,0.,0.],[0.,1.,0.])); att=[]
    for records in incid.values():
        r1,r2=records; p1,p2=r1[0],r2[0]
        jid=("dap",)+tuple(sorted((p1,p2)))
        n1,n2=unit(r1[2]),unit(r2[2])
        if abs(n1@n2-C)>1e-9: raise AssertionError("M_T DAP oriented-axis angle mismatch")
        w1=n1; w2=unit(n2-C*w1); w3=unit(np.cross(w1,w2))
        poses[jid]=(np.column_stack((w1,w2,w3))@U.T,r1[1].copy())
        for rec,axis in ((r1,a1),(r2,a2)):
            pid,point,normal=rec; tri=panels[pid][0]
            idx=int(np.argmin(np.linalg.norm(tri-point,axis=1)))
            att.append(dict(panel=("panel",pid),dap=jid,pp=local[pid][idx],
                dp=np.zeros(3),pa=np.array([0.,0.,1.]),da=axis.copy(),axis=unit(normal)))
    ids=sorted(poses,key=lambda x:(x[0],x[1]))
    assert len(ids)==20 and len(att)==24
    return poses,ids,att

def residual(poses,att):
    out=[]
    for a in att:
        Rp,pp=poses[a["panel"]]; Rd,pd=poses[a["dap"]]
        xp=pp+Rp@a["pp"]; xd=pd+Rd@a["dp"]
        ap=Rp@a["pa"]; ad=Rd@a["da"]
        ax=a["axis"]; ref=np.array([1.,0.,0.])
        if abs(ax@ref)>0.8: ref=np.array([0.,1.,0.])
        q1=unit(np.cross(ax,ref)); q2=unit(np.cross(ax,q1))
        out.extend(xp-xd); cross=np.cross(ap,ad)
        out.extend((q1@cross,q2@cross))
    return np.asarray(out)
def retract(poses,ids,v,t):
    out={}
    for i,b in enumerate(ids):
        z=v[6*i:6*i+6]; R,p=poses[b]
        out[b]=(exp_so3(t*z[3:])@R,p+t*z[:3])
    return out
def jacobian(poses,ids,att,step=2e-6):
    n=6*len(ids); J=np.zeros((5*len(att),n)); z=np.zeros(n)
    for k in range(n):
        d=z.copy(); d[k]=step
        J[:,k]=(residual(retract(poses,ids,d,1),att)-residual(retract(poses,ids,d,-1),att))/(2*step)
    return J
def branch_tangent(lam,eps=2e-6):
    p,ids,att=build(lam); plus,ip,_=build(lam+eps); minus,im,_=build(lam-eps)
    assert ids==ip==im
    v=[]
    for b in ids:
        Rp,xp=plus[b]; Rm,xm=minus[b]
        v.extend((xp-xm)/(2*eps)); v.extend(log_so3(Rp@Rm.T)/(2*eps))
    v=np.asarray(v); return p,ids,att,v/np.linalg.norm(v)
def rigid_modes(poses,ids):
    G=np.zeros((6*len(ids),6))
    for i,b in enumerate(ids):
        _,p=poses[b]; G[6*i:6*i+3,:3]=np.eye(3)
        G[6*i:6*i+3,3:]=-skew(p); G[6*i+3:6*i+6,3:]=np.eye(3)
    return G
def audit_sample(lam):
    poses,ids,att,v=branch_tangent(lam); F0=residual(poses,att); J=jacobian(poses,ids,att)
    U,s,Vh=np.linalg.svd(J,full_matrices=True); rank=int(np.sum(s>max(1e-9,s[0]*1e-9)))
    Y=U[:,rank:]; Q,_=np.linalg.qr(rigid_modes(poses,ids))
    N=Vh[rank:,:].T; P=N-Q@(Q.T@N)
    projected_modes,ps,_=np.linalg.svd(P,full_matrices=False)
    mode=projected_modes[:,0]; alignment=abs(float(v@mode))
    hess={}
    for h in (2e-3,1e-3,5e-4):
        H=(residual(retract(poses,ids,v,h),att)-2*F0+residual(retract(poses,ids,v,-h),att))/h**2
        proj=Y.T@H
        hess[str(h)]={"norm_Hvv":float(np.linalg.norm(H)),
            "norm_left_null_projection":float(np.linalg.norm(proj)),
            "max_abs_left_null_component":float(np.max(np.abs(proj)))}
    jv=float(np.linalg.norm(J@v)); obstruction=max(x["norm_left_null_projection"] for x in hess.values())
    passed=np.linalg.norm(F0)<1e-10 and rank==113 and jv<1e-7 and alignment>0.99999 and obstruction<1e-7
    return {"lambda":float(lam),"status":"PASS" if passed else "FAIL",
        "closure_residual_norm":float(np.linalg.norm(F0)),"jacobian_shape":list(J.shape),
        "jacobian_rank":rank,"right_nullity":int(J.shape[1]-rank),"left_nullity":int(J.shape[0]-rank),
        "smallest_nonzero_singular_value":float(s[rank-1]),"tangent_constraint_residual":jv,
        "alignment_with_independent_jacobian_null_mode":alignment,
        "projected_internal_null_singular_values":ps.tolist(),"second_order":hess,
        "max_left_null_obstruction_over_step_sizes":obstruction}
def audit():
    samples=[0.1,0.2,1/3,0.4,0.49]; rows=[audit_sample(x) for x in samples]
    return {"status":"PASS" if all(x["status"]=="PASS" for x in rows) else "FAIL",
        "model":"Stachel HEUREKA tetrahedral M_T; ideal rigid binary-DAP model",
        "bodies":20,"revolute_joints":24,"scalar_closure_constraints":120,
        "tangent_source":"independent finite difference of exact lambda-coordinate body poses",
        "jacobian_method":"central finite differences in world-twist coordinates",
        "rank_tolerance":"max(1e-9, 1e-9*s_max)",
        "second_order_condition":"Y^T H[v,v]=0, Y spans ker(J^T)",
        "sample_parameters":samples,"samples":rows,
        "scope":["M_T is distinct from M_O; no Case-3 obstruction is imported.",
          "A pass is a local second-order compatibility result, not a global continuation proof.",
          "Ideal zero-thickness panels and rigid binary DAP sectors only.",
          "No collision, thickness, clearance, load, CAD, or full 64-TG immersion validation."]}
def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument("--output",type=Path)
    args=parser.parse_args(); report=audit(); rendered=json.dumps(report,indent=2)
    if args.output: args.output.write_text(rendered+"\n",encoding="utf-8")
    print(rendered)
    if report["status"]!="PASS": raise SystemExit("M_T second-order audit failed")
if __name__=="__main__": main()
