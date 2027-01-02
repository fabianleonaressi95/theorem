#!/usr/bin/env python3
"""GEOM-NARESSI-38: derive the B7 half-turn lift from the BGTD local coframes."""
import json, math, sys
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"scripts"/"audits"))
from b7_intrinsic_sheaf_exact_verify import build_b7_geometry
from b7_bgtd_sheaf_torsion_bridge import get_bgtd_lc_angles, build_twisted_operators
from b7_covariant_cartan_sheaf_connection import compute_face_cartan_vectors, build_cartan_coupled_D1, build_dirac_88
OUT=ROOT/"audits"/"GEOM_NARESSI_38_B7_CARTAN_COFRAME_LIFT.json"
N_HALF=192
AMP=0.25
KAPPA=1.0

def rot(a):
    c,s=math.cos(float(a)),math.sin(float(a))
    return np.array([[c,-s],[s,c]],dtype=float)

def alpha_at(base,te,ta,theta):
    return base+AMP*(math.cos(theta)*te+math.sin(theta)*ta)

def operator_at(geom,alpha):
    D0,D1=build_twisted_operators(geom,alpha)
    T=compute_face_cartan_vectors(geom,alpha)
    D1k=build_cartan_coupled_D1(geom,D1,T,KAPPA)
    H=build_dirac_88(D0,D1k)
    return 0.5*(H+H.T)

def zero_frame(H):
    vals,vecs=np.linalg.eigh(H)
    mask=np.abs(vals)<1e-8
    if int(mask.sum())!=4:
        raise AssertionError(f"kernel rank changed: {int(mask.sum())}")
    return vecs[:,mask],float(np.min(np.abs(vals[~mask])))

def polar_step(W,V):
    U,s,Vh=np.linalg.svd(W.T@V)
    if float(np.min(s))<1e-8: raise AssertionError("Kato overlap lost rank")
    return V@(Vh.T@U.T),s

def face_data(geom):
    # This is the same regular-heptagon embedding used by the BGTD angle generator.
    verts={"A":np.array([0.,0.,1.]),"B":np.array([0.,0.,-1.])}
    for i in range(7):
        a=2*math.pi*i/7
        verts[f"v{i}"]=np.array([math.cos(a),math.sin(a),0.])
    frames={}
    for fn,vf,_ in geom["faces"]:
        p0,p1,p2=(verts[n] for n in vf)
        ex=(p1-p0)/np.linalg.norm(p1-p0)
        normal=np.cross(p1-p0,p2-p0); normal/=np.linalg.norm(normal)
        ey=np.cross(normal,ex)
        frames[fn]=np.column_stack((ex,ey))
    return verts,frames

def build_coframe_lift(geom,alpha_target):
    """Map each source stalk frame to the target stalk frame via BGTD transport."""
    vi,ei=geom["v_idx"],geom["e_idx"]
    faces=geom["faces"]
    fi={name:i for i,(name,_,_) in enumerate(faces)}
    vmap={"A":"B","B":"A"}
    for i in range(7): vmap[f"v{i}"]=f"v{6-i}"
    fmap={}
    for i in range(7):
        fmap[f"U{i}"]=f"L{(5-i)%7}"
        fmap[f"L{i}"]=f"U{(5-i)%7}"
    emap={}; esign={}
    for i in range(7):
        emap[f"e{i}"]=f"e{(5-i)%7}"; esign[f"e{i}"]=-1
        emap[f"a{i}"]=f"b{6-i}"; esign[f"a{i}"]=1
        emap[f"b{i}"]=f"a{6-i}"; esign[f"b{i}"]=1

    # Face adjacency: R-frame -> L-frame is rot(+alpha); L -> R is rot(-alpha).
    edge_LR=[]
    for i in range(7): edge_LR.append((f"U{i}",f"L{i}"))
    for i in range(7): edge_LR.append((f"U{i}",f"U{(i-1)%7}"))
    for i in range(7): edge_LR.append((f"L{(i-1)%7}",f"L{i}"))
    adj={fn:[] for fn,_,_ in faces}
    for (L,R),a in zip(edge_LR,alpha_target):
        adj[R].append((L,rot(a)))
        adj[L].append((R,rot(-a)))
    def transport_at_vertex(v,src,tgt):
        if src==tgt:return np.eye(2)
        queue=[src]; parent={src:None}; step={}
        for cur in queue:
            for nxt,T in adj[cur]:
                if v not in next(vf for fn,vf,_ in faces if fn==nxt) or nxt in parent: continue
                parent[nxt]=cur; step[nxt]=T; queue.append(nxt)
        if tgt not in parent: raise AssertionError(f"no dual-star path {v}: {src}->{tgt}")
        path=[]; cur=tgt
        while cur!=src:
            path.append(step[cur]); cur=parent[cur]
        P=np.eye(2)
        for T in reversed(path): P=T@P
        return P

    def ref_face(v):
        return next(fn for fn,vf,_ in faces if v in vf)

    S=np.zeros((88,88))
    # C0: the source reference face is carried by the half-turn, then transported
    # inside the target vertex star to the target's canonical reference face.
    for name,j in vi.items():
        target=vmap[name]
        fsrc=ref_face(name)
        fimage=fmap[fsrc]
        ftgt=ref_face(target)
        Q=transport_at_vertex(target,fimage,ftgt)
        jt=vi[target]
        S[2*jt:2*jt+2,2*j:2*j+2]=Q

    # C1: edge stalks are framed by their left face. For reversed equatorial
    # edges the image left face is the target right face, so BGTD transport
    # to the target left frame is essential (not the identity).
    for name,j in ei.items():
        target=emap[name]; jt=ei[target]
        Lsrc=next(L for (L,R),en in zip(edge_LR,[f"e{i}" for i in range(7)]+[f"a{i}" for i in range(7)]+[f"b{i}" for i in range(7)]) if en==name)
        Limage=fmap[Lsrc]
        Ltarget=next(L for (L,R),en in zip(edge_LR,[f"e{i}" for i in range(7)]+[f"a{i}" for i in range(7)]+[f"b{i}" for i in range(7)]) if en==target)
        if Limage==Ltarget:
            Q=np.eye(2)
        else:
            Q=next(T for nxt,T in adj[Limage] if nxt==Ltarget)
        S[18+2*jt:18+2*jt+2,18+2*j:18+2*j+2]=esign[name]*Q

    # C2 stalks are already expressed in their own oriented face frames.
    for name,j in fi.items():
        jt=fi[fmap[name]]
        S[60+2*jt:60+2*jt+2,60+2*j:60+2*j+2]=np.eye(2)
    return S

def main():
    geom=build_b7_geometry()
    base,_=get_bgtd_lc_angles()
    te=np.zeros(21); te[:7]=0.25
    ta=np.zeros(21); ta[7:14]=0.25; ta[14:21]=-0.25
    cov=[]; invol=[]; orth=[]; seams=[]; overlaps=[]; gaps=[]
    V0,_=zero_frame(operator_at(geom,alpha_at(base,te,ta,0.0)))
    W=V0.copy()
    S0=None
    for j in range(N_HALF+1):
        th=math.pi*j/N_HALF
        a0=alpha_at(base,te,ta,th)
        a1=alpha_at(base,te,ta,th+math.pi)
        H0=operator_at(geom,a0); H1=operator_at(geom,a1)
        S=build_coframe_lift(geom,a1)
        cov.append(float(np.linalg.norm(S@H0@S.T-H1,ord="fro")))
        S_reverse=build_coframe_lift(geom,a0)
        invol.append(float(np.linalg.norm(S_reverse@S-np.eye(88),ord="fro")))
        orth.append(float(np.linalg.norm(S.T@S-np.eye(88),ord="fro")))
        if j==0:S0=S
        V,gap=zero_frame(H0); gaps.append(gap)
        if j>0:
            W,sv=polar_step(W,V); overlaps.append(float(np.min(sv)))
    Hpi=operator_at(geom,alpha_at(base,te,ta,math.pi))
    Vpi,gappi=zero_frame(Hpi)
    seam=float(np.linalg.norm((np.eye(88)-Vpi@Vpi.T)@(S0@V0),ord="fro"))
    A=W.T@S0@V0
    Aorth=float(np.linalg.norm(A.T@A-np.eye(4)))
    Ainvol=float(np.linalg.norm(A@A-np.eye(4)))
    ev=np.linalg.eigvals(A)
    result={
      "audit":"GEOM_NARESSI_38_B7_CARTAN_COFRAME_LIFT",
      "status":"NUMERIC diagnostic; coframe action derived from stalk reference frames and BGTD transport",
      "lift":"C0 vertex reference-face transport; C1 left-face transport for reversed equatorial edges; C2 oriented face frames",
      "max_family_covariance_frobenius":max(cov),
      "min_family_covariance_frobenius":min(cov),
      "max_S_reverse_composition_error":max(invol),
      "max_S_orthogonality_error":max(orth),
      "minimum_spectral_gap":min(min(gaps),gappi),
      "minimum_adjacent_Kato_overlap":min(overlaps),
      "endpoint_kernel_seam_residual":seam,
      "induced_4x4_matrix":A.tolist(),
      "induced_orthogonality_error":Aorth,
      "induced_involution_error":Ainvol,
      "induced_eigenvalues_real_imag":sorted([[float(z.real),float(z.imag)] for z in ev],key=lambda z:(round(z[0],9),round(z[1],9))),
      "plus_rank_if_involution":int(round(np.trace((np.eye(4)+A)/2))) if Ainvol<1e-6 else None,
      "minus_rank_if_involution":int(round(np.trace((np.eye(4)-A)/2))) if Ainvol<1e-6 else None,
      "interpretation":[
       "The fibre maps are not selected freely: they are computed from the canonical reference-face frames and the BGTD dual-star transport.",
       "A rank-two split is reported only if the induced matrix is numerically an orthogonal involution.",
       "A Majorana identification still requires an independent exact intertwiner."
      ]
    }
    OUT.write_text(json.dumps(result,indent=2),encoding="utf-8")
    print("max covariance:",max(cov))
    print("max reverse-composition error:",max(invol),"max orthogonality:",max(orth))
    print("seam residual:",seam,"A orth:",Aorth,"A invol:",Ainvol)
    print("A eigenvalues:",result["induced_eigenvalues_real_imag"])

if __name__=="__main__":main()
