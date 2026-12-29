#!/usr/bin/env python3
"""Vieth-Muller horopter and disparity-space Panum tube audit.

Symmetric binocular pinhole geometry. The horopter is a circle in the
horizontal fixation plane; Panum tolerance is represented in retinal
disparity coordinates, not as an assumed Euclidean 3-D distance.
"""
from __future__ import annotations
import json
import math
import numpy as np


def eye_centres(baseline: float):
    if baseline <= 0:
        raise ValueError("baseline must be positive")
    a=baseline/2
    return np.array([-a,0.,0.]), np.array([a,0.,0.])


def fixation_point(distance: float):
    if distance <= 0:
        raise ValueError("fixation distance must be positive")
    return np.array([0.,0.,distance])


def vieth_muller_circle(baseline: float, fixation_distance: float):
    """Circle in x-z plane through both eyes and fixation."""
    a=baseline/2
    f=fixation_distance
    c=(f*f-a*a)/(2*f)
    radius=math.sqrt(a*a+c*c)
    return c,radius


def horopter_point(phi: float, baseline: float, fixation_distance: float):
    c,r=vieth_muller_circle(baseline,fixation_distance)
    return np.array([r*math.sin(phi),0.,c+r*math.cos(phi)])


def angular_retinal_coordinates(X, C, F):
    """Azimuth/elevation relative to each eye's own fixation direction."""
    X=np.asarray(X,dtype=float); C=np.asarray(C,dtype=float); F=np.asarray(F,dtype=float)
    v=X-C; vf=F-C
    if np.linalg.norm(v)<1e-14:
        raise ValueError("point coincides with eye centre")
    def angles(w):
        return np.array([math.atan2(float(w[0]),float(w[2])),
                         math.atan2(float(w[1]),math.hypot(float(w[0]),float(w[2])))])
    return angles(v)-angles(vf)


def binocular_disparity_residual(X, baseline, fixation_distance):
    """Horizontal sum and vertical difference of fovea-relative eccentricities."""
    CL,CR=eye_centres(baseline); F=fixation_point(fixation_distance)
    eL=angular_retinal_coordinates(X,CL,F)
    eR=angular_retinal_coordinates(X,CR,F)
    return np.array([eL[0]+eR[0], eL[1]-eR[1]])


def panum_weight(X, baseline, fixation_distance, covariance):
    S=np.asarray(covariance,dtype=float)
    if S.shape!=(2,2) or not np.allclose(S,S.T):
        raise ValueError("covariance must be symmetric 2x2")
    np.linalg.cholesky(S)
    d=binocular_disparity_residual(X,baseline,fixation_distance)
    m2=float(d@np.linalg.solve(S,d))
    return math.exp(-.5*m2),d,m2


def audit():
    b=.12; f=4.0
    CL,CR=eye_centres(b); F=fixation_point(f)
    c,r=vieth_muller_circle(b,f)
    phis=np.linspace(0,2*math.pi,257)[:-1]
    circle=np.array([horopter_point(float(p),b,f) for p in phis])
    residuals=np.array([binocular_disparity_residual(X,b,f) for X in circle])
    # Fixation is on the circle at phi=0; verify both eye centres and fixation.
    circle_equation=np.array([X[0]**2+(X[2]-c)**2-r*r for X in circle])
    # A small off-horopter 3-D cloud: Panum is a tube in disparity space.
    cov=np.diag([math.radians(.25)**2,math.radians(.25)**2])
    sample=[]
    for phi in (0.0,.6,1.2):
        H=horopter_point(phi,b,f)
        for offset in (-.01,0.,.01):
            X=H+np.array([0.,offset,0.])
            w,d,m2=panum_weight(X,b,f,cov)
            sample.append({"phi":phi,"vertical_offset_m":offset,
                           "disparity_rad":d.tolist(),"mahalanobis2":m2,"weight":w})
    return {
        "classification":"NUMERIC_SYMMETRIC_BINOCULAR_HOROPTER_AUDIT",
        "baseline_m":b,"fixation_distance_m":f,
        "eye_centres":[CL.tolist(),CR.tolist()],
        "fixation_point":F.tolist(),
        "circle_centre_xz":[0.,c],"circle_radius_m":r,
        "circle_equation":"x^2 + (z-c)^2 = radius^2, y=0",
        "max_circle_equation_residual":float(np.max(np.abs(circle_equation))),
        "max_horopter_disparity_residual_rad":float(np.max(np.abs(residuals))),
        "panum_covariance_rad2":cov.tolist(),
        "panum_samples":sample,
        "interpretation":{
            "horopter":"Vieth-Muller circle is the zero signed horizontal disparity locus in this symmetric fixation geometry",
            "panum":"elliptic tolerance region in two-dimensional retinal disparity coordinates; its inverse image in scene space is a disparity tube around the horopter",
            "caveat":"the Gaussian and covariance are illustrative; real Panum limits depend on eccentricity, stimulus, observer and direction",
        },
    }


if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
