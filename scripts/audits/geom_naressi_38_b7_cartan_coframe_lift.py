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

def connection_half_turn_audit(geom,alpha):
    """Compare BGTD angles with the connection pushed forward by the
    ambient half-turn, including the induced rotations of face coframes.
    Residuals are wrapped modulo 2*pi.
    """
    _,frames=face_data(geom)
    c,s=math.cos(12*math.pi/7),math.sin(12*math.pi/7)
    R=np.array([[c,s,0.0],[s,-c,0.0],[0.0,0.0,-1.0]])
    fmap={}
    for i in range(7):
        fmap[f"U{i}"]=f"L{(5-i)%7}"
        fmap[f"L{i}"]=f"U{(5-i)%7}"
    chi={}
    for src,tgt in fmap.items():
        Q=frames[tgt].T @ R @ frames[src]
        chi[src]=math.atan2(float(Q[1,0]),float(Q[0,0]))
    # Source dual edge orientation and target edge index.
    edge_LR=[]
    for i in range(7): edge_LR.append((f"U{i}",f"L{i}"))
    for i in range(7): edge_LR.append((f"U{i}",f"U{(i-1)%7}"))
    for i in range(7): edge_LR.append((f"L{(i-1)%7}",f"L{i}"))
    target_index={}
    for i in range(7):
        target_index[i]=(5-i)%7
        target_index[7+i]=14+(6-i)
        target_index[14+i]=7+(6-i)
    predicted=np.zeros(21)
    for k,(L,Rface) in enumerate(edge_LR):
        j=target_index[k]
        TL,TR=edge_LR[j]
        imageL,imageR=fmap[L],fmap[Rface]
        if imageL==TL and imageR==TR:
            predicted[j]=alpha[k]+chi[L]-chi[Rface]
        elif imageL==TR and imageR==TL:
            predicted[j]=-alpha[k]+chi[Rface]-chi[L]
        else:
            raise AssertionError(f"face incidence map mismatch on edge {k}: {imageL,imageR} vs {TL,TR}")
    delta=(predicted-alpha+math.pi)%(2*math.pi)-math.pi
    return {"predicted_angles":predicted.tolist(),
            "actual_angles":np.asarray(alpha).tolist(),
            "wrapped_residuals":delta.tolist(),
            "max_abs_wrapped_residual":float(np.max(np.abs(delta)))}

def build_coframe_lift(geom,alpha_target):
    """Induce the half-turn on the canonical stalk frames, including BGTD
    transport inside target vertex stars and across target edges.

    First carry a source face frame by the ambient half-turn to its image
    face. Then use the BGTD connection at alpha_target to express that
    carried vector in the target stalk's canonical reference frame.
    """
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

    verts,frames=face_data(geom)
    c,s=math.cos(12*math.pi/7),math.sin(12*math.pi/7)
    R=np.array([[c,s,0.0],[s,-c,0.0],[0.0,0.0,-1.0]])
    def frame_map(source_face,target_face):
        return frames[target_face].T @ R @ frames[source_face]

    def ref_face(v):
        return next(fn for fn,vf,_ in faces if v in vf)

    # The BGTD dual connection is used only after the ambient map has
    # landed in the image face. This is the missing change of frame in v0.
    edge_LR=[]
    for i in range(7): edge_LR.append((f"U{i}",f"L{i}"))
    for i in range(7): edge_LR.append((f"U{i}",f"U{(i-1)%7}"))
    for i in range(7): edge_LR.append((f"L{(i-1)%7}",f"L{i}"))
    def rot_angle(a):
        return rot(a)
    face_adj={fn:[] for fn,_,_ in faces}
    for eid,(L,Rface) in enumerate(edge_LR):
        ang=float(alpha_target[eid])
        face_adj[Rface].append((L,rot_angle(ang)))
        face_adj[L].append((Rface,rot_angle(-ang)))

    def shortest_star_paths(vertex,src,tgt):
        if src==tgt: return [[src]]
        allowed={fn for fn,vs,_ in faces if vertex in vs}
        dist={src:0}; queue=[src]
        for cur in queue:
            for nxt,_ in face_adj[cur]:
                if nxt in allowed and nxt not in dist:
                    dist[nxt]=dist[cur]+1; queue.append(nxt)
        if tgt not in dist:
            raise AssertionError(f"no BGTD path in star of {vertex}: {src}->{tgt}")
        paths=[]
        def walk(cur,path):
            if cur==tgt:
                paths.append(path); return
            for nxt,_ in face_adj[cur]:
                if nxt in allowed and dist.get(nxt)==dist[cur]+1 and dist[nxt]<=dist[tgt]:
                    walk(nxt,path+[nxt])
        walk(src,[src])
        return paths

    # Pair paths under the half-turn. At a fixed vertex, explicitly test
    # whether a shortest path is invariant under reflection plus reversal.
    star_paths={}
    path_audit={}
    for name in sorted(vi):
        if name in star_paths: continue
        mate=vmap[name]
        src=fmap[ref_face(name)]
        tgt=ref_face(mate)
        candidates=sorted(shortest_star_paths(mate,src,tgt))
        if mate==name:
            symmetric=[p for p in candidates if p==list(reversed([fmap[x] for x in p]))]
            chosen=symmetric[0] if symmetric else candidates[0]
            reflected=list(reversed([fmap[x] for x in chosen]))
            star_paths[name]=chosen
            star_faces={fn for fn,vs,_ in faces if name in vs}
            star_edges={(a,b) for a in star_faces for b,_ in face_adj[a] if b in star_faces}
            fixed_faces=[x for x in star_faces if fmap[x]==x]
            invariant_edges=[(a,b) for a,b in star_edges if fmap[a]==b and fmap[b]==a]
            no_equivariant_walk=(len(fixed_faces)==0 and len(invariant_edges)==0)
            path_audit[name]={"mate":mate,"path":chosen,"reflected_path":reflected,
                              "equivariant":bool(symmetric),
                              "no_equivariant_shortest_path":not bool(symmetric),
                              "shortest_path_count":len(candidates),
                              "fixed_faces_in_star":fixed_faces,
                              "involution_invariant_star_edges":invariant_edges,
                              "no_equivariant_walk_by_midpoint_obstruction":no_equivariant_walk}
        else:
            chosen=candidates[0]
            mate_path=list(reversed([fmap[x] for x in chosen]))
            # The path is computed in the STAR OF mate (the target vertex).
            # Store it under mate, because transport_star(target, ...) indexes
            # by the target vertex. Its reflected/reversed partner belongs to name.
            star_paths[mate]=chosen
            star_paths[name]=mate_path
            path_audit[name]={"mate":mate,"path":mate_path,"mate_path":chosen,
                              "equivariant":True,"no_equivariant_shortest_path":False}
            path_audit[mate]={"mate":name,"path":chosen,"mate_path":mate_path,
                              "equivariant":True,"no_equivariant_shortest_path":False}

    def transport_star(vertex,src,tgt):
        path=star_paths[vertex]
        if path[0]!=src or path[-1]!=tgt:
            raise AssertionError(f"equivariant path endpoint mismatch at {vertex}: {path}, expected {src}->{tgt}")
        P=np.eye(2)
        for a,b in zip(path,path[1:]):
            T=next(T for nxt,T in face_adj[a] if nxt==b)
            P=T@P
        return P

    S=np.zeros((88,88))
    # C0: ambient half-turn to the image face, then BGTD transport in
    # the target vertex star to its canonical reference face.
    for name,j in vi.items():
        target=vmap[name]
        fsrc=ref_face(name)
        fimage=fmap[fsrc]
        ftgt=ref_face(target)
        Q=transport_star(target,fimage,ftgt) @ frame_map(fsrc,fimage)
        jt=vi[target]
        S[2*jt:2*jt+2,2*j:2*j+2]=Q

    # C1: carry the source left-face frame to its image, then cross the
    # target edge if the image face is its right face.
    edge_names=[f"e{i}" for i in range(7)]+[f"a{i}" for i in range(7)]+[f"b{i}" for i in range(7)]
    for name,j in ei.items():
        target=emap[name]; jt=ei[target]
        Lsrc=edge_LR[j][0]
        Limage=fmap[Lsrc]
        Ltarget,Rtarget=edge_LR[jt]
        Q=frame_map(Lsrc,Limage)
        if Limage==Rtarget:
            Q=rot_angle(float(alpha_target[jt])) @ Q
        elif Limage!=Ltarget:
            raise AssertionError(f"image face {Limage} is not incident to target edge {target}")
        S[18+2*jt:18+2*jt+2,18+2*j:18+2*j+2]=esign[name]*Q

    # C2: the face stalk is already in its own oriented face frame.
    for name,j in fi.items():
        jt=fi[fmap[name]]
        S[60+2*jt:60+2*jt+2,60+2*j:60+2*j+2]=frame_map(name,fmap[name])
    return S

def incidence_intertwiner_audit(geom,alpha0,alpha1,S):
    """Resolve Dirac off-diagonal defects into individual edge/face incidences."""
    D00,D10=build_twisted_operators(geom,alpha0)
    D01,D11=build_twisted_operators(geom,alpha1)
    T0=compute_face_cartan_vectors(geom,alpha0)
    T1=compute_face_cartan_vectors(geom,alpha1)
    D10k=build_cartan_coupled_D1(geom,D10,T0,KAPPA)
    D11k=build_cartan_coupled_D1(geom,D11,T1,KAPPA)
    S0=S[:18,:18]; S1=S[18:60,18:60]; S2=S[60:88,60:88]
    R0=S1@D00-D01@S0
    R1=S2@D10k-D11k@S1
    edge_names=[name for name,_,_ in geom["edges"]]
    face_names=[name for name,_,_ in geom["faces"]]
    edge_rows=[]
    incidence_rows=[]
    for i,(name,u,v) in enumerate(geom["edges"]):
        block=R0[2*i:2*i+2,:]
        edge_rows.append({"edge":name,"residual":float(np.linalg.norm(block))})
        for endpoint in (u,v):
            j=geom["v_idx"][endpoint]
            local=R0[2*i:2*i+2,2*j:2*j+2]
            incidence_rows.append({"edge":name,"vertex":endpoint,"residual":float(np.linalg.norm(local))})
    face_rows=[]
    for i,name in enumerate(face_names):
        block=R1[2*i:2*i+2,:]
        face_rows.append({"face":name,"residual":float(np.linalg.norm(block))})
    return {
      "D0_intertwiner_frobenius":float(np.linalg.norm(R0)),
      "D1_cartan_intertwiner_frobenius":float(np.linalg.norm(R1)),
      "D0_by_edge":sorted(edge_rows,key=lambda x:-x["residual"]),
      "D0_by_incidence":sorted(incidence_rows,key=lambda x:-x["residual"]),
      "D1_by_face":sorted(face_rows,key=lambda x:-x["residual"]),
      "cartan_torsion_covariance_frobenius":float(np.linalg.norm(S2@T0.reshape(-1)-T1.reshape(-1)))
    }

def main():
    geom=build_b7_geometry()
    base,_=get_bgtd_lc_angles()
    connection_symmetry=connection_half_turn_audit(geom,base)
    te=np.zeros(21); te[:7]=0.25
    ta=np.zeros(21); ta[7:14]=0.25; ta[14:21]=-0.25
    cov=[]; invol=[]; orth=[]; seams=[]; overlaps=[]; gaps=[]
    block_cov={f"{a}{b}":[] for a in range(3) for b in range(3)}
    block_slices=[slice(0,18),slice(18,60),slice(60,88)]
    V0,_=zero_frame(operator_at(geom,alpha_at(base,te,ta,0.0)))
    W=V0.copy()
    S0=None
    for j in range(N_HALF+1):
        th=math.pi*j/N_HALF
        a0=alpha_at(base,te,ta,th)
        a1=alpha_at(base,te,ta,th+math.pi)
        H0=operator_at(geom,a0); H1=operator_at(geom,a1)
        S=build_coframe_lift(geom,a1)
        if j==0:
            incidence_audit=incidence_intertwiner_audit(geom,a0,a1,S)
        residual=S@H0@S.T-H1
        cov.append(float(np.linalg.norm(residual,ord="fro")))
        for a in range(3):
            for b in range(3):
                block_cov[f"{a}{b}"].append(float(np.linalg.norm(residual[block_slices[a],block_slices[b]],ord="fro")))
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
      "lift":"C0/C1/C2 induced embedded coframe coordinate maps F_target^T R F_source",
      "max_family_covariance_frobenius":max(cov),
      "max_covariance_by_C0_C1_C2_block":{k:max(v) for k,v in block_cov.items()},
      "min_family_covariance_frobenius":min(cov),
      "max_S_reverse_composition_error":max(invol),
      "max_S_orthogonality_error":max(orth),
      "minimum_spectral_gap":min(min(gaps),gappi),
      "BGTD_connection_half_turn_audit":connection_symmetry,
      "equivariant_vertex_star_paths":path_audit,
      "incidence_intertwiner_audit":incidence_audit,
      "minimum_adjacent_Kato_overlap":min(overlaps),
      "endpoint_kernel_seam_residual":seam,
      "induced_4x4_matrix":A.tolist(),
      "induced_orthogonality_error":Aorth,
      "induced_involution_error":Ainvol,
      "induced_eigenvalues_real_imag":sorted([[float(z.real),float(z.imag)] for z in ev],key=lambda z:(round(z[0],9),round(z[1],9))),
      "plus_rank_if_involution":int(round(np.trace((np.eye(4)+A)/2))) if Ainvol<1e-6 else None,
      "minus_rank_if_involution":int(round(np.trace((np.eye(4)-A)/2))) if Ainvol<1e-6 else None,
      "interpretation":[
       "The fibre maps are not selected freely: they are induced by the ambient proper half-turn between canonical embedded coframes.",
       "A rank-two split is reported only if the induced matrix is numerically an orthogonal involution.",
       "A Majorana identification still requires an independent exact intertwiner."
      ]
    }
    OUT.write_text(json.dumps(result,indent=2),encoding="utf-8")
    print("max covariance:",max(cov))
    print("max reverse-composition error:",max(invol),"max orthogonality:",max(orth))
    print("seam residual:",seam,"A orth:",Aorth,"A invol:",Ainvol)
    print("A eigenvalues:",result["induced_eigenvalues_real_imag"])
    print("BGTD half-turn connection residual:",connection_symmetry["max_abs_wrapped_residual"])
    print("max covariance by (C0,C1,C2) block:",result["max_covariance_by_C0_C1_C2_block"])
    print("D0 incidence defect:",incidence_audit["D0_intertwiner_frobenius"],"largest edges:",incidence_audit["D0_by_edge"][:5],"largest endpoint incidences:",incidence_audit["D0_by_incidence"][:10])
    print("D1 incidence defect:",incidence_audit["D1_cartan_intertwiner_frobenius"],"largest:",incidence_audit["D1_by_face"][:5])
    print("Cartan torsion covariance defect:",incidence_audit["cartan_torsion_covariance_frobenius"])

if __name__=="__main__":main()
