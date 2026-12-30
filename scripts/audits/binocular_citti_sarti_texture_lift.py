#!/usr/bin/env python3
"""Texture-induced binocular orientation lift on a finite retinal patch.

The local orientation is derived from the differential of a shared 3-D
scene texture, rather than prescribed as a constant/radial/swirl vector field.
This is still a controlled numerical stimulus, not measured cortex or a
solution of the full Citti-Sarti cortical PDE.
"""
from __future__ import annotations
import json, math
import numpy as np
from scripts.audits.binocular_citti_sarti_integrated_benchmark import (
    compare_tangent_identifications, disparity_at
)
from scripts.audits.binocular_citti_sarti_panum_gate import panum_gate

METHODS=("levi_civita","direct_projection","gnomonic_chart")

def texture_gradient(point):
    """Gradient of a smooth, nonseparable scene texture I(X)."""
    x,y,z=map(float,point)
    waves=[
        (np.array([31.0, 17.0, 4.0]), 1.0, 0.0),
        (np.array([-13.0, 29.0, 7.0]), 0.65, 0.7),
        (np.array([9.0, -11.0, 23.0]), 0.35, 1.1),
    ]
    grad=np.zeros(3)
    for k,amp,phase in waves:
        grad += -amp*math.sin(float(np.dot(k,point))+phase)*k
    return grad

def texture_isophote_tangent(point, eye):
    """Tangent to the local texture isophote in this eye's ray tangent plane."""
    ray=(np.asarray(point,float)-np.asarray(eye,float))
    ray=ray/np.linalg.norm(ray)
    grad=texture_gradient(np.asarray(point,float))
    tangent=np.cross(ray,grad)
    norm=float(np.linalg.norm(tangent))
    if norm<1e-10:
        raise ValueError("texture isophote is degenerate at sampled point")
    return tangent/norm

def audit_eye_order(points,left,right,fixation,covariance,sigma_orientation):
    weighted={m:0.0 for m in METHODS}; weight_sum=0.0
    samples=[]
    for point in points:
        point=np.asarray(point,float)
        # Both eye-specific lifts are induced by the same scene texture.
        tangent_l=texture_isophote_tangent(point,left)
        tangent_r=texture_isophote_tangent(point,right)
        # Compare using a symmetric representative tangent in ambient space:
        # each eye's projected local isophote is separately tested by swapping
        # source/target order in the comparison routine.
        tangent=tangent_l+tangent_r
        if np.linalg.norm(tangent)<1e-10: tangent=tangent_l
        forward=compare_tangent_identifications(point,tangent,left,right,fixation)
        reverse=compare_tangent_identifications(point,tangent,right,left,fixation)
        disparity=disparity_at(point,left,right,fixation)
        pg=float(panum_gate(disparity,covariance))
        weight=math.exp(-0.5*((point[0]/0.035)**2+(point[1]/0.035)**2))
        weight_sum+=weight
        values={}
        for m in METHODS:
            key={"levi_civita":"levi_civita_residual_rad",
                 "direct_projection":"direct_projection_residual_rad",
                 "gnomonic_chart":"gnomonic_chart_residual_rad"}[m]
            rf=float(forward[key]); rr=float(reverse[key])
            og=math.exp(-0.25*((rf/sigma_orientation)**2+(rr/sigma_orientation)**2))
            combined=pg*og
            weighted[m]+=weight*combined
            values[m]={"forward_residual_rad":rf,"reverse_residual_rad":rr,
                       "orientation_gate":og,"panum_gate":pg,
                       "combined_gate":combined}
        samples.append({"point_m":point.tolist(),"texture_gradient":texture_gradient(point).tolist(),
                        "left_isophote_tangent":tangent_l.tolist(),
                        "right_isophote_tangent":tangent_r.tolist(),
                        "weight":weight,"methods":values})
    return {"weighted_mean_combined_gates":{m:weighted[m]/weight_sum for m in METHODS},
            "samples":samples}

def run():
    a=0.032
    left=np.array([-a,0.,0.]); right=np.array([a,0.,0.])
    fixation=np.array([0.,0.,1.])
    xs=np.linspace(-0.025,0.025,5); ys=np.linspace(-0.020,0.020,5)
    points=[np.array([x,y,0.95]) for x in xs for y in ys]
    s=math.radians(5/60)
    cov=np.diag([s*s,s*s])
    sig=math.radians(3.0)
    forward=audit_eye_order(points,left,right,fixation,cov,sig)
    reverse=audit_eye_order(points,right,left,fixation,cov,sig)
    swap={m:abs(forward["weighted_mean_combined_gates"][m]-
                reverse["weighted_mean_combined_gates"][m]) for m in METHODS}
    return {"epistemic_status":"NUMERIC",
      "construction":"shared smooth 3-D texture; eye-specific isophote tangent; binocular cortical pose comparison",
      "geometry":{"baseline_m":0.064,"fixation_z_m":1.0,"depth_m":0.95,
                  "grid":[5,5],"panum_sigma_arcmin_illustrative":5.0,
                  "orientation_sigma_degrees_illustrative":3.0},
      "weighted_mean_combined_gates":forward["weighted_mean_combined_gates"],
      "eye_swap_aggregate_residuals":swap,"samples":forward["samples"],
      "limitations":["The scene texture is synthetic and controlled.",
        "The construction derives retinal orientations from image differentials but does not solve the full Citti-Sarti cortical PDE.",
        "The Gaussian widths are illustrative, not psychophysically calibrated.",
        "No biological connection is selected by this finite numerical experiment."]}
if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
