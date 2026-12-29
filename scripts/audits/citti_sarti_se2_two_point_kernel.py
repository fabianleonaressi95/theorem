#!/usr/bin/env python3
"""Numerical two-point transition kernel on relative SE(2) for FP=X1+X2^2."""
from __future__ import annotations
import argparse, json
import numpy as np


def compose(g,h):
    x,y,t=map(float,g); u,v,p=map(float,h)
    c,s=np.cos(t),np.sin(t)
    return np.array([x+c*u-s*v,y+s*u+c*v,(t+p)%(2*np.pi)])


def inverse(g):
    x,y,t=map(float,g); c,s=np.cos(t),np.sin(t)
    return np.array([-c*x-s*y,s*x-c*y,(-t)%(2*np.pi)])


def relative_pose(g,h):
    return compose(inverse(g),h)


def solve_relative_kernel(nx=41,ny=41,ntheta=32,half_width=2.5,
                          sigma_xy=0.12,sigma_theta=0.16,final_time=0.08,max_dt=None):
    """Cell-centred upwind x,y; periodic angular diffusion; open spatial edges."""
    dx=2*half_width/nx; dy=2*half_width/ny; dth=2*np.pi/ntheta
    x=-half_width+(np.arange(nx)+0.5)*dx
    y=-half_width+(np.arange(ny)+0.5)*dy
    theta=np.arange(ntheta)*dth
    X,Y,T=np.meshgrid(x,y,theta,indexing="ij")
    c,s=np.cos(T),np.sin(T)
    da=np.minimum(theta,2*np.pi-theta)
    p=np.exp(-(X*X+Y*Y)/(2*sigma_xy**2)
             -da[None,None,:]**2/(2*sigma_theta**2))
    p/=p.sum()*dx*dy*dth
    stable_dt=0.42/(1/dx+1/dy+2/dth**2)
    requested_dt=stable_dt if max_dt is None else float(max_dt)
    if requested_dt <= 0 or requested_dt > stable_dt*(1+1e-12):
        raise ValueError(f\"max_dt must be positive and <= stability limit {stable_dt}\")
    nsteps=int(np.ceil(final_time/requested_dt)); dt=final_time/nsteps
    for _ in range(nsteps):
        left=np.zeros_like(p); left[1:]=p[:-1]
        right=np.zeros_like(p); right[:-1]=p[1:]
        down=np.zeros_like(p); down[:,1:]=p[:,:-1]
        up=np.zeros_like(p); up[:,:-1]=p[:,1:]
        dfx=np.where(c>=0,c*(p-left)/dx,c*(right-p)/dx)
        dfy=np.where(s>=0,s*(p-down)/dy,s*(up-p)/dy)
        d2=(np.roll(p,-1,axis=2)-2*p+np.roll(p,1,axis=2))/dth**2
        p+=dt*(-dfx-dfy+d2)
    mass=float(p.sum()*dx*dy*dth)
    edge=p[0].sum()+p[-1].sum()+p[:,0].sum()+p[:,-1].sum()
    return dict(density=p,x=x,y=y,theta=theta,dx=dx,dy=dy,dtheta=dth,
                time=final_time,dt=dt,steps=nsteps,mass=mass,
                minimum_density=float(p.min()),
                boundary_cell_mass_fraction=float(edge/max(p.sum(),1e-300)),
                grid=[nx,ny,ntheta],half_width=half_width)


def interpolate_kernel(sol,rel):
    u,v,phi=map(float,rel); x,y,th=sol["x"],sol["y"],sol["theta"]
    gx=(u-x[0])/sol["dx"]; gy=(v-y[0])/sol["dy"]
    if gx<0 or gy<0 or gx>len(x)-1 or gy>len(y)-1: return 0.0
    i,j=int(gx),int(gy); i1,j1=min(i+1,len(x)-1),min(j+1,len(y)-1)
    ax,ay=gx-i,gy-j
    gt=(phi%(2*np.pi))/sol["dtheta"]
    k=int(np.floor(gt))%len(th); k1=(k+1)%len(th); at=gt-np.floor(gt)
    p=sol["density"]; value=0.0
    for ii,wx in ((i,1-ax),(i1,ax)):
      for jj,wy in ((j,1-ay),(j1,ay)):
       for kk,wt in ((k,1-at),(k1,at)):
        value+=wx*wy*wt*p[ii,jj,kk]
    return float(value)


def two_point_kernel(sol,g,h):
    gh=relative_pose(g,h); hg=relative_pose(h,g)
    a=interpolate_kernel(sol,gh); b=interpolate_kernel(sol,hg)
    return dict(relative_g_to_h=gh.tolist(),relative_h_to_g=hg.tolist(),
                gamma_g_h=a,gamma_h_g=b,k_v1_symmetric=a+b)


def audit():
    sol=solve_relative_kernel()
    pairs=[([0,0,0],[.25,.10,.35]),([-.2,.1,.7],[.15,-.05,1]),([0,0,0],[0,0,0])]
    values=[two_point_kernel(sol,g,h) for g,h in pairs]
    a=np.array([.3,-.4,1.1])
    inv_err=[float(np.linalg.norm(relative_pose(compose(a,g),compose(a,h))-relative_pose(g,h))) for g,h in pairs]
    rec_err=[abs(two_point_kernel(sol,g,h)["k_v1_symmetric"]-
                 two_point_kernel(sol,h,g)["k_v1_symmetric"]) for g,h in pairs]
    return dict(operator="FP=X1+X2^2",
      group_law="(x,theta)*(u,phi)=(x+R_theta u,theta+phi)",
      kernel_convention="Gamma_t(g,h)=k_t(g^{-1}h)",epistemic_status="NUMERIC",
      solver={k:(v.tolist() if isinstance(v,np.ndarray) else v)
              for k,v in sol.items() if k!="density"},
      mass_error=abs(sol["mass"]-1),minimum_density=sol["minimum_density"],
      left_translation_invariance_max_error=max(inv_err),
      symmetric_kernel_reciprocity_max_error=max(rec_err),pairs=values,
      limitations=["regularized source; finite time and finite box",
       "open advective spatial boundaries; interpolation error",
       "no grid-refinement convergence claim",
       "symmetrization is a sum, not a claim that Gamma is reversible",
       "2pi-periodic oriented SE(2); pi-periodic quotient not yet audited"])


def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--json",action="store_true")
    args=ap.parse_args(); out=audit()
    print(json.dumps(out,indent=2) if args.json else out)

if __name__=="__main__": main()
