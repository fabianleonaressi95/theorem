#!/usr/bin/env python3
"""Texture-induced binocular Citti-Sarti SE(2) cortical lift.

A shared 3-D texture induces eye-specific retinal isophote line fields.
Those line fields are lifted to SE(2) poses and evaluated with the existing
finite-time hypoelliptic kernel. This is a finite numerical cortical-lift
benchmark, not a continuum theorem or physiological model.
"""
from __future__ import annotations
import json, math
import numpy as np
from scripts.audits.citti_sarti_se2_two_point_kernel import solve_relative_kernel, two_point_kernel
from scripts.audits.binocular_citti_sarti_integrated_benchmark import (
    unit, retinal_frame, retinal_chart, gnomonic_differential_angle, disparity_at
)
from scripts.audits.binocular_citti_sarti_panum_gate import panum_gate

def texture_gradient(point):
    waves=((np.array([31.,17.,4.]),1.,0.),
           (np.array([-13.,29.,7.]),.65,.7),
           (np.array([9.,-11.,23.]),.35,1.1))
    grad=np.zeros(3)
    for k,amp,phase in waves:
        grad += -amp*math.sin(float(np.dot(k,point))+phase)*k
    return grad

def retinal_isophote_pose(point,eye,fixation):
    frame=retinal_frame(eye,fixation)
    ray=unit(np.asarray(point,float)-np.asarray(eye,float))
    tangent=np.cross(ray,texture_gradient(np.asarray(point,float)))
    tangent=unit(tangent-np.dot(tangent,ray)*ray)
    theta=gnomonic_differential_angle(point,tangent,eye,fixation) % math.pi
    xy=retinal_chart(point,eye,frame)
    return np.array([xy[0],xy[1],theta])

def align_line_angle(theta,reference):
    """Choose the equivalent unoriented line angle nearest the reference."""
    candidates=[theta+k*math.pi for k in range(-2,3)]
    return min(candidates,key=lambda x:abs(x-reference))

def edge_kernel(solution,pose_a,pose_b):
    b=pose_b.copy()
    b[2]=align_line_angle(float(b[2]),float(pose_a[2]))
    return float(two_point_kernel(solution,pose_a,b)["k_v1_symmetric"])

def run():
    half=.032
    left=np.array([-half,0.,0.]); right=np.array([half,0.,0.])
    fixation=np.array([0.,0.,1.])
    xs=np.linspace(-.025,.025,5); ys=np.linspace(-.02,.02,5); depth=.95
    points=[np.array([x,y,depth]) for x in xs for y in ys]
    poses={}; disparities={}
    for name,eye in (("left",left),("right",right)):
        poses[name]=[retinal_isophote_pose(p,eye,fixation) for p in points]
    disparities=[disparity_at(p,left,right,fixation) for p in points]
    solution=solve_relative_kernel(nx=41,ny=41,ntheta=32,half_width=2.5,
        sigma_xy=.12,sigma_theta=.16,final_time=.08)
    edges=[]
    for i in range(5):
      for j in range(5):
        q=5*i+j
        for ni,nj in ((i+1,j),(i,j+1)):
          if ni>=5 or nj>=5: continue
          r=5*ni+nj
          kl=edge_kernel(solution,poses["left"][q],poses["left"][r])
          kr=edge_kernel(solution,poses["right"][q],poses["right"][r])
          ds=float(panum_gate(disparities[q],np.eye(2)*math.radians(5/60)**2))
          dt=float(panum_gate(disparities[r],np.eye(2)*math.radians(5/60)**2))
          gate=math.sqrt(ds*dt)
          edges.append({"indices":[q,r],"left_cortical_kernel":kl,
             "right_cortical_kernel":kr,"panum_endpoint_gate":gate,
             "binocular_edge_score":kl*kr*gate})
    swapped=[{"indices":e["indices"],"left_cortical_kernel":e["right_cortical_kernel"],
      "right_cortical_kernel":e["left_cortical_kernel"],
      "panum_endpoint_gate":e["panum_endpoint_gate"],
      "binocular_edge_score":e["right_cortical_kernel"]*e["left_cortical_kernel"]*e["panum_endpoint_gate"]}
      for e in edges]
    score=float(np.mean([e["binocular_edge_score"] for e in edges]))
    swap_score=float(np.mean([e["binocular_edge_score"] for e in swapped]))
    return {"epistemic_status":"NUMERIC","model":"shared 3-D texture -> eye-specific retinal isophote line field -> gnomonic SE(2) lift -> finite-time Citti-Sarti hypoelliptic kernel -> binocular Panum edge gate",
      "geometry":{"baseline_m":.064,"fixation_z_m":1.,"depth_m":depth,"patch_grid":[5,5],
        "undirected_neighbor_edges":40,"orientation_quotient":"line angle modulo pi; nearest representative on each edge",
        "kernel_grid":solution["grid"],"kernel_time":solution["time"],
        "panum_sigma_arcmin_illustrative":5.},
      "kernel_diagnostics":{"mass":solution["mass"],"mass_error":abs(solution["mass"]-1.),
        "minimum_density":solution["minimum_density"],
        "boundary_cell_mass_fraction":solution["boundary_cell_mass_fraction"]},
      "mean_binocular_edge_score":score,"eye_swap_mean_residual":abs(score-swap_score),
      "mean_left_cortical_kernel":float(np.mean([e["left_cortical_kernel"] for e in edges])),
      "mean_right_cortical_kernel":float(np.mean([e["right_cortical_kernel"] for e in edges])),
      "mean_panum_endpoint_gate":float(np.mean([e["panum_endpoint_gate"] for e in edges])),
      "edges":edges,
      "limitations":["Synthetic scene texture; no measured retinal image.",
       "Finite-grid, finite-time kernel with open spatial boundaries and interpolation.",
       "The operator is the implemented FP=X1+X2^2 model, not a full calibrated cortical dynamics model.",
       "Panum width is illustrative; no psychophysical fit.",
       "No biological connection is inferred from this benchmark."]}
if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
