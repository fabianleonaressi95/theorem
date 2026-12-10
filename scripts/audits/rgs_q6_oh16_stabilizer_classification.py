#!/usr/bin/env python3
"""Exact stabilizer classification for the archived RGS--Q6 triplets.

Stored float64 arrays are interpreted as exact IEEE-754 dyadic rationals.
Group and edge actions are exact signed permutations. This certifies the
stored archive arrays, not their unrecorded symbolic provenance.
Dependencies: numpy, sympy.
"""
import argparse, hashlib, itertools, json, zipfile
from pathlib import Path
import numpy as np
import sympy as sp

MATRIX_NPZ = "A13_RGS_PSU_QLG_KAGGLE/RGS_PSU_all_matrices.npz"
FIBRE_NPZ = ("A13_RGS_PSU_QLG_KAGGLE/"
             "RGS_PSU_fiber_connection_audit/psu_fibre_connection_matrices.npz")

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for b in iter(lambda:f.read(1<<20),b""): h.update(b)
    return h.hexdigest()

def dyadic_int(a):
    a=np.asarray(a,dtype=np.float64)
    rr=[float(x).as_integer_ratio() for x in a.flat]
    k=max(d.bit_length()-1 for n,d in rr)
    z=np.empty(a.shape,dtype=object)
    for ix,(n,d) in zip(np.ndindex(a.shape),rr):
        z[ix]=n*(1<<(k-(d.bit_length()-1)))
    return z,k

def signed_perms():
    for p in itertools.permutations(range(3)):
        P=np.eye(3,dtype=int)[:,p]
        for sg in itertools.product((-1,1),repeat=3):
            yield P@np.diag(sg)

def perm_map(X,S):
    lookup={tuple(x.tolist()):i for i,x in enumerate(X)}
    p=[]
    for x in X:
        j=lookup.get(tuple((S@x).tolist()))
        if j is None: return None
        p.append(j)
    return np.array(p,dtype=int) if len(set(p))==64 else None

def compose(p,q): return q[p]  # apply p, then q

def order(p):
    e=np.arange(len(p)); x=e.copy()
    for n in range(1,100):
        x=compose(x,p)
        if np.array_equal(x,e): return n
    raise ValueError("permutation order not found")

def edge_lift(p,edges):
    pairs=[tuple(map(int,e[:2])) for e in edges]
    lookup={tuple(sorted(e)):(i,e) for i,e in enumerate(pairs)}
    T=np.zeros((192,192),dtype=int)
    for a,(i,j) in enumerate(pairs):
        pi,pj=int(p[i]),int(p[j])
        b,o=lookup[tuple(sorted((pi,pj)))]
        T[b,a]=1 if (pi,pj)==o else -1
    assert np.all(np.sum(np.abs(T),axis=0)==1)
    assert np.all(np.sum(np.abs(T),axis=1)==1)
    return T

def vertex_lift(S,p):
    D=np.zeros((192,192),dtype=int)
    for i in range(64):
        for a in range(3):
            for b in range(3):
                D[3*p[i]+a,3*i+b]=S[a,b]
    return D

def classify(F,actions):
    A=sp.Matrix([[int(x) for x in row] for row in F.tolist()])
    d=A.cols; piv=A.T.rref()[1]
    if len(piv)!=d: raise ValueError(f"exact rank {len(piv)} != {d}")
    A0=A[list(piv),:]; det=int(A0.det()); A0i=A0.inv()
    good=[]; witnesses=[]
    for i,T in enumerate(actions):
        TA=sp.Matrix(T.tolist())*A
        R=A0i*TA[list(piv),:]
        E=TA-A*R
        if E.is_zero_matrix:
            good.append(i)
        else:
            r,c=next((r,c) for r in range(E.rows) for c in range(E.cols)
                     if E[r,c]!=0)
            v=sp.Rational(E[r,c])
            witnesses.append({"element_index":i,"row":r,"column":c,
                              "numerator":str(v.p),"denominator":str(v.q)})
    return {"dimension":d,"exact_rank":d,
            "pivot_rows_zero_based":[int(i) for i in piv],
            "pivot_minor_determinant_integer":str(det),
            "stabilizer_indices_zero_based":good,"stabilizer_order":len(good),
            "nonidentity_exact_witnesses":witnesses}

def run(rgs,a13):
    with zipfile.ZipFile(rgs) as z:
        JA=np.load(z.open("J_A.npy"),allow_pickle=False)
        JB=np.load(z.open("J_B.npy"),allow_pickle=False)
        K0=np.load(z.open("K0.npy"),allow_pickle=False)
    with zipfile.ZipFile(a13) as z:
        m=np.load(z.open(MATRIX_NPZ),allow_pickle=False)
        f=np.load(z.open(FIBRE_NPZ),allow_pickle=False)
        X=m["X_Oh_reconstructed"]; Q=m["Q_tangent"]
        Adj=m["Q6_adjacency"]; edges=f["edges"].astype(int)
    assert K0.shape==(188,188) and JA.shape==JB.shape==(188,3)
    assert X.shape==(64,3) and Q.shape==(192,188)
    assert Adj.shape==(64,64) and edges.shape==(192,3)

    full=[]
    for S in signed_perms():
        p=perm_map(X,S)
        if p is not None: full.append((S,p))
    G=[(S,p) for S,p in full
       if np.array_equal(Adj[np.ix_(p,p)],Adj)]
    if (len(full),len(G))!=(48,16):
        raise ValueError(f"expected (48,16), got {(len(full),len(G))}")
    Ds=[vertex_lift(S,p) for S,p in G]
    Ts=[edge_lift(p,edges) for S,p in G]
    pidx={tuple(p.tolist()):i for i,(S,p) in enumerate(G)}
    for i,(_,p) in enumerate(G):
        for j,(_,q) in enumerate(G):
            k=pidx[tuple(compose(p,q).tolist())]
            assert np.array_equal(Ds[k],Ds[j]@Ds[i])
            assert np.array_equal(Ts[k],Ts[j]@Ts[i])

    # Identify G ~= D8 x C2 with explicit spatial generators.
    mats={tuple(S.flatten().tolist()):i for i,(S,p) in enumerate(G)}
    r=np.array([[-1,0,0],[0,0,1],[0,-1,0]],int)
    s=np.diag([-1,-1,1]); z=-np.eye(3,dtype=int)
    ri,si,zi=(mats[tuple(A.flatten().tolist())] for A in (r,s,z))
    perms=[p for S,p in G]; e=np.arange(64)
    assert order(perms[ri])==4 and order(perms[si])==order(perms[zi])==2
    assert np.array_equal(compose(compose(perms[si],perms[ri]),perms[si]),
                             np.argsort(perms[ri]))
    assert all(np.array_equal(compose(perms[zi],p),compose(p,perms[zi]))
               for p in perms)
    H={tuple(e.tolist())}; changed=True
    while changed:
        changed=False
        for h in list(H):
            for g in (perms[ri],perms[si]):
                v=tuple(compose(np.array(h),g).tolist())
                if v not in H: H.add(v); changed=True
    assert len(H)==8 and tuple(perms[zi].tolist()) not in H
    assert len({tuple(compose(np.array(h),perms[zi]).tolist()) for h in H}|H)==16
    subgroup_keys={tuple(p.tolist()) for p in perms}
    normal=True
    for _,q in full:
        qi=np.argsort(q)
        for p in perms:
            conjugate=compose(compose(q,p),qi)
            if tuple(conjugate.tolist()) not in subgroup_keys:
                normal=False
    assert not normal

    # Exact B1 equivariance and exact subspace frames over dyadic rationals.
    Qz,kq=dyadic_int(Q)
    Jz,kj=dyadic_int(np.column_stack((JA,JB)))
    Xz,kx=dyadic_int(X)
    Z=Qz@Jz
    B=np.zeros((192,192),dtype=object)
    for eidx,(i,j) in enumerate(edges[:,:2]):
        for c in range(3):
            dx=int(Xz[j,c]-Xz[i,c])
            B[eidx,3*i+c]=dx; B[eidx,3*j+c]=dx
    for D,T in zip(Ds,Ts): assert np.array_equal(B@D,T@B)
    Y=B@Z
    spaces={
      "A_source_nodal":(Z[:,:3],Ds),"B_source_nodal":(Z[:,3:],Ds),
      "AB_source_nodal":(Z,Ds),"A_Q6_edge":(Y[:,:3],Ts),
      "B_Q6_edge":(Y[:,3:],Ts),"AB_Q6_edge":(Y,Ts)}
    out={}
    identity=next(i for i,(S,p) in enumerate(G)
                  if np.array_equal(S,np.eye(3,dtype=int)))
    for name,(F,acts) in spaces.items():
        out[name]=classify(F,acts)
        assert out[name]["stabilizer_indices_zero_based"]==[identity]

    orders=[order(p) for p in perms]
    remaining=set(range(16)); classes=[]
    while remaining:
        i=min(remaining); cl=set()
        for q in perms:
            qi=np.argsort(q)
            cl.add(pidx[tuple(compose(compose(q,perms[i]),qi).tolist())])
        classes.append(len(cl)); remaining-=cl
    centre=sum(all(np.array_equal(compose(p,q),compose(q,p))
                   for q in perms) for p in perms)

    # Euclidean leakage is supplementary; exact witnesses above prove the result.
    U=(Q@np.column_stack((JA,JB))).reshape(64,3,6)
    ii,jj=edges[:,0],edges[:,1]
    Yf=np.einsum("ecm,ec->em",0.5*(U[ii]+U[jj]),X[jj]-X[ii])
    leak={}
    for name,F in (("A",Yf[:,:3]),("B",Yf[:,3:]),("AB",Yf)):
        q,_=np.linalg.qr(F,mode="reduced"); vals=[]
        for T in Ts:
            if np.array_equal(T,np.eye(192,dtype=int)): continue
            TF=T@F
            vals.append(float(np.linalg.norm(TF-q@(q.T@TF),"fro")/
                              np.linalg.norm(TF,"fro")))
        leak[name]={"min_nonidentity_relative_leakage":min(vals),
                    "max_nonidentity_relative_leakage":max(vals)}
    return {
      "title":"RGS--Q6 exact O_h^16 stabilizer classification",
      "status":"EXACT_CERTIFICATE_FOR_STORED_IEEE754_ARCHIVE_ARRAYS",
      "scope":"Exact over the dyadic rationals represented by stored float64 arrays; archive producer provenance and an unrecorded symbolic construction are not certified.",
      "archive_sha256":{"188D_FINAL_BUNDLE.zip":sha256(rgs),
                        "A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip":sha256(a13)},
      "group":{"ambient_Oh_order":len(full),"Q6_adjacency_preserving_order":len(G),
        "closure_exact":True,"vertex_and_edge_representation_checks":256,
        "B1_equivariance_checks":16,"isomorphism":"D8 x C2",
        "presentation":"r^4=s^2=z^2=1; srs=r^-1; z central; z not in <r,s>",
        "generators":{"r":r.tolist(),"s":s.tolist(),"z":z.tolist()},
        "element_order_distribution":{str(k):orders.count(k) for k in sorted(set(orders))},
        "conjugacy_class_sizes":sorted(classes),"centre_order":centre,
        "index_in_Oh":3,"normal_in_Oh":normal,"normality_tested_exact":True,
        "elements":[{"index":i,"spatial_matrix":S.tolist(),"order":orders[i]}
                    for i,(S,p) in enumerate(G)]},
      "maps":{"Z":"Q_tangent [J_A | J_B] in vertex-major R^192",
        "B1":"(B1 u)_e = 1/2 (u_i+u_j) dot (X_j-X_i)",
        "dyadic_denominator_powers":{"Q_tangent":kq,"J":kj,"X":kx,"B1":kx+1}},
      "exact_stabilizers":out,"numeric_leakage_supplement_Euclidean_only":leak}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--rgs-bundle",type=Path,required=True)
    p.add_argument("--a13-bundle",type=Path,required=True)
    p.add_argument("--output",type=Path)
    a=p.parse_args(); result=run(a.rgs_bundle,a.a13_bundle)
    s=json.dumps(result,indent=2,sort_keys=True)
    if a.output:
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(s+"\n",encoding="utf-8")
    print(s)

if __name__=="__main__": main()
