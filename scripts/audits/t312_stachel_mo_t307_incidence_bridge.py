#!/usr/bin/env python3
"""Compare Stachel M_O face panels with the T307 Gray panel path."""
import itertools, math
SQRT2=math.sqrt(2.0); SQRT3=math.sqrt(3.0)
PERMS=tuple(itertools.permutations(range(3)))
SIGNS=tuple(itertools.product((1,-1), repeat=3))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,s): return tuple(x*s for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def norm(a): return math.sqrt(dot(a,a))
def unit(a): return mul(a,1.0/norm(a))
def distance(a,b): return norm(sub(a,b))
def edge_point(i,si,j,sj,t):
 p=[0.0,0.0,0.0]; p[i]=(1-t)*si/SQRT2; p[j]=t*sj/SQRT2; return tuple(p)
def stachel_faces(t):
 side=math.sqrt(3*t*t-3*t+1); faces={}
 for sx,sy,sz in SIGNS:
  raw=(edge_point(0,sx,1,sy,t),edge_point(1,sy,2,sz,t),edge_point(2,sz,0,sx,t))
  faces[(sx,sy,sz)]=tuple(mul(p,1/side) for p in raw)
 return faces
def frame(axis):
 n=unit(axis); ref=(0.,0.,1.) if abs(n[2])<.9 else (0.,1.,0.)
 e1=unit(cross(ref,n)); return e1,unit(cross(n,e1)),n
def panel(gamma,axis,phase):
 e1,e2,n=frame(axis); out=[]
 for j in range(3):
  a=gamma+phase+2*math.pi*j/3
  radial=add(mul(e1,math.cos(a)/SQRT3),mul(e2,math.sin(a)/SQRT3))
  out.append(add(radial,mul(n,math.sqrt(2/3)*math.cos(gamma))))
 return tuple(out)
def gamma_of(t,face):
 return face[0]*face[1]*face[2]*math.atan(2*SQRT3*(t-.5))
def calibrate(face,tri):
 e1,e2,n=frame(face); center=mul(tuple(sum(p[k] for p in tri) for k in range(3)),1/3)
 r=sub(tri[0],center); phase=math.atan2(dot(r,e2),dot(r,e1))
 model=panel(0,face,phase); best=None
 for perm in PERMS:
  err=sum(distance(tri[i],model[perm[i]])**2 for i in range(3))
  if best is None or err<best[0]: best=(err,perm)
 return phase,best[1],math.sqrt(best[0])
def audit():
 base=stachel_faces(.5); gauges={f:calibrate(f,tri) for f,tri in base.items()}
 assert max(x[2] for x in gauges.values())<2e-12
 ts=(.05,.125,.25,(3-math.sqrt(5))/2,.5,(math.sqrt(5)-1)/2,.75,.875,.95)
 maxerr=0.; comparisons=0
 for t in ts:
  for face,tri in stachel_faces(t).items():
   phase,perm,_=gauges[face]; model=panel(gamma_of(t,face),face,phase)
   maxerr=max(maxerr,max(distance(tri[i],model[perm[i]]) for i in range(3)))
   comparisons+=1
 t=.37; occurrences=[]
 for face,tri in stachel_faces(t).items():
  for p in tri: occurrences.append((p,face))
 clusters=[]
 for p,face in occurrences:
  found=next((c for c in clusters if distance(p,c[0][0])<2e-11),None)
  if found is None: clusters.append([(p,face)])
  else: found.append((p,face))
 mult=sorted(map(len,clusters))
 assert len(clusters)==12 and mult==[2]*12,mult
 assert all(sum(a!=b for a,b in zip(c[0][1],c[1][1]))==1 for c in clusters)
 maperr=0.
 for t in ts:
  s=math.sqrt(3*t*t-3*t+1)
  for face in SIGNS:
   maperr=max(maperr,abs(math.cos(gamma_of(t,face))-1/(2*s)))
 assert maxerr<2e-10,maxerr
 assert maperr<2e-12,maperr
 return {"status":"PASS","parameter_map":"tan(gamma_face)=eps*2*sqrt(3)*(t-1/2), eps=sx*sy*sz",
 "fixed_phase_and_vertex_permutation_calibrated_only_at_t=1/2":True,
 "t_samples":len(ts),"face_panel_comparisons":comparisons,
 "max_vertex_coordinate_residual":maxerr,"max_parameter_identity_residual":maperr,
 "shared_joint_audit":{"t":t,"distinct_shared_vertices":len(clusters),"multiplicities":mult,
 "each_joint_incident_to_two_faces_differing_in_one_sign":True},
 "mechanical_structure":{"triangular_face_links":8,"shared_point_joints":12,"binary_DAP_sectors":12,"revolute_axes":24,
 "prior_Stachel_MO_Jacobian":"120x120; numerical rank 113/nullity 7 at five configurations"},
 "epistemic_status":{"parameter_map":"EXACT_ANALYTIC_IDENTITY","incidence":"EXACT_FINITE_CERTIFICATE",
 "fixed_gauge_vertex_correspondence":"NUMERIC_AT_NINE_T_VALUES","full_2pi_linkage_continuation":"OPEN",
 "physical_CAD_and_dynamics":"OPEN"}}
if __name__=="__main__":
 r=audit(); print("T312 Stachel M_O / T307 incidence bridge: PASS")
 for k,v in r.items(): print(f"{k}: {v}")
