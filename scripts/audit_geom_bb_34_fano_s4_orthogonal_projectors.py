#!/usr/bin/env python3
"""Exact GEOM-BB-34 Fano S4 projectors and eye-swap spectrum."""
from fractions import Fraction as F
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.audit_geom_bb_33_explicit_fano_bivector_intertwiner import enumerate_gl32, LINES, w_rep, tstar_times_three, run as run33

def eye(n): return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def tr(A): return [list(x) for x in zip(*A)]
def add(A,B): return [[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def sub(A,B): return [[A[i][j]-B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def scale(c,A): return [[F(c)*x for x in row] for row in A]
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def eq(A,B): return len(A)==len(B) and all(A[i]==B[i] for i in range(len(A)))
def inv(A):
 n=len(A); I=eye(n); M=[list(map(F,A[i]))+I[i] for i in range(n)]
 for c in range(n):
  p=next((r for r in range(c,n) if M[r][c]),None)
  if p is None: raise ValueError("singular")
  M[c],M[p]=M[p],M[c]; q=M[c][c]; M[c]=[x/q for x in M[c]]
  for r in range(n):
   if r!=c and M[r][c]:
    q=M[r][c]; M[r]=[M[r][j]-q*M[c][j] for j in range(2*n)]
 return [row[n:] for row in M]
def rank(A):
 M=[list(map(F,row)) for row in A]; rows=len(M); cols=len(M[0]); r=0
 for c in range(cols):
  p=next((i for i in range(r,rows) if M[i][c]),None)
  if p is None: continue
  M[r],M[p]=M[p],M[r]; q=M[r][c]; M[r]=[x/q for x in M[r]]
  for i in range(rows):
   if i!=r and M[i][c]:
    q=M[i][c]; M[i]=[M[i][j]-q*M[r][j] for j in range(cols)]
  r+=1
  if r==rows: break
 return r
def cycle_type(p):
 seen=set(); lengths=[]
 for i in range(len(p)):
  if i not in seen:
   j=i; n=0
   while j not in seen: seen.add(j); n+=1; j=p[j]
   lengths.append(n)
 return tuple(sorted(lengths,reverse=True))

def run():
 base=run33(); N=[[F(x) for x in row] for row in base["intertwiner_integer_matrix_N"]]
 group=list(enumerate_gl32()); point=1
 nonincident=[L for L in LINES if point not in L]
 stab=[g for g in group if g[point]==point]
 assert len(stab)==24
 G6=[[F(int(i==j)+1) for j in range(6)] for i in range(6)]
 GW=[[F(0) for _ in range(14)] for _ in range(14)]
 for k in range(7):
  GW[2*k][2*k]=2; GW[2*k][2*k+1]=1; GW[2*k+1][2*k]=1; GW[2*k+1][2*k+1]=2
 pairs=[(a,b) for a in range(6) for b in range(a+1,6)]
 G2=[[G6[a][c]*G6[b][d]-G6[a][d]*G6[b][c] for c,d in pairs] for a,b in pairs]
 T3=[[F(x) for x in row] for row in tstar_times_three()]
 gram=[[sum(T3[k][i]*GW[k][l]*T3[l][j] for k in range(14) for l in range(14)) for j in range(6)] for i in range(6)]
 P6=mm(mm(T3,inv(gram)),mm(tr(T3),GW)); P8=sub(eye(14),P6)
 assert rank(P8)==8 and eq(mm(P8,P8),P8)
 assert eq(mm(tr(P8),GW),mm(GW,P8))
 class_data={}
 for g in stab:
  p=tuple(nonincident.index(tuple(sorted(g[x] for x in L))) for L in nonincident)
  class_data.setdefault(cycle_type(p),[]).append(g)
 expected={(1,1,1,1):1,(2,1,1):6,(2,2):3,(3,1):8,(4,):6}
 assert {k:len(v) for k,v in class_data.items()}==expected
 chars={
  "2":{(1,1,1,1):2,(2,1,1):0,(2,2):2,(3,1):-1,(4,):0},
  "3":{(1,1,1,1):3,(2,1,1):1,(2,2):-1,(3,1):0,(4,):-1},
  "3p":{(1,1,1,1):3,(2,1,1):-1,(2,2):-1,(3,1):0,(4,):1}}
 dims={"2":2,"3":3,"3p":3}; projectors={}
 for name in ("2","3","3p"):
  acc=[[F(0) for _ in range(14)] for _ in range(14)]
  for ct,els in class_data.items():
   for g in els: acc=add(acc,scale(chars[name][ct],w_rep(g)))
  projectors[name]=scale(F(dims[name],24),mm(acc,P8))
 P2,P3,P3p=projectors["2"],projectors["3"],projectors["3p"]
 assert all(eq(mm(P,P),P) for P in projectors.values())
 assert not any(any(row) for row in mm(P2,P3))
 assert not any(any(row) for row in mm(P2,P3p))
 assert not any(any(row) for row in mm(P3,P3p))
 assert eq(add(add(P2,P3),P3p),P8)
 assert all(eq(mm(tr(P),GW),mm(GW,P)) for P in projectors.values())
 ranks={k:rank(v) for k,v in projectors.items()}
 assert ranks=={"2":2,"3":3,"3p":3}
 image={k:mm(N,P) for k,P in projectors.items()}
 image_ranks={k:rank(v) for k,v in image.items()}
 assert image_ranks==ranks
 lhs=mm(mm(tr(N),G2),N); rhs=mm(GW,P8); ratio=None
 for i in range(14):
  for j in range(14):
   if rhs[i][j]: ratio=lhs[i][j]/rhs[i][j]; break
  if ratio is not None: break
 assert ratio is not None and eq(lhs,scale(ratio,rhs))
 target=(2,3,0,1)
 eye_g=next(g for g in stab if tuple(nonincident.index(tuple(sorted(g[x] for x in L))) for L in nonincident)==target)
 Reye=w_rep(eye_g); eye_data={}
 for name,P in projectors.items():
  A=mm(Reye,P); plus=rank(add(P,A)); minus=rank(sub(P,A))
  assert plus+minus==ranks[name] and eq(mm(A,A),P)
  eye_data[name]={"dimension":ranks[name],"eigenvalue_plus_dimension":plus,"eigenvalue_minus_dimension":minus}
 assert eye_data=={
  "2":{"dimension":2,"eigenvalue_plus_dimension":2,"eigenvalue_minus_dimension":0},
  "3":{"dimension":3,"eigenvalue_plus_dimension":1,"eigenvalue_minus_dimension":2},
  "3p":{"dimension":3,"eigenvalue_plus_dimension":1,"eigenvalue_minus_dimension":2}}
 return {"stabilizer_order":24,"source_projectors_exact_rational":projectors,
  "source_projector_ranks":ranks,"projectors_are_GW_orthogonal":True,
  "sum_projectors_equals_P8":True,"physical_bivector_image_ranks":image_ranks,
  "intertwiner_metric_scale":str(ratio),"eye_swap_permutation_on_four_lines":list(target),
  "eye_swap_eigenstructure":eye_data,"eye_swap_matrix_on_W":Reye,
  "eye_swap_square_on_V8_is_identity":True,
  "interpretation":"the residual 2D S4 module is fixed pointwise by the double transposition; each 3D module has (+1,-1,-1)"}

if __name__=="__main__":
 import json
 print(json.dumps(run(),indent=2,default=str,sort_keys=True))
