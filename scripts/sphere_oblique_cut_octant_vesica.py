#!/usr/bin/env python3
"""Two hemispherical pieces cut from a sphere and hinged along a rim chord.

The sphere is first cut by an oblique plane n.x=0. The lower piece is then
rotated about a chord line of the common rim. Because the hinge is the line
through two points of the original rim, both boundary circles retain two
EXACT common 3-D points while their planes tilt and their centres translate.
Each circle must visit at least four strict Cartesian octants.
"""
import argparse, json, math
import numpy as np
from scipy.optimize import root

def basis(n):
    n=np.asarray(n,float)
    if n.shape!=(3,) or np.linalg.norm(n)==0: raise ValueError("cut_normal must be nonzero")
    n=n/np.linalg.norm(n)
    e=np.eye(3)[np.argmin(np.abs(n))]
    u=np.cross(n,e); u/=np.linalg.norm(u)
    v=np.cross(n,u); v/=np.linalg.norm(v)
    return n,u,v

def rotation(axis,theta):
    axis=np.asarray(axis,float); axis/=np.linalg.norm(axis)
    x,y,z=axis
    K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]],float)
    return np.eye(3)*math.cos(theta)+(1-math.cos(theta))*np.outer(axis,axis)+math.sin(theta)*K

def circle_point(t,center,u,v,R):
    return center+R*(u*math.cos(t)+v*math.sin(t))

def octant_labels(center,u,v,R,N=8192,tol=1e-9):
    t=np.arange(N)*2*np.pi/N
    pts=center+R*(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v)
    labels=set()
    for p in pts:
        if np.min(np.abs(p))>tol:
            labels.add(''.join('+' if x>0 else '-' for x in p))
    return sorted(labels)

def angle(a,b,c):
    x=a-b; y=c-b; den=np.linalg.norm(x)*np.linalg.norm(y)
    return float(np.arccos(np.clip(np.dot(x,y)/den,-1,1))) if den else None

def solve(R=1.,cut_normal=(1,1,1),chord_half_angle=.65,
          hinge_angle=.45,grid=32,min_octants=4,tol=1e-8):
    if R<=0: raise ValueError("R must be positive")
    if not (0<chord_half_angle<math.pi/2): raise ValueError("chord_half_angle must lie in (0, pi/2)")
    n,u,v=basis(cut_normal)
    delta=chord_half_angle
    # The two points at t=+/-delta define a chord and the hinge axis.
    p_plus=R*(math.cos(delta)*u+math.sin(delta)*v)
    p_minus=R*(math.cos(delta)*u-math.sin(delta)*v)
    hinge_axis=(p_plus-p_minus); hinge_axis/=np.linalg.norm(hinge_axis)
    hinge_pivot=(p_plus+p_minus)/2
    Q=rotation(hinge_axis,hinge_angle)
    # Rigid rotation around the chord line x -> Qx+c.
    c=hinge_pivot-Q@hinge_pivot
    center_fixed=np.zeros(3); center_moved=c
    uf,vf=u,v; um,vm=Q@u,Q@v
    fixed_oct=octant_labels(center_fixed,uf,vf,R)
    moved_oct=octant_labels(center_moved,um,vm,R)

    def xy(t,center,uu,vv): return circle_point(t,center,uu,vv,R)[:2]
    def F(ts): return xy(ts[0],center_fixed,uf,vf)-xy(ts[1],center_moved,um,vm)
    roots=[]
    for t0 in np.linspace(0,2*np.pi,grid,endpoint=False):
      for s0 in np.linspace(0,2*np.pi,grid,endpoint=False):
        sol=root(F,[t0,s0])
        if not sol.success or np.linalg.norm(F(sol.x))>tol: continue
        t,s=np.mod(sol.x,2*np.pi)
        if all(abs(np.angle(np.exp(1j*(t-r[0]))))>1e-6 or
               abs(np.angle(np.exp(1j*(s-r[1]))))>1e-6 for r in roots):
          roots.append((float(t),float(s)))
    hits=[]
    for t,s in sorted(roots):
        x0=circle_point(t,center_fixed,uf,vf,R)
        x1=circle_point(s,center_moved,um,vm,R)
        p=(x0[:2]+x1[:2])/2
        A=center_fixed[:2]; B=center_moved[:2]
        side=[float(np.linalg.norm(A-B)),float(np.linalg.norm(p-B)),float(np.linalg.norm(p-A))]
        area=float(.5*((B[0]-A[0])*(p[1]-A[1])-(B[1]-A[1])*(p[0]-A[0])))
        hits.append(dict(parameters=[t,s],xy=p.tolist(),
          projected_residual=float(np.linalg.norm(x0[:2]-x1[:2])),
          spatial_rim_gap=float(np.linalg.norm(x0-x1)),
          triangle=dict(signed_area=area,sides=side,
            angles_rad=[angle(B,A,p),angle(A,B,p),angle(A,p,B)])))
    coverage=len(fixed_oct)>=min_octants and len(moved_oct)>=min_octants
    contacts=[]
    for label,point in [("plus",p_plus),("minus",p_minus)]:
        moved=Q@point+c
        contacts.append(dict(label=label,point=point.tolist(),
                             spatial_gap=float(np.linalg.norm(point-moved))))
    return dict(status="NUMERIC" if coverage else "REJECTED_OCTANT_COVERAGE",
      radius=R,cut_normal_unit=n.tolist(),hinge_axis=hinge_axis.tolist(),
      hinge_pivot=hinge_pivot.tolist(),hinge_angle=hinge_angle,
      induced_translation=c.tolist(),projection="orthographic xy",
      octant_threshold=min_octants,fixed_rim_octants=fixed_oct,
      moved_rim_octants=moved_oct,octant_coverage_pass=coverage,
      projected_intersection_count=len(hits),hits=hits,
      exact_3d_hinge_contacts=contacts,
      interpretation="The two rims share the two hinge endpoints in 3D; other projected crossings may have nonzero spatial gap.")

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--radius',type=float,default=1.)
    p.add_argument('--cut-normal',type=float,nargs=3,default=(1,1,1))
    p.add_argument('--chord-half-angle',type=float,default=.65)
    p.add_argument('--hinge-angle',type=float,default=.45)
    p.add_argument('--grid',type=int,default=32)
    a=p.parse_args()
    print(json.dumps(solve(a.radius,a.cut_normal,a.chord_half_angle,a.hinge_angle,a.grid),indent=2))
if __name__=='__main__': main()
