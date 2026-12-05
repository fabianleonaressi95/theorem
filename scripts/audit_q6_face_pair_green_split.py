"""Archive-backed split of Q6 parent-face Gram into fine Green and coarse subtraction."""
from __future__ import annotations
import argparse, json
import numpy as np
from scipy.sparse.linalg import splu
from scripts.audit_rgs_q6_triplet_codifferential import load_archived_triplets
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses

def parent_face_key(face,n):
    axes=tuple(k for k in range(6) if len({v[k] for v in face})>1)
    fixed_axes=[k for k in range(6) if k not in axes]
    return axes,tuple(face[0][k]//n for k in fixed_axes)

def parent_face_corners(key):
    axes,fixed=key; fixed_axes=[k for k in range(6) if k not in axes]; out=set()
    for bits in ((0,0),(0,1),(1,0),(1,1)):
        v=[0]*6
        for a,x in zip(fixed_axes,fixed): v[a]=x
        for a,x in zip(axes,bits): v[a]=x
        out.add(tuple(v))
    return out

def classify_face_pair(a,b):
    shared=len(set(a)&set(b))
    if shared==2: return "shared_edge"
    if shared==1: return "shared_vertex"
    if shared==0: return "disjoint"
    raise ValueError(f"unexpected shared-corner count {shared}")

def build_parent_face_sources(fine,I1Y):
    local_m1=np.array([[1/3,1/6,0,0],[1/6,1/3,0,0],[0,0,1/3,1/6],[0,0,1/6,1/3]],float)
    vi={v:i for i,v in enumerate(fine.vertices)}; ei={e:i for i,e in enumerate(fine.edges)}
    blocks={}; total=np.zeros((len(fine.vertices),I1Y.shape[1]))
    for face in fine.faces:
        p00,p10,p11,p01=face; corners=(p00,p10,p11,p01)
        vids=np.asarray([vi[p] for p in corners])
        ledges=((p00,p10),(p01,p11),(p00,p01),(p10,p11))
        eids=[]; signs=[]
        for a,b in ledges:
            key=(a,b) if a<b else (b,a)
            eids.append(ei[key]); signs.append(1.0 if (a,b)==key else -1.0)
        flux=local_m1@(np.asarray(signs)[:,None]*I1Y[np.asarray(eids)])
        inc=np.zeros((4,4))
        for k,(a,b) in enumerate(ledges):
            inc[k,corners.index(a)]=-1.0; inc[k,corners.index(b)]=1.0
        contribution=np.zeros_like(total); contribution[vids]=inc.T@flux
        total+=contribution
        key=parent_face_key(face,fine.n)
        blocks.setdefault(key,np.zeros_like(total)); blocks[key]+=contribution
    return blocks,total

def matrix_blocks(m):
    return {"AA_trace":float(np.trace(m[:3,:3])),"AB_trace":float(np.trace(m[:3,3:])),
            "BA_trace":float(np.trace(m[3:,:3])),"BB_trace":float(np.trace(m[3:,3:])),
            "frobenius_norm":float(np.linalg.norm(m,"fro"))}

def decompose_face_pair_gram(mass,A,B,corners):
    B=np.asarray(B,float); nf=B.shape[1]; nc=B.shape[2]
    flat=B.reshape(B.shape[0],-1)
    ml=splu(mass.tocsc()) if hasattr(mass,"tocsc") else None
    fine=(ml.solve(flat) if ml else np.linalg.solve(mass,flat)).reshape(B.shape)
    crhs=np.asarray(A.T@flat).reshape(A.shape[1],nf,nc)
    cg=A.T@(mass@A); cg=cg.tocsc() if hasattr(cg,"tocsc") else np.asarray(cg)
    cl=splu(cg) if hasattr(cg,"tocsc") else None
    cgreen=(cl.solve(crhs.reshape(cg.shape[0],-1)) if cl else np.linalg.solve(cg,crhs.reshape(cg.shape[0],-1))).reshape(crhs.shape)
    cats={k:{"count":0,"fine":np.zeros((nc,nc)),"coarse":np.zeros((nc,nc))}
          for k in ("shared_edge","shared_vertex","disjoint")}
    sf=np.zeros((nc,nc)); sc=np.zeros((nc,nc))
    for i in range(nf):
        sf+=B[:,i,:].T@fine[:,i,:]; sc+=crhs[:,i,:].T@cgreen[:,i,:]
        for j in range(i+1,nf):
            item=cats[classify_face_pair(corners[i],corners[j])]
            item["count"]+=1
            item["fine"]+=B[:,i,:].T@fine[:,j,:]
            item["coarse"]+=crhs[:,i,:].T@cgreen[:,j,:]
    out={"self":{"fine_green_trace":float(np.trace(sf)),"coarse_subtraction_trace":float(np.trace(sc)),
                 "net_trace":float(np.trace(sf-sc)),"fine_green_blocks":matrix_blocks(sf),
                 "coarse_subtraction_blocks":matrix_blocks(sc),"net_blocks":matrix_blocks(sf-sc)},
         "categories":{}}
    for k,v in cats.items():
        f,c=v["fine"],v["coarse"]; net=f-c
        out["categories"][k]={"unordered_face_pairs":v["count"],
          "fine_green_trace_sum":float(np.trace(f)),"coarse_subtraction_trace_sum":float(np.trace(c)),
          "net_trace_sum":float(np.trace(net)),"fine_green_blocks":matrix_blocks(f),
          "coarse_subtraction_blocks":matrix_blocks(c),"net_blocks":matrix_blocks(net)}
    return out

def audit_face_pair_green(rgs_bundle,a13_bundle,n_values=(2,3,4)):
    Y,provenance=load_archived_triplets(rgs_bundle,a13_bundle); rows=[]; coarse_ref=None; drift=0.0
    # The n=1 parent-face source is the exact coarse reference for the
    # face-local load identity proved in research/Q6_FACE_PAIR_COARSE_LOAD_INVARIANCE.md.
    coarse,_,_,I1c, _ = build_commuting_prolongations(1)
    coarse_blocks,_ = build_parent_face_sources(coarse,Y)
    coarse_keys=sorted(coarse_blocks)
    coarse_reference=np.stack([coarse_blocks[k] for k in coarse_keys],axis=1)
    for n in n_values:
        coarse,fine,P0,P1,_=build_commuting_prolongations(int(n))
        I0=P0.astype(float)/(n*n); I1=P1.astype(float)/(n*n)
        M0,M1,_=assemble_l2_masses(fine); I1Y=I1@Y
        blocks,local_rhs=build_parent_face_sources(fine,I1Y)
        exact=np.asarray(fine.d0.T@(M1@I1Y)); rhs_err=float(np.linalg.norm(local_rhs-exact))
        if rhs_err>1e-9*max(1.0,np.linalg.norm(exact)): raise AssertionError("face source RHS mismatch")
        keys=sorted(blocks)
        if len(keys)!=240: raise AssertionError(f"expected 240 parent faces, got {len(keys)}")
        B=np.stack([blocks[k] for k in keys],axis=1); corners=[parent_face_corners(k) for k in keys]
        coarse_load=np.asarray(I0.T@B.reshape(B.shape[0],-1)).reshape(I0.shape[1],240,6)
        face_load_defect=float(np.max(np.abs(coarse_load-coarse_reference)))
        if face_load_defect > 1e-10:
            raise AssertionError(f"parent-face coarse-load identity failed at n={n}: {face_load_defect}")
        if coarse_ref is None: coarse_ref=coarse_load.copy()
        else: drift=max(drift,float(np.max(np.abs(coarse_load-coarse_ref))))
        decomp=decompose_face_pair_gram(M0,I0,B,corners)
        ml=splu(M0.tocsc()); cg=(I0.T@(M0@I0)).tocsc(); cl=splu(cg)
        total_source=B.sum(axis=1); fine_sol=ml.solve(total_source)
        residual=fine_sol-I0@cl.solve(np.asarray(I0.T@(M0@fine_sol)))
        norm2=float(np.sum(residual*(M0@residual)))
        self_net=decomp["self"]["net_trace"]
        pair_net=sum(v["net_trace_sum"] for v in decomp["categories"].values())
        reconstructed=self_net+2*pair_net
        rows.append({"n":int(n),"fine_cell_counts":list(fine.cell_counts),"parent_face_count":240,
          "source_rhs_reconstruction_error":rhs_err,"parent_face_coarse_load_max_abs_defect_vs_n1":face_load_defect,
          "coarse_load_max_abs_drift_vs_first_level":drift,
          "face_pair_decomposition":decomp,"residual_norm_squared":norm2,
          "face_pair_energy_reconstruction":reconstructed,
          "energy_reconstruction_abs_error":abs(reconstructed-norm2)})
    return {"title":"Q6 face-pair split of fine Green and coarse-deflated correction",
      "status":"ARCHIVE_BACKED_FINITE_LEVEL_NUMERIC_REPLAY; NO CONTINUUM CLAIM",
      "operator":"H0=M0^{-1}-I0(I0.T M0 I0)^{-1}I0.T",
      "pair_kernel":"K_sigma_tau=tr(B_sigma.T M0^{-1}B_tau)-tr((I0.T B_sigma).T (I0.T M0 I0)^{-1}(I0.T B_tau))",
      "provenance":provenance,"rows":rows,
      "scope":"Archived six-dimensional RGS triplet space, n=2,3,4 only; no universal sign, adjacency-only law, continuum limit, or 12+24 IVM conclusion."}

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--rgs-bundle",required=True); p.add_argument("--a13-bundle",required=True)
    p.add_argument("--n",type=int,nargs="+",default=[2,3,4]); a=p.parse_args()
    print(json.dumps(audit_face_pair_green(a.rgs_bundle,a.a13_bundle,a.n),indent=2))
