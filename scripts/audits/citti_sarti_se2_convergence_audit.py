#!/usr/bin/env python3
"""Grid/domain refinement audit for the relative-SE(2) Citti-Sarti kernel.

This is a numerical diagnostic, not a proof of convergence. It compares
solutions at fixed physical time/domain after trilinear interpolation to a
common cell-centred grid, and separately compares two domains at similar dx.
"""
from __future__ import annotations
import argparse, json
import numpy as np
from scripts.audits.citti_sarti_se2_two_point_kernel import solve_relative_kernel


def sample_to_grid(sol, xq, yq, tq):
    """Trilinearly sample density; angle periodic, spatial exterior is zero."""
    x,y,th=sol["x"],sol["y"],sol["theta"]
    gx=(xq-x[0])/sol["dx"]; gy=(yq-y[0])/sol["dy"]
    valid=(gx>=0)&(gy>=0)&(gx<=len(x)-1)&(gy<=len(y)-1)
    i=np.clip(np.floor(gx).astype(int),0,len(x)-1)
    j=np.clip(np.floor(gy).astype(int),0,len(y)-1)
    i1=np.minimum(i+1,len(x)-1); j1=np.minimum(j+1,len(y)-1)
    ax=np.clip(gx-i,0,1); ay=np.clip(gy-j,0,1)
    gt=(tq%(2*np.pi))/sol["dtheta"]
    k=np.floor(gt).astype(int)%len(th); k1=(k+1)%len(th)
    at=gt-np.floor(gt)
    p=sol["density"]
    out=np.zeros(np.broadcast(xq,yq,tq).shape,dtype=float)
    for ii,wx in ((i,1-ax),(i1,ax)):
      for jj,wy in ((j,1-ay),(j1,ay)):
       for kk,wt in ((k,1-at),(k1,at)):
        out += wx*wy*wt*p[ii,jj,kk]
    return np.where(valid,out,0.0)


def moments(sol):
    p=sol["density"]; x,y,t=sol["x"],sol["y"],sol["theta"]
    dx,dy,dt=sol["dx"],sol["dy"],sol["dtheta"]
    w=p*dx*dy*dt
    X,Y,T=np.meshgrid(x,y,t,indexing="ij")
    return np.array([w.sum(),(w*X).sum(),(w*Y).sum(),
                     (w*np.cos(T)).sum(),(w*np.sin(T)).sum(),
                     (w*(X*X+Y*Y)).sum()])


def compare_on_common_grid(a,b):
    # Use a's cell centres and angular nodes as the common integration grid.
    X,Y,T=np.meshgrid(a["x"],a["y"],a["theta"],indexing="ij")
    pa=a["density"]; pb=sample_to_grid(b,X,Y,T)
    vol=a["dx"]*a["dy"]*a["dtheta"]
    diff=pa-pb
    l1=float(np.sum(np.abs(diff))*vol)
    l2=float(np.sqrt(np.sum(diff*diff)*vol))
    norm1=float(np.sum(np.abs(pa))*vol)
    norm2=float(np.sqrt(np.sum(pa*pa)*vol))
    return {"L1_absolute":l1,"L1_relative_to_first":l1/max(norm1,1e-300),
            "L2_absolute":l2,"L2_relative_to_first":l2/max(norm2,1e-300),
            "moment_L2":float(np.linalg.norm(moments(a)-moments(b)))}


def run_grid_refinement():
    configs=[(25,20),(33,28),(45,40)]
    sols=[solve_relative_kernel(nx=n,ny=n,ntheta=m,half_width=3.0,
             sigma_xy=.18,sigma_theta=.22,final_time=.06) for n,m in configs]
    adjacent=[compare_on_common_grid(sols[i],sols[i+1]) for i in range(len(sols)-1)]
    return {"fixed_domain":3.0,"fixed_final_time":.06,
       "regularization":{"sigma_xy":.18,"sigma_theta":.22},
       "resolutions":[{"grid":s["grid"],"dx":s["dx"],"dtheta":s["dtheta"],
          "dt":s["dt"],"steps":s["steps"],"mass":s["mass"],
          "mass_error":abs(s["mass"]-1),"minimum_density":s["minimum_density"],
          "boundary_cell_mass_fraction":s["boundary_cell_mass_fraction"],
          "moments":moments(s).tolist()} for s in sols],
       "adjacent_common_grid_differences":adjacent,
       "interpretation":"Differences are diagnostics; monotone decrease is required before claiming convergence."}


def run_domain_sensitivity():
    # Similar spatial mesh width, same time, angular grid, and source width.
    small=solve_relative_kernel(nx=33,ny=33,ntheta=28,half_width=3.0,
       sigma_xy=.18,sigma_theta=.22,final_time=.06)
    large=solve_relative_kernel(nx=45,ny=45,ntheta=28,half_width=4.0,
       sigma_xy=.18,sigma_theta=.22,final_time=.06)
    # Compare both solutions on the same interior physical sample lattice.
    q=np.linspace(-2.5,2.5,21)
    th=np.arange(28)*2*np.pi/28
    X,Y,T=np.meshgrid(q,q,th,indexing="ij")
    p0=sample_to_grid(small,X,Y,T); p1=sample_to_grid(large,X,Y,T)
    vol=(q[1]-q[0])**2*(2*np.pi/len(th))
    d=p0-p1
    return {"small_domain":{"half_width":3.0,"grid":small["grid"],
             "dx":small["dx"],"mass":small["mass"],
             "boundary_cell_mass_fraction":small["boundary_cell_mass_fraction"]},
       "large_domain":{"half_width":4.0,"grid":large["grid"],
             "dx":large["dx"],"mass":large["mass"],
             "boundary_cell_mass_fraction":large["boundary_cell_mass_fraction"]},
       "interior_common_lattice":{"L1_absolute":float(np.sum(np.abs(d))*vol),
             "L2_absolute":float(np.sqrt(np.sum(d*d)*vol)),
             "max_abs_difference":float(np.max(np.abs(d)))},
       "moment_difference_L2":float(np.linalg.norm(moments(small)-moments(large))),
       "interpretation":"Domain sensitivity is confounded slightly by the matched-but-not-identical dx; report it as a diagnostic, not a clean domain-only limit."}


def audit():
    return {"epistemic_status":"NUMERIC","grid_refinement":run_grid_refinement(),
            "domain_sensitivity":run_domain_sensitivity(),
            "claims_not_made":["continuum convergence theorem","exact Green function",
              "physiological calibration","theta modulo pi quotient validation"]}


def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--json",action="store_true")
    args=ap.parse_args(); result=audit()
    print(json.dumps(result,indent=2) if args.json else result)


if __name__=="__main__": main()
