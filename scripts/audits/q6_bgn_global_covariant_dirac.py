#!/usr/bin/env python3
"""T386.14: sparse global exterior-valued BGN covariant Dirac assembly.

Exact local fibre blocks are built with SymPy rationals; global incidence
assembly and operator identities are checked with SciPy sparse matrices.
No global spectrum is claimed in this stage.
"""
from itertools import combinations
import sympy as sp
import numpy as np
from scipy.sparse import bmat, csr_matrix, block_diag, eye, kron

N=6
verts=list(range(64))
edges=[(x,k) for x in verts for k in range(6) if not (x>>k)&1]
faces=[(x,i,j) for x in verts for i,j in combinations(range(6),2)
       if not ((x>>i)&1 or (x>>j)&1)]
assert (len(verts),len(edges),len(faces))==(64,192,240)

def subsets():
    from itertools import combinations
    return [c for r in range(7) for c in combinations(range(6),r)]

def edge_coframe(x,k):
    block,r=divmod(k,3)
    pred=3*block+(r-1)%3
    out=3*block+(r+1)%3
    sign=1 if block==0 else -1
    b=[sp.Integer(int(a==k)) for a in range(6)]
    b[out]+=sign*((x>>pred)&1)
    return b

def plaquette_torsion(x,i,j):
    xi=x|(1<<i); xj=x|(1<<j)
    bi=edge_coframe(x,i); bij=edge_coframe(xi,j)
    bji=edge_coframe(xj,i); bj=edge_coframe(x,j)
    return [bi[a]+bij[a]-bji[a]-bj[a] for a in range(6)]

def fibre_data():
    H=[[[sp.Integer(0) for _ in range(6)] for _ in range(6)] for _ in range(6)]
    for i,j in combinations(range(6),2):
        x=0
        v=plaquette_torsion(x,i,j)
        for a in range(6):
            H[a][i][j]=v[a]; H[a][j][i]=-v[a]
    Omega=[]
    for k in range(6):
        M=sp.zeros(6)
        for a in range(6):
            for b in range(6): M[a,b]=sp.Rational(1,2)*H[a][k][b]
        Omega.append(M)
    I=sp.eye(6)
    U=[(I+M/2)*(I-M/2).inv() for M in Omega]
    basis=subsets(); idx={s:n for n,s in enumerate(basis)}
    def wedge_rep(M):
        W=sp.zeros(64)
        for col,s in enumerate(basis):
            for row,t in enumerate(basis):
                if len(s)==len(t):
                    W[row,col]=1 if not s else M.extract(t,s).det()
        return W
    W=[wedge_rep(m) for m in U]
    E=sp.zeros(64)
    for col,s in enumerate(basis):
        for triple,c in (((0,1,2),1),((3,4,5),-1)):
            if set(triple)&set(s): continue
            seq=list(triple)+list(s)
            inv=sum(seq[a]>seq[b] for a in range(len(seq)) for b in range(a+1,len(seq)))
            E[idx[tuple(sorted(seq))],col]+=c*(-1 if inv%2 else 1)
    K=E+E.T
    assert K.rank()==28 and (K*K).trace()==32
    return W,K

def sp_to_csr(M):
    a=np.array(M.tolist(),dtype=float)
    return csr_matrix(a)

def sparse_zero(M, tol=1e-10):
    M=M.tocsr(); M.eliminate_zeros()
    return M.nnz==0 or float(np.max(np.abs(M.data)))<tol

def audit(return_operators=False):
    W,Ks=fibre_data()
    W=[sp_to_csr(m) for m in W]
    K=sp_to_csr(Ks)
    I=csr_matrix(np.eye(64))
    ei={e:n for n,e in enumerate(edges)}
    fi={f:n for n,f in enumerate(faces)}
    # D0: edge fibre is based at its initial vertex.
    rows=[]
    for x,k in edges:
        row=[None]*64
        row[x]= -I
        row[x|(1<<k)]=W[k]
        rows.append(row)
    D0=bmat(rows,format="csr")
    # D1 uses the oriented boundary, transported to the square's base.
    rows=[]
    for x,i,j in faces:
        row=[None]*192
        row[ei[(x,i)]]=I
        row[ei[(x|(1<<i),j)]]=W[i]
        row[ei[(x|(1<<j),i)]]=-W[j]
        row[ei[(x,j)]]=-I
        rows.append(row)
    D1=bmat(rows,format="csr")
    assert D0.shape==(192*64,64*64)
    assert D1.shape==(240*64,192*64)
    # Curvature defect is supported on exactly the six same-block pairs,
    # each repeated at 16 base vertices; mixed pairs vanish.
    defect=D1@D0
    nonzero=[]
    for q,(x,i,j) in enumerate(faces):
        block=defect[q*64:(q+1)*64,:]
        if block.nnz: nonzero.append((x,i,j))
        assert (block.nnz>0)==(i//3==j//3)
        if block.nnz:
            local=sp_to_csr(sp.Matrix(W[i].toarray())*sp.Matrix(W[j].toarray())
                            -sp.Matrix(W[j].toarray())*sp.Matrix(W[i].toarray()))
            assert local.nnz>0
    assert len(nonzero)==96
    # Covariant cellular Dirac on C0+C1+C2.
    Z00=csr_matrix((4096,4096)); Z01=csr_matrix((4096,12288))
    Z02=csr_matrix((4096,15360)); Z11=csr_matrix((12288,12288))
    Z12=csr_matrix((12288,15360)); Z22=csr_matrix((15360,15360))
    D=bmat([[Z00,D0.T,Z02],[D0,Z11,D1.T],[Z02.T,D1,Z22]],format="csr")
    G=block_diag([
        kron(eye(64,format="csr"),K),
        -kron(eye(192,format="csr"),K),
        kron(eye(240,format="csr"),K),
    ],format="csr")
    assert D.shape==(31744,31744) and G.shape==D.shape
    cross=D@G+G@D
    assert sparse_zero(cross)
    D2=D@D
    assert sparse_zero(D2-D2.T)
    # The square has a genuine 0<->2 curvature block.
    curvature_block=D1@D0
    assert curvature_block.nnz>0
    if return_operators:
        return D,G
    return {
      "cells":[64,192,240],"global_dimension":31744,
      "D0_shape":list(D0.shape),"D1_shape":list(D1.shape),
      "covariant_curvature_faces":len(nonzero),
      "flat_mixed_faces":144,
      "global_Dirac_symmetric":True,
      "torsion_K_rank_local":28,
      "graded_torsion_cross_term_zero":True,
      "curvature_block_nonzero":True,
      "spectrum":"OPEN; sparse global assembly audited, no eigenvalue claim",
      "status":"NUMERIC_SPARSE_ASSEMBLY with exact local rational fibre construction"
    }

if __name__=="__main__":
    print(audit())
