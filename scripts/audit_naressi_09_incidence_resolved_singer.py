#!/usr/bin/env python3
"""Resolve dual face boundaries into edge-face incidences and audit Singer symmetry."""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent.parent
GAUGE_AUDIT=ROOT/"scripts"/"audits"/"q6_b7_c7_gauge_intertwining_audit.py"
N=7
TOL=2e-8

def rot(a):
    c,s=math.cos(a),math.sin(a)
    return np.array([[c,-s],[s,c]],dtype=float)

def edges():
    out=[]
    for i in range(N): out.append((N+i,i,f"e{i}",i))
    for i in range(N): out.append(((i-1)%N,i,f"a{i}",N+i))
    for i in range(N): out.append((N+i,N+(i-1)%N,f"b{i}",2*N+i))
    return out

def faces():
    out=[]
    out.append(("A",0,[((i-1)%N,i,N+i,+1) for i in list(range(1,N))+[0]]))
    out.append(("B",N,[(N+i,N+(i-1)%N,2*N+i,+1) for i in [0]+list(range(N-1,0,-1))]))
    for i in range(N):
        p=(i-1)%N
        out.append((f"v{i}",p,[(p,i,N+i,+1),(i,N+i,i,-1),
                               (N+i,N+p,2*N+i,+1),(N+p,p,p,+1)]))
    return out

def main():
    data=json.loads(subprocess.check_output([sys.executable,str(GAUGE_AUDIT)],text=True))
    alpha=np.asarray(data["bgtd_edge_angles_radians"],dtype=float)
    fit=np.asarray(data["fit_edge_angles_radians"],dtype=float)
    E,F=edges(),faces()
    assert len(E)==21 and sum(len(x[2]) for x in F)==42

    # Incidence-resolved target: one R^2 copy for each (face, boundary-edge).
    inc=[]
    lookup={}
    A=np.zeros((18,84))
    T=np.zeros((84,42))
    for fid,(name,base,cycle) in enumerate(F):
        orient=-1 if name in ("A","B") else 1
        for tail,head,eid,sign in cycle:
            start=head if sign==1 else tail
            current=start
            angle=0.0
            steps=0
            while current!=base:
                candidates=[x for x in cycle if x[0]==current]
                assert len(candidates)==1,(name,current,candidates)
                _t,nxt,idx,direction=candidates[0]
                angle+=direction*fit[idx]
                current=nxt
                steps+=1
                assert steps<=len(cycle)
            iid=len(inc)
            inc.append((fid,name,eid,sign,angle))
            lookup[(fid,eid)]=iid
            T[2*iid:2*iid+2,2*eid:2*eid+2]=np.eye(2)
            A[2*fid:2*fid+2,2*iid:2*iid+2]=orient*sign*rot(angle)

    # Edge shift and induced permutation of incidence labels.
    P1=np.zeros((42,42))
    for eid,(_t,_h,name,idx) in enumerate(E):
        if name[0]=="e": target=(idx+1)%N
        elif name[0]=="a": target=N+((idx-N+1)%N)
        else: target=2*N+((idx-2*N+1)%N)
        P1[2*target:2*target+2,2*eid:2*eid+2]=np.eye(2)

    face_target=[0,1]+[2+((i+1)%N) for i in range(N)]
    Q=np.zeros((84,84))
    for iid,(fid,name,eid,sign,angle) in enumerate(inc):
        _t,_h,ename,eidx=E[eid]
        if ename[0]=="e": te=(eidx+1)%N
        elif ename[0]=="a": te=N+((eidx-N+1)%N)
        else: te=2*N+((eidx-2*N+1)%N)
        tf=face_target[fid]
        tid=lookup[(tf,te)]
        Q[2*tid:2*tid+2,2*iid:2*iid+2]=np.eye(2)

    incidence_equiv=float(np.linalg.norm(T@P1-Q@T))
    incidence_order=float(np.linalg.norm(np.linalg.matrix_power(Q,7)-np.eye(84)))
    edge_order=float(np.linalg.norm(np.linalg.matrix_power(P1,7)-np.eye(42)))
    D1=A@T

    # Best local face-fibre map B_f for each source face f -> target face Sf.
    P2local=np.zeros((18,18))
    per_face={}
    max_local_res=0.0
    for fid,(name,_base,cycle) in enumerate(F):
        tf=face_target[fid]
        candidates=[]
        for _tail,_head,eid,_sign in cycle:
            te=next((j for j,(_t,_h,en,ix) in enumerate(E)
                     if (en[0]=="e" and ix==(eid%N+1)%N and en[0]==E[eid][2][0])
                     ),None)
            # Directly use the same orbit shift as P1.
            _t,_h,en,ix=E[eid]
            if en[0]=="e": te=(ix+1)%N
            elif en[0]=="a": te=N+((ix-N+1)%N)
            else: te=2*N+((ix-2*N+1)%N)
            si=lookup[(fid,eid)]
            ti=lookup[(tf,te)]
            As=A[2*fid:2*fid+2,2*si:2*si+2]
            At=A[2*tf:2*tf+2,2*ti:2*ti+2]
            candidates.append(At@np.linalg.inv(As))
        B=np.mean(candidates,axis=0)
        residuals=[float(np.linalg.norm(At - B@As))
                   for As,At in [(A[2*fid:2*fid+2,2*lookup[(fid,eid)]:2*lookup[(fid,eid)]+2],
                                  A[2*tf:2*tf+2,2*lookup[(tf,(N+((eid-N+1)%N) if E[eid][2][0]=="a" else (2*N+((eid-2*N+1)%N) if E[eid][2][0]=="b" else (eid+1)%N)))]:2*lookup[(tf,(N+((eid-N+1)%N) if E[eid][2][0]=="a" else (2*N+((eid-2*N+1)%N) if E[eid][2][0]=="b" else (eid+1)%N)))]+2])
                                 for _t,_h,eid,_sgn in cycle]]
        # Recompute residuals cleanly against all incidence pairs.
        residuals=[]
        for _t,_h,eid,_sgn in cycle:
            en=E[eid][2][0]; ix=E[eid][3]
            if en=="e": te=(ix+1)%N
            elif en=="a": te=N+((ix-N+1)%N)
            else: te=2*N+((ix-2*N+1)%N)
            si,ti=lookup[(fid,eid)],lookup[(tf,te)]
            As=A[2*fid:2*fid+2,2*si:2*si+2]
            At=A[2*tf:2*tf+2,2*ti:2*ti+2]
            residuals.append(float(np.linalg.norm(At-B@As)))
        P2local[2*tf:2*tf+2,2*fid:2*fid+2]=B
        mx=max(residuals)
        max_local_res=max(max_local_res,mx)
        per_face[name]={"target":F[tf][0],"best_fibre_map":B.tolist(),
                        "max_incidence_residual":mx,
                        "orthogonality_residual":float(np.linalg.norm(B.T@B-np.eye(2)))}

    aggregation_res=float(np.linalg.norm(A@Q-P2local@A))
    D1_intertwining=float(np.linalg.norm(D1@P1-P2local@D1))
    P2_order=float(np.linalg.norm(np.linalg.matrix_power(P2local,7)-np.eye(18)))

    result={
      "audit":"GEOM_NARESSI_09_INCIDENCE_RESOLVED_SINGER",
      "status":"EXACT_INCIDENCE_EQUIVARIANCE_WITH_NONNATURAL_AGGREGATION",
      "dimensions":{"incidences":42,"incidence_stalks":84,"edges":21,"faces":9},
      "incidence_differential_equivariance_residual":incidence_equiv,
      "incidence_action_order7_residual":incidence_order,
      "edge_action_order7_residual":edge_order,
      "reconstruction_D1_equals_aggregation_times_incidence_map":float(np.linalg.norm(D1-A@T)),
      "best_local_face_maps":per_face,
      "max_local_face_map_incidence_residual":max_local_res,
      "aggregation_equivariance_residual":aggregation_res,
      "aggregated_D1_equivariance_residual":D1_intertwining,
      "local_face_map_order7_residual":P2_order,
      "interpretation":"The incidence-resolved map is exactly C7-equivariant. Collapsing all edge-face incidences to one face stalk is not equivariant for the best local face-fibre maps; this retains the path/transport data instead of forcing a false face action."
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    assert incidence_equiv<TOL and incidence_order<TOL and edge_order<TOL

if __name__=="__main__":
    main()
