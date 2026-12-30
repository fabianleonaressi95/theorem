#!/usr/bin/env python3
"""Texture-induced binocular orientation lift on a finite retinal patch.

Local orientations are induced by the differential of one shared synthetic
3-D scene texture. This is a geometric retinal lift, not a cortical PDE.
"""
import json, math
import numpy as np
from scripts.audits.binocular_citti_sarti_integrated_benchmark import compare_tangent_identifications, disparity_at
from scripts.audits.binocular_citti_sarti_panum_gate import panum_gate

METHODS=("levi_civita","direct_projection","gnomonic_chart")
KEYS={"levi_civita":"levi_civita_residual_rad","direct_projection":"direct_projection_residual_rad","gnomonic_chart":"gnomonic_chart_residual_rad"}

def texture_gradient(point):
    waves=((np.array([31.,17.,4.]),1.,0.),
           (np.array([-13.,29.,7.]),.65,.7),
           (np.array([9.,-11.,23.]),.35,1.1))
    grad=np.zeros(3)
    for k,amp,phase in waves:
        grad += -amp*math.sin(float(np.dot(k,point))+phase)*k
    return grad

def isophote_tangent(point,eye):
    ray=np.asarray(point,float)-np.asarray(eye,float); ray/=np.linalg.norm(ray)
    tangent=np.cross(ray,texture_gradient(np.asarray(point,float)))
    norm=float(np.linalg.norm(tangent))
    if norm<1e-10: raise ValueError("degenerate texture isophote")
    return tangent/norm

def audit(points,left,right,fixation,cov,sigma):
    accum={m:0. for m in METHODS}; wsum=0.; samples=[]
    for point in points:
        point=np.asarray(point,float)
        tl=isophote_tangent(point,left); tr=isophote_tangent(point,right)
        # Compare eye-specific texture orientations: the common ambient
        # representative is their normalized bisector, with both eye orders
        # evaluated to avoid silently privileging one eye.
        common=tl+tr
        if np.linalg.norm(common)<1e-10: common=tl
        common=common/np.linalg.norm(common)
        f=compare_tangent_identifications(point,common,left,right,fixation)
        r=compare_tangent_identifications(point,common,right,left,fixation)
        pg=float(panum_gate(disparity_at(point,left,right,fixation),cov))
        w=math.exp(-.5*((point[0]/.035)**2+(point[1]/.035)**2)); wsum+=w
        vals={}
        for m in METHODS:
            rf=float(f[KEYS[m]]); rr=float(r[KEYS[m]])
            og=math.exp(-.25*((rf/sigma)**2+(rr/sigma)**2))
            cg=pg*og; accum[m]+=w*cg
            vals[m]={"forward_residual_rad":rf,"reverse_residual_rad":rr,
                     "orientation_gate":og,"panum_gate":pg,"combined_gate":cg}
        samples.append({"point_m":point.tolist(),"texture_gradient":texture_gradient(point).tolist(),
                        "left_isophote_tangent":tl.tolist(),"right_isophote_tangent":tr.tolist(),
                        "weight":w,"methods":vals})
    return {"weighted_mean_combined_gates":{m:accum[m]/wsum for m in METHODS},"samples":samples}

def run():
    a=.032; left=np.array([-a,0.,0.]); right=np.array([a,0.,0.]); fixation=np.array([0.,0.,1.])
    pts=[np.array([x,y,.95]) for x in np.linspace(-.025,.025,5) for y in np.linspace(-.02,.02,5)]
    s=math.radians(5/60); cov=np.diag([s*s,s*s]); sig=math.radians(3.)
    f=audit(pts,left,right,fixation,cov,sig); r=audit(pts,right,left,fixation,cov,sig)
    residuals={m:abs(f["weighted_mean_combined_gates"][m]-r["weighted_mean_combined_gates"][m]) for m in METHODS}
    return {"epistemic_status":"NUMERIC","construction":"shared synthetic 3-D texture; eye-specific isophote tangent; symmetrized binocular comparison",
      "geometry":{"baseline_m":.064,"fixation_z_m":1.,"depth_m":.95,"grid":[5,5],
                  "panum_sigma_arcmin_illustrative":5.,"orientation_sigma_degrees_illustrative":3.},
      "weighted_mean_combined_gates":f["weighted_mean_combined_gates"],
      "eye_swap_aggregate_residuals":residuals,"samples":f["samples"],
      "limitations":["Synthetic scene texture, not measured visual input.",
       "Not a full Citti-Sarti cortical PDE or neural-dynamics model.",
       "Gaussian widths are illustrative and uncalibrated.",
       "No biological tangent-plane connection is selected."]}
if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
