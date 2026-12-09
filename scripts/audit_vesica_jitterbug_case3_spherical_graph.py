"""Case-3 spherical-framework quotient and generic mobility-rank audit."""
from __future__ import annotations
import json
import numpy as np
OPPOSITE_PAIRS=((1,6),(2,5),(3,4))
NODES=tuple((a,b,c) for a in (1,6) for b in (2,5) for c in (3,4))
IDENTIFICATIONS={(1,5,4):(1,2,3),(6,5,4):(6,2,3)}
def cube_edges():
 e=set()
 for n in NODES:
  for i,p in enumerate(OPPOSITE_PAIRS):
   m=list(n); m[i]=p[1] if n[i]==p[0] else p[0]
   e.add(tuple(sorted((n,tuple(m)))))
 return sorted(e)
def quotient_graph():
 rep={n:IDENTIFICATIONS.get(n,n) for n in NODES}
 vs=sorted(set(rep.values())); es=set()
 for a,b in cube_edges():
  x,y=rep[a],rep[b]
  if x!=y: es.add(tuple(sorted((x,y))))
 return vs,sorted(es)
def tangent_basis(x):
 s=np.array([1.,0.,0.])
 if abs(s@x)>.8: s=np.array([0.,1.,0.])
 u=s-(s@x)*x; u/=np.linalg.norm(u)
 return u,np.cross(x,u)
def jacobian(points,edges):
 ix={v:i for i,v in enumerate(points)}; xx=np.array(list(points.values()))
 bb=[tangent_basis(p) for p in xx]; J=np.zeros((len(edges),2*len(xx)))
 for r,(a,b) in enumerate(edges):
  i,j=ix[a],ix[b]; d=xx[i]-xx[j]
  for k,e in enumerate(bb[i]): J[r,2*i+k]=2*d@e
  for k,e in enumerate(bb[j]): J[r,2*j+k]=-2*d@e
 return J
def audit(seed=20261203,samples=25,tol=1e-9):
 vs,es=quotient_graph(); ranks=[]
 for k in range(samples):
  rng=np.random.default_rng(seed+k); raw=rng.normal(size=(len(vs),3)); raw/=np.linalg.norm(raw,axis=1)[:,None]
  J=jacobian({v:raw[i] for i,v in enumerate(vs)},es); s=np.linalg.svd(J,compute_uv=False)
  ranks.append(int(np.sum(s>tol*max(1.,s[0]))))
 rank=min(ranks); nullity=2*len(vs)-rank
 return {"status":"PASS" if len(vs)==6 and len(es)==7 and set(ranks)=={7} else "FAIL",
 "source_case3_identifications":["K_145 = K_123","K_236 = K_456"],
 "opposite_quadrangle_pairs":[[1,6],[2,5],[3,4]],
 "quotient_vertex_count":len(vs),"quotient_bar_count":len(es),
 "quotient_vertices":[list(v) for v in vs],"quotient_edges":[[list(a),list(b)] for a,b in es],
 "jacobian_shape":[len(es),2*len(vs)],"sample_count":samples,"observed_ranks":ranks,"generic_rank":rank,
 "generic_nullity_including_rotations":nullity,"rotational_gauge_dimension":3,
 "generic_internal_graph_mobility":nullity-3,
 "interpretation":"Generic spherical quotient graph has two internal infinitesimal modes modulo SO(3); graph-level result only.",
 "mechanical_lift_status":"OPEN_NOT_TESTED",
 "why_mechanical_lift_is_open":"The quotient omits 3D panel translations, rigid DAP-sector placements and a compatible full 20-body pose state; the 120-variable revolute-joint Jacobian cannot yet be evaluated at a Case-3 mechanism configuration.",
 "epistemic_status":"CASE3_COMBINATORIAL_QUOTIENT_SOURCE_DERIVED; GENERIC_GRAPH_JACOBIAN_NUMERICALLY_VERIFIED; RIGID_PANEL_LIFT_OPEN; NO_MECHANICAL_2D_MOTION_OR_CURVATURE_CLAIMED"}
if __name__=="__main__":
 r=audit(); print(json.dumps(r,indent=2))
 if r["status"]!="PASS" or r["generic_internal_graph_mobility"]!=2: raise SystemExit("Case-3 spherical graph audit failed")
