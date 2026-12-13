#!/usr/bin/env python3
"""Oblique cut of a sphere into two caps; move one cap and study rim ellipses.

Each rim is sampled in 3D and must visit at least four strict Cartesian octants.
Projected ellipse crossings and genuine 3D rim contacts are reported separately.
"""
import argparse, json, math
import numpy as np
from scipy.optimize import root

def rot_x(a):
    c,s=math.cos(a),math.sin(a)
    return np.array([[1,0,0],[0,c,-s],[0,s,c]],float)
def rot_y(a):
    c,s=math.cos(a),math.sin(a)
    return np.array([[c,0,s],[0,1,0],[-s,0,c]],float)
def rot_z(a):
    c,s=math.cos(a),math.sin(a)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]],float)
def basis(n):
    n=np.asarray(n,float); n=n/np.linalg.norm(n)
    e=np.eye(3)[np.argmin(np.abs(n))]
    u=np.cross(n,e); u/=np.linalg.norm(u)
    v=np.cross(n,u); v/=np.linalg.norm(v)
    return n,u,v
def octants(center,u,v,R,N=8192,tol=1e-9):
    t=np.arange(N)*2*np.pi/N
    pts=center+R*(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v)
    found=set()
    for p in pts:
        if np.min(np.abs(p))>tol:
            found.add(''.join('+' if x>0 else '-' for x in p))
    return sorted(found)
def point(t,c,u,v,R):
    return c+R*(u*np.cos(t)+v*np.sin(t))
def solve(R=1.,cut_normal=(1,1,1),translation=(.35,-.2,.1),
          angles=(.12,.25,-.08),grid=28,min_octants=4,tol=1e-8):
    if R<=0: raise ValueError("R must be positive")
    n,u,v=basis(cut_normal)
    a,b,g=angles; Q=rot_z(g)@rot_y(b)@rot_x(a)
    c=np.asarray(translation,float)
    c0=np.zeros(3); c1=c
    u0,v0=u,v; u1,v1=Q@u,Q@v
    occ0=octants(c0,u0,v0,R); occ1=octants(c1,u1,v1,R)
    # projected rim curves P(c)+R(Pu cos t+Pv sin t)
    def xy(t,cc,uu,vv):
        p=point(t,cc,uu,vv,R); return p[:2]
    def F(ts): return xy(ts[0],c0,u0,v0)-xy(ts[1],c1,u1,v1)
    roots=[]
    for t0 in np.linspace(0,2*np.pi,grid,endpoint=False):
      for s0 in np.linspace(0,2*np.pi,grid,endpoint=False):
        sol=root(F,[t0,s0])
        if not sol.success or np.linalg.norm(F(sol.x))>tol: continue
        t,s=np.mod(sol.x,2*np.pi)
        if all(abs(np.angle(np.exp(1j*(t-r[0]))) )>1e-6 or
               abs(np.angle(np.exp(1j*(s-r[1]))) )>1e-6 for r in roots):
          roots.append((float(t),float(s)))
    hits=[]
    for t,s in sorted(roots):
        p0=point(t,c0,u0,v0,R); p1=point(s,c1,u1,v1,R)
        p=(p0[:2]+p1[:2])/2
        # triangle uses the projected rim centres and the crossing
        A=c0[:2]; B=c1[:2]; base=np.linalg.norm(B-A)
        sides=[float(base),float(np.linalg.norm(p-B)),float(np.linalg.norm(p-A))]
        area=float(.5*np.cross(B-A,p-A))
        def ang(x,y,z):
            w=x-y; q=z-y; den=np.linalg.norm(w)*np.linalg.norm(q)
            return float(np.arccos(np.clip(np.dot(w,q)/den,-1,1))) if den else None
        hits.append(dict(parameters=[t,s],xy=p.tolist(),
          projected_residual=float(np.linalg.norm(p0[:2]-p1[:2])),
          spatial_rim_gap=float(np.linalg.norm(p0-p1)),
          triangle=dict(signed_area=area,sides=sides,
            angles_rad=[ang(B,A,p),ang(A,B,p),ang(A,p,B)])))
    coverage=len(occ0)>=min_octants and len(occ1)>=min_octants
    return dict(status="NUMERIC" if coverage else "REJECTED_OCTANT_COVERAGE",
      radius=R,cut_normal_unit=n.tolist(),translation=c.tolist(),
      euler_xyz=list(angles),projection="orthographic xy",
      octant_threshold=min_octants,
      fixed_rim_octants=occ0,moved_rim_octants=occ1,
      octant_coverage_pass=coverage,projected_intersection_count=len(hits),
      hits=hits,
      interpretation="A projected crossing is not a 3D contact unless spatial_rim_gap is within tolerance.")
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--radius',type=float,default=1.)
    p.add_argument('--cut-normal',type=float,nargs=3,default=(1,1,1))
    p.add_argument('--translation',type=float,nargs=3,default=(.35,-.2,.1))
    p.add_argument('--angles',type=float,nargs=3,default=(.12,.25,-.08))
    p.add_argument('--grid',type=int,default=28)
    a=p.parse_args()
    print(json.dumps(solve(a.radius,a.cut_normal,a.translation,a.angles,a.grid),indent=2))
if __name__=='__main__': main()
