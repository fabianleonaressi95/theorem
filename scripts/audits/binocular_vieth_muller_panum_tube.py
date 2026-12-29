#!/usr/bin/env python3
"""Vieth-Muller horopter and disparity-space Panum tube audit."""
from __future__ import annotations
import json, math
import numpy as np

def eye_centres(b):
    if b<=0: raise ValueError("baseline must be positive")
    return np.array([-b/2,0.,0.]),np.array([b/2,0.,0.])
def fixation_point(f):
    if f<=0: raise ValueError("fixation distance must be positive")
    return np.array([0.,0.,f])
def vieth_muller_circle(b,f):
    a=b/2; c=(f*f-a*a)/(2*f)
    return c,math.sqrt(a*a+c*c)
def horopter_point(phi,b,f):
    c,r=vieth_muller_circle(b,f)
    return np.array([r*math.sin(phi),0.,c+r*math.cos(phi)])
def angular_retinal_coordinates(X,C,F):
    v=np.asarray(X,float)-np.asarray(C,float); vf=np.asarray(F,float)-np.asarray(C,float)
    if np.linalg.norm(v)<1e-14: raise ValueError("point coincides with eye centre")
    def angles(w):
        return np.array([math.atan2(float(w[0]),float(w[2])),
                         math.atan2(float(w[1]),math.hypot(float(w[0]),float(w[2])))])
    return angles(v)-angles(vf)
def binocular_disparity_residual(X,b,f):
    CL,CR=eye_centres(b); F=fixation_point(f)
    d=angular_retinal_coordinates(X,CL,F)-angular_retinal_coordinates(X,CR,F)
    d[0]=(d[0]+math.pi)%(2*math.pi)-math.pi
    return d
def panum_weight(X,b,f,covariance):
    S=np.asarray(covariance,float)
    if S.shape!=(2,2) or not np.allclose(S,S.T): raise ValueError("covariance must be symmetric 2x2")
    np.linalg.cholesky(S)
    d=binocular_disparity_residual(X,b,f); m2=float(d@np.linalg.solve(S,d))
    return math.exp(-.5*m2),d,m2
def local_directional_tube_halfwidth(phi,b,f,covariance,direction,k=1.0,step=1e-5):
    """First-order scene-space half-width along a chosen unit direction."""
    H=horopter_point(phi,b,f)
    v=np.asarray(direction,float)
    if v.shape!=(3,) or np.linalg.norm(v)<1e-14: raise ValueError("direction must be a nonzero 3-vector")
    v=v/np.linalg.norm(v)
    dp=binocular_disparity_residual(H+step*v,b,f)
    dm=binocular_disparity_residual(H-step*v,b,f)
    J=(dp-dm)/(2*step)
    precision=np.linalg.inv(np.asarray(covariance,float))
    rate=float(J@precision@J)
    if rate<=1e-24: return None,J  # first-order insensitive direction; width is not finite at this order
    return k/math.sqrt(rate),J

def local_normal_tube_halfwidth(phi,b,f,covariance,k=1.0,step=1e-5):
    normal=np.array([math.sin(phi),0.,math.cos(phi)])
    return local_directional_tube_halfwidth(phi,b,f,covariance,normal,k,step)

def local_vertical_tube_halfwidth(phi,b,f,covariance,k=1.0,step=1e-5):
    return local_directional_tube_halfwidth(phi,b,f,covariance,[0.,1.,0.],k,step)


def audit():
    b=.12; f=4.; CL,CR=eye_centres(b); F=fixation_point(f)
    c,r=vieth_muller_circle(b,f); phi_max=math.acos(-c/r); phis=np.linspace(-phi_max+0.01,phi_max-0.01,257)
    circle=np.array([horopter_point(float(p),b,f) for p in phis])
    ds=np.array([binocular_disparity_residual(X,b,f) for X in circle])
    eq=np.array([X[0]**2+(X[2]-c)**2-r*r for X in circle])
    cov=np.diag([math.radians(.25)**2]*2); samples=[]
    for phi in (0.,.6,1.2):
        H=horopter_point(phi,b,f)
        normal=np.array([math.sin(phi),0.,math.cos(phi)])
        halfwidth,Jn=local_normal_tube_halfwidth(phi,b,f,cov,k=1.0)
        vertical_halfwidth,Jy=local_vertical_tube_halfwidth(phi,b,f,cov,k=1.0)
        for off in (-.1,0.,.1):
            w,d,m2=panum_weight(H+off*normal,b,f,cov)
            samples.append({"phi":phi,"normal_offset_m":off,"disparity_rad":d.tolist(),"mahalanobis2":m2,"weight":w,
                            "local_1sigma_horizontal_halfwidth_m":halfwidth,"horizontal_normal_derivative_rad_per_m":Jn.tolist(),"local_1sigma_vertical_halfwidth_m":vertical_halfwidth,"vertical_derivative_rad_per_m":Jy.tolist()})
    return {"classification":"NUMERIC_SYMMETRIC_BINOCULAR_HOROPTER_AUDIT",
      "baseline_m":b,"fixation_distance_m":f,"eye_centres":[CL.tolist(),CR.tolist()],
      "fixation_point":F.tolist(),"circle_centre_xz":[0.,c],"circle_radius_m":r,
      "circle_equation":"x^2 + (z-c)^2 = radius^2, y=0", "sampled_branch":"visible front arc z>0",
      "max_circle_equation_residual":float(np.max(np.abs(eq))),
      "max_horopter_disparity_residual_rad":float(np.max(np.abs(ds))),
      "panum_covariance_rad2":cov.tolist(),"panum_samples":samples,
      "interpretation":{"horopter":"zero binocular retinal-disparity locus in the horizontal fixation plane for this symmetric geometry",
      "panum":"elliptic tolerance in retinal disparity coordinates; inverse image in scene space is a disparity tube",
      "caveat":"Gaussian and covariance are illustrative, not a physiological calibration"}}
if __name__=="__main__": print(json.dumps(audit(),indent=2,sort_keys=True))
