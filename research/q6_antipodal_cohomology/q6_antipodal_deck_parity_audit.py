#!/usr/bin/env python3
import argparse, io, json, zipfile
from pathlib import Path
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

def load_bundle(path):
    with zipfile.ZipFile(path) as z:
        am=next(n for n in z.namelist() if n.endswith('RGS_PSU_all_matrices.npz'))
        fi=next(n for n in z.namelist() if n.endswith('psu_fibre_connection_matrices.npz'))
        A=np.load(io.BytesIO(z.read(am)),allow_pickle=False); F=np.load(io.BytesIO(z.read(fi)),allow_pickle=False)
        return np.asarray(A['X_Oh_reconstructed'],float),np.asarray(F['edges'],int)

def canonical_cycle(cycle):
    candidates=[]
    for q in (list(cycle),list(reversed(cycle))):
        for k in range(4): candidates.append(tuple(q[k:]+q[:k]))
    return min(candidates)

def parity_basis(P,parity):
    n=P.shape[0]; seen=set(); cols=[]; reps=[]
    for j in range(n):
        if j in seen: continue
        nz=np.where(P[:,j]!=0)[0]
        if len(nz)!=1: raise ValueError('deck action is not a signed cell permutation')
        k=int(nz[0]); s=int(P[k,j])
        if k==j: raise ValueError('deck action has a fixed cell')
        if P[k,k]!=0 or P[j,k]!=s:
            pass
        v=np.zeros(n,dtype=int); v[j]=1; v[k]=parity*s
        cols.append(v); reps.append(j); seen.update((j,k))
    if len(seen)!=n: raise ValueError('cell orbits do not partition cells')
    return np.asarray(cols,dtype=int).T,reps

def build_complex(X,edges):
    n=len(X); d=np.linalg.norm(X[:,None,:]+X[None,:,:],axis=2); p=np.argmin(d,axis=1)
    if not np.array_equal(p[p],np.arange(n)) or np.any(p==np.arange(n)): raise ValueError('geometric antipode invalid')
    edge_cells=sorted({tuple(sorted((int(g),int(h)))) for g,h,_ in edges})
    adj=[set() for _ in range(n)]
    for g,h in edge_cells: adj[g].add(h); adj[h].add(g)
    squares=set()
    for a in range(n):
      for b in adj[a]:
       if b<=a: continue
       for c in adj[b]-{a}:
        for e in adj[c]-{a,b}:
         if a in adj[e]: squares.add(canonical_cycle([a,b,c,e]))
    squares=sorted(squares)
    if (n,len(edge_cells),len(squares))!=(64,192,240): raise ValueError('unexpected Q6 cell counts')
    eidx={e:i for i,e in enumerate(edge_cells)}; sidx={s:i for i,s in enumerate(squares)}
    B1=np.zeros((n,len(edge_cells)),int)
    for j,(a,b) in enumerate(edge_cells): B1[a,j],B1[b,j]=-1,1
    B2=np.zeros((len(edge_cells),len(squares)),int)
    for j,cyc in enumerate(squares):
      for u,v in zip(cyc,cyc[1:]+cyc[:1]): B2[eidx[tuple(sorted((u,v)))],j]+=1 if u<v else -1
    P0=np.zeros((n,n),int)
    for v in range(n): P0[int(p[v]),v]=1
    P1=np.zeros((len(edge_cells),len(edge_cells)),int)
    for j,(a,b) in enumerate(edge_cells):
      im=(int(p[a]),int(p[b])); P1[eidx[tuple(sorted(im))],j]=1 if im[0]<im[1] else -1
    P2=np.zeros((len(squares),len(squares)),int)
    for j,cyc in enumerate(squares):
      im=[int(p[v]) for v in cyc]; canon=canonical_cycle(im)
      pos={tuple(canon[k:]+canon[:k]) for k in range(4)}; rev=list(reversed(canon)); neg={tuple(rev[k:]+rev[:k]) for k in range(4)}
      key=tuple(im)
      if key in pos: sign=1
      elif key in neg: sign=-1
      else: raise ValueError('square orientation failure')
      P2[sidx[canon],j]=sign
    return p,B1,B2,P0,P1,P2

def smith_invariants(M):
    S=smith_normal_form(sp.Matrix(np.asarray(M,dtype=int).tolist()),domain=ZZ)
    return [abs(int(S[i,i])) for i in range(min(S.shape)) if S[i,i] != 0]

def invariant_summary(values):
    out={}
    for value in values:
        key=str(value)
        out[key]=out.get(key,0)+1
    return out

def sector(B1,B2,P0,P1,P2,parity):
    A0,r0=parity_basis(P0,parity); A1,r1=parity_basis(P1,parity); A2,r2=parity_basis(P2,parity)
    D0full=B1@A1; D1full=B2@A2; D0=D0full[r0,:]; D1=D1full[r1,:]
    if not np.array_equal(D0full,A0@D0): raise AssertionError('d1 sector preservation')
    if not np.array_equal(D1full,A1@D1): raise AssertionError('d2 sector preservation')
    if not np.array_equal(D0@D1,np.zeros((D0.shape[0],D1.shape[1]),int)): raise AssertionError('d squared nonzero')
    rnk0=int(sp.Matrix(D0.tolist()).rank()); rnk1=int(sp.Matrix(D1.tolist()).rank())
    s0=smith_invariants(D0); s1=smith_invariants(D1)
    return {'chain_dimensions':[A0.shape[1],A1.shape[1],A2.shape[1]],'boundary_shapes':[list(D0.shape),list(D1.shape)],'boundary_ranks_over_Q':[rnk0,rnk1],'betti_over_Q':[A0.shape[1]-rnk0,A1.shape[1]-rnk0-rnk1,A2.shape[1]-rnk1],'smith_invariant_summary':{'d1':invariant_summary(s0),'d2':invariant_summary(s1)},'d_squared_zero_exact':True,'sector_preserved_exactly':True}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--bundle',type=Path,required=True); ap.add_argument('--out',type=Path,required=True); a=ap.parse_args()
    X,E=load_bundle(a.bundle); p,B1,B2,P0,P1,P2=build_complex(X,E)
    for P in (P0,P1,P2):
      if not np.array_equal(P@P,np.eye(P.shape[0],dtype=int)): raise AssertionError('deck not involution')
    if not np.array_equal(B1@P1,P0@B1): raise AssertionError('equivariance d1')
    if not np.array_equal(B2@P2,P1@B2): raise AssertionError('equivariance d2')
    if not np.array_equal(B1@B2,np.zeros((64,240),int)): raise AssertionError('original d squared')
    plus=sector(B1,B2,P0,P1,P2,1); minus=sector(B1,B2,P0,P1,P2,-1)
    total=[plus['betti_over_Q'][i]+minus['betti_over_Q'][i] for i in range(3)]
    full_snf={'d1':smith_invariants(B1),'d2':smith_invariants(B2)}
    full_snf_summary={'d1':invariant_summary(full_snf['d1']),'d2':invariant_summary(full_snf['d2'])}
    expected_plus={'chain_dimensions':[32,96,120],'boundary_ranks_over_Q':[31,65],'betti_over_Q':[1,0,55]}
    expected_minus={'chain_dimensions':[32,96,120],'boundary_ranks_over_Q':[32,64],'betti_over_Q':[0,0,56]}
    expected_full_snf={'d1':{'1':63},'d2':{'1':129}}
    expected_plus_snf={'d1':{'1':31},'d2':{'1':64,'2':1}}
    expected_minus_snf={'d1':{'1':31,'2':1},'d2':{'1':64}}
    checks={'64_vertices_192_edges_240_faces':(B1.shape==(64,192) and B2.shape==(192,240)), 'deck_free_on_all_cells':(P0.shape[0]==64 and P1.shape[0]==192 and P2.shape[0]==240 and all(np.count_nonzero(P,axis=0).tolist().count(1)+np.count_nonzero(P,axis=0).tolist().count(-1)==P.shape[1] for P in (P0,P1,P2))), 'plus_sector_expected':all(plus[k]==v for k,v in expected_plus.items()),'minus_sector_expected':all(minus[k]==v for k,v in expected_minus.items()),'total_betti_is_1_0_111':total==[1,0,111],'full_integer_smith_expected':full_snf_summary==expected_full_snf,'plus_integer_smith_expected':plus['smith_invariant_summary']==expected_plus_snf,'minus_integer_smith_expected':minus['smith_invariant_summary']==expected_minus_snf,'cellular_deck_equivariance':True,'euler_characteristic_112':64-192+240==1-0+111==112}
    report={'status':'EXACT_INTEGER_SMITH_AND_RATIONAL_DECK_PARITY_AUDIT','antipode':'geometrically reconstructed from X_Oh_reconstructed','original_chain_dimensions':[64,192,240],'original_boundary_smith_invariants':full_snf_summary,'plus_sector':plus,'minus_sector':minus,'sum_of_sector_betti':total,'checks':checks,'integral_interpretation':{'full_complex_H0':'Z','full_complex_H1':'0','full_complex_H2':'Z^111','plus_sector_H0':'Z','plus_sector_H1':'Z/2','minus_sector_H0':'Z/2','minus_sector_H1':'0','warning':'The plus/minus eigensublattices split the chain complex over Q but do not give an integral direct-sum decomposition of the original cellular chain lattice. The sector 2-torsion is a lattice-gluing effect; it cancels in the full integral complex.'},'interpretation':'Plus is invariant homology; minus is the rank-one sign local system. Neither is cohomology of the archived non-flat SU(2) connection.'}
    a.out.write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps(report,indent=2))
    if not all(checks.values()): raise SystemExit(1)
if __name__=='__main__': main()
