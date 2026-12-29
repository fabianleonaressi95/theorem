#!/usr/bin/env python3
"""Panum-gated binocular lift of Citti–Sarti association kernels.

The monocular kernels are inputs; this module defines only a proposed
cross-eye coupling and does not approximate the paper Fokker–Planck kernel.
"""
from __future__ import annotations
import json
import numpy as np

def panum_gate(disparity, covariance):
    """Mahalanobis Gaussian gate; covariance must be symmetric positive definite."""
    d=np.asarray(disparity,dtype=float); s=np.asarray(covariance,dtype=float)
    if d.shape[-1]!=2 or s.shape!=(2,2): raise ValueError("expected 2D disparity and 2x2 covariance")
    if not np.allclose(s,s.T,atol=1e-12): raise ValueError("covariance must be symmetric")
    if np.min(np.linalg.eigvalsh(s))<=0: raise ValueError("covariance must be positive definite")
    inv=np.linalg.inv(s)
    md2=np.einsum("...i,ij,...j->...",d,inv,d)
    return np.exp(-0.5*md2)

def binocular_association_kernel(k_left,k_right,delta_source,delta_target,covariance):
    """Product of monocular kernels with symmetric Panum gates at both endpoints."""
    kl=np.asarray(k_left,dtype=float); kr=np.asarray(k_right,dtype=float)
    if np.any(kl<0) or np.any(kr<0): raise ValueError("monocular kernels must be nonnegative")
    ws=panum_gate(delta_source,covariance); wt=panum_gate(delta_target,covariance)
    return kl*kr*np.sqrt(ws*wt)

def rotate_covariance(covariance,angle):
    c,s=np.cos(angle),np.sin(angle); r=np.array([[c,-s],[s,c]])
    return r@np.asarray(covariance,dtype=float)@r.T

def run():
    cov=np.diag([0.012**2,0.008**2]); d0=np.array([0.002,-0.001]); d1=np.array([0.018,0.004])
    angle=0.73; c,s=np.cos(angle),np.sin(angle); rot=np.array([[c,-s],[s,c]])
    w0=panum_gate(d1,cov); wr=panum_gate(rot@d1,rotate_covariance(cov,angle))
    return {"model":"paired SE(2)_L x SE(2)_R states with endpoint Panum gates",
      "near_disparity_gate":float(panum_gate(d0,cov)),"far_disparity_gate":float(w0),
      "near_pair_kernel":float(binocular_association_kernel(0.7,0.8,d0,d0,cov)),
      "far_pair_kernel":float(binocular_association_kernel(0.7,0.8,d1,d1,cov)),
      "rotation_covariance_residual":float(abs(w0-wr)),
      "eye_swap_residual":float(abs(w0-panum_gate(-d1,cov))),
      "limitations":["Monocular Citti–Sarti kernels are inputs, not recomputed here.",
       "Gaussian covariance is illustrative, not calibrated Panum data.",
       "No binocular orientation-transport law is specified.",
       "No neural dynamics or psychophysical validation is claimed."]}

if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))