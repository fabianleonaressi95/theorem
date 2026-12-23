#!/usr/bin/env python3
"""T312 full 2pi panel loop and continuous SU(2) lift audit."""
import math
SQRT3=math.sqrt(3.0)
TAU=2.0*math.pi
TETRA=((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
AXES=TETRA+tuple(tuple(-x for x in u) for u in TETRA)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def scale(a,s): return tuple(s*x for x in a)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def norm(a): return math.sqrt(dot(a,a))
def unit(a): return scale(a,1.0/norm(a))
def frame(axis):
 n=unit(axis); ref=(0.,0.,1.) if abs(n[2])<.9 else (0.,1.,0.)
 e1=unit(cross(ref,n)); return e1,unit(cross(n,e1)),n
def panel(g,axis):
 e1,e2,n=frame(axis); r=1/SQRT3; h=math.sqrt(2/3)*math.cos(g); out=[]
 for j in range(3):
  p=g+TAU*j/3
  radial=add(scale(e1,r*math.cos(p)),scale(e2,r*math.sin(p)))
  out.append(add(radial,scale(n,h)))
 return tuple(out)
def qaxis(axis,g):
 n=unit(axis); return (math.cos(g/2),*(math.sin(g/2)*x for x in n))
def qmul(a,b):
 w,x,y,z=a; W,X,Y,Z=b
 return (w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W)
def qconj(q): return (q[0],-q[1],-q[2],-q[3])
def rotate(q,v): return qmul(qmul(q,(0.,*v)),qconj(q))[1:]
def audit(samples=2401):
 assert samples>=3 and (samples-1)%2==0
 err={k:0. for k in ("edge","period","antipodal","qnorm","qaction")}
 edges=states=0
 for axis in AXES:
  e1,e2,n=frame(axis)
  for k in range(samples):
   g=TAU*k/(samples-1); pts=panel(g,axis); q=qaxis(axis,g)
   for j in range(3):
    err["edge"]=max(err["edge"],abs(norm(sub(pts[(j+1)%3],pts[j]))-1)); edges+=1
   err["qnorm"]=max(err["qnorm"],abs(norm(q)-1))
   target=add(scale(e1,math.cos(g)),scale(e2,math.sin(g)))
   err["qaction"]=max(err["qaction"],norm(sub(rotate(q,e1),target)))
   states+=1
  p0,pp,p2=panel(0,axis),panel(math.pi,axis),panel(TAU,axis)
  err["period"]=max(err["period"],*(norm(sub(a,b)) for a,b in zip(p0,p2)))
  err["antipodal"]=max(err["antipodal"],*(norm(add(a,b)) for a,b in zip(p0,pp)))
  assert qaxis(axis,0)==(1.,0.,0.,0.)
  assert max(abs(x-y) for x,y in zip(qaxis(axis,TAU),(-1.,0.,0.,0.)))<1e-14
  assert max(abs(x-y) for x,y in zip(qaxis(axis,2*TAU),(1.,0.,0.,0.)))<1e-14
 assert max(err.values())<2e-10,err
 return {"status":"PASS","oriented_panels":8,"samples_per_panel":samples,
 "panel_states":states,"edge_instances":edges,"SU2_action_checks":states,
 "max_residuals":err,"exact_endpoint_law":{"q(0)":"+1","q(2pi)":"-1","q(4pi)":"+1","P(2pi)":"P(0)","P(pi)":"-P(0)"},
 "labels":{"panel_coordinate_periodicity":"EXACT_ANALYTIC_IDENTITY","constant_edge_lengths":"PROVED_FROM_PARAMETRIZATION","SU2_lift_sign":"EXACT_ANALYTIC_IDENTITY","sampled_eight_panel_audit":"NUMERIC","complete_linkage_closure":"OPEN","physical_spin_1_2_interpretation":"NOT_CLAIMED"}}
if __name__=="__main__":
 r=audit(); print("T312 continuous 2pi panel Spin monodromy: PASS")
 for k,v in r.items(): print(f"{k}: {v}")
