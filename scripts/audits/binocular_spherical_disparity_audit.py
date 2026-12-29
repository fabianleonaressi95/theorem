#!/usr/bin/env python3
"""Binocular spherical-direction maps and Vieth–Müller disparity audit.

Coordinates: x horizontal, y vertical, z depth. The eyes are at (+/- b/2,0,0)
and fixation is on the mid-sagittal plane. Retinal coordinates are angular
charts in each eye's tangent frame; they are not anatomical retinal models.
"""
from __future__ import annotations
import json
import numpy as np


def unit(v):
    v=np.asarray(v,dtype=float)
    n=np.linalg.norm(v,axis=-1,keepdims=True)
    if np.any(n<=1e-14): raise ValueError("zero direction vector")
    return v/n


def eye_centres(baseline=0.064):
    return np.array([-baseline/2,0.,0.]),np.array([baseline/2,0.,0.])


def tangent_frame(eye,fixation):
    f=unit(np.asarray(fixation)-np.asarray(eye))
    up=np.array([0.,1.,0.])
    # horizontal tangent direction chosen so alpha is positive toward +x
    h=unit(np.array([f[2],0.,-f[0]]))
    v=unit(np.cross(f,h))
    return f,h,v


def spherical_retinal_chart(eye,fixation,points):
    """Return unit S2 directions and local angular coordinates (alpha,beta)."""
    d=unit(np.asarray(points,dtype=float)-np.asarray(eye))
    f,h,v=tangent_frame(eye,fixation)
    alpha=np.arctan2(d@h,d@f)
    beta=np.arctan2(d@v,np.sqrt((d@f)**2+(d@h)**2))
    return d,np.column_stack((alpha,beta))


def binocular_map(points,baseline=0.064,fixation=(0.,0.,1.0)):
    cl,cr=eye_centres(baseline)
    dl,rl=spherical_retinal_chart(cl,fixation,points)
    dr,rr=spherical_retinal_chart(cr,fixation,points)
    # Both alpha coordinates use the same world-horizontal sign convention.
    disparity=rl-rr
    return {"left_directions":dl,"right_directions":dr,
            "left_retinal_angles":rl,"right_retinal_angles":rr,
            "disparity":disparity}


def vieth_muller_circle(baseline=0.064,fixation_z=1.0,n=721):
    """Circle through both eye centres and fixation, sampled on its front arc."""
    c=baseline/2
    z0=(fixation_z**2-c**2)/(2*fixation_z)
    radius=np.sqrt(c*c+z0*z0)
    # Parametrize circle; retain the front (z >= 0) arc, including endpoints.
    theta=np.linspace(0.,2*np.pi,n)
    x=radius*np.cos(theta)
    z=z0+radius*np.sin(theta)
    keep=z>=-1e-13
    return np.column_stack((x[keep],np.zeros(np.count_nonzero(keep)),z[keep]))


def panum_weight(disparity,sigma_h=0.01,sigma_v=0.01):
    """Illustrative Gaussian tolerance kernel; sigmas require psychophysical calibration."""
    d=np.asarray(disparity,dtype=float)
    return np.exp(-0.5*((d[...,0]/sigma_h)**2+(d[...,1]/sigma_v)**2))


def run():
    baseline=0.064; fixation=(0.,0.,1.0)
    vm=vieth_muller_circle(baseline,fixation[2])
    m=binocular_map(vm,baseline,fixation)
    dh=m["disparity"]
    # Off-horopter control: a shallow horizontal-plane grid at fixed depth.
    xs=np.linspace(-0.12,0.12,41); zs=np.linspace(0.35,1.8,31)
    grid=np.array([(x,0.,z) for z in zs for x in xs])
    gm=binocular_map(grid,baseline,fixation)
    gd=gm["disparity"]
    return {
      "model":"two eyes as centres of two S2 direction spaces; tangent angular charts",
      "baseline_m":baseline,"fixation_m":list(fixation),
      "vieth_muller_visible_arc":{
        "sample_count":int(len(vm)),
        "max_abs_horizontal_disparity_rad":float(np.max(np.abs(dh[:,0]))),
        "max_abs_vertical_disparity_rad":float(np.max(np.abs(dh[:,1]))),
        "max_abs_disparity_rad":float(np.max(np.linalg.norm(dh,axis=1)))
      },
      "off_horopter_control":{
        "sample_count":int(len(grid)),
        "median_abs_horizontal_disparity_rad":float(np.median(np.abs(gd[:,0]))),
        "max_abs_horizontal_disparity_rad":float(np.max(np.abs(gd[:,0]))),
        "zero_disparity_fraction_tol_1e-8":float(np.mean(np.linalg.norm(gd,axis=1)<1e-8))
      },
      "illustrative_panum_kernel":{
        "sigma_h_rad":0.01,"sigma_v_rad":0.01,
        "weight_on_horopter_min":float(np.min(panum_weight(dh))),
        "weight_off_horopter_median":float(np.median(panum_weight(gd)))
      },
      "interpretation":"Vieth–Müller is a zero-disparity locus in this ideal symmetric geometry. The Gaussian is only a parameterized tolerance weighting, not a measured Panum area.",
      "limitations":[
       "Point eyes replace nodal points and omit refraction and ocular anatomy.",
       "The visual direction spheres S2 are spaces of rays, not literal spherical retinas.",
       "Retinal angular charts are local coordinates; no retinal sampling or cortical correspondence is modelled.",
       "Panum sigmas are illustrative and require psychophysical calibration.",
       "Only the symmetric horizontal-plane Vieth–Müller geometry is tested."
      ]
    }


if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
