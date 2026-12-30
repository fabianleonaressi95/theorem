#!/usr/bin/env python3
"""Image-plane audit: Zernike pupil PSFs, conic point localization and Pascal residual.

Synthetic monochromatic scalar Fraunhofer model. It does not claim a physiological
retinal image model or that blurred centroids are neural feature correspondences.
"""
from __future__ import annotations
import json
import math
import numpy as np


def unit(v):
    v=np.asarray(v,dtype=float); n=np.linalg.norm(v)
    if n==0: raise ValueError("zero vector")
    return v/n


def camera_basis(center,target):
    f=unit(np.asarray(target,float)-np.asarray(center,float))
    up0=np.array([0.,1.,0.])
    right=unit(np.cross(up0,f)); up=unit(np.cross(f,right))
    return right,up,f


def project(point,center,target):
    r,u,f=camera_basis(center,target)
    v=np.asarray(point,float)-np.asarray(center,float)
    z=float(v@f)
    if z<=0: raise ValueError("point behind camera")
    return np.array([v@r/z,v@u/z])


def six_conic_points(z=1.25,radius=.12):
    t=2*np.pi*np.arange(6)/6
    return np.column_stack((radius*np.cos(t),radius*np.sin(t),np.full(6,z)))


def line(p,q):
    return np.cross([p[0],p[1],1.],[q[0],q[1],1.])


def pascal_residual(points):
    p=np.asarray(points,float)
    pairs=[((0,1),(3,4)),((1,2),(4,5)),((2,3),(5,0))]
    intersections=[]
    for e1,e2 in pairs:
        h=np.cross(line(p[e1[0]],p[e1[1]]),line(p[e2[0]],p[e2[1]]))
        if abs(h[2])>1e-14: h=h/h[2]
        else: h=h/max(np.linalg.norm(h),1e-15)
        intersections.append(h)
    H=np.asarray(intersections)
    return float(abs(np.linalg.det(H))/max(np.prod(np.linalg.norm(H,axis=1)),1e-15))


def radial_zernike(n,m,r):
    m=abs(m)
    if (n-m)%2: return np.zeros_like(r)
    out=np.zeros_like(r)
    for k in range((n-m)//2+1):
        c=(-1)**k*math.factorial(n-k)/(math.factorial(k)*math.factorial((n+m)//2-k)*math.factorial((n-m)//2-k))
        out+=c*r**(n-2*k)
    return out


def zernike(n,m,r,t):
    R=radial_zernike(n,m,r)
    if m==0: return math.sqrt(n+1)*R
    return math.sqrt(2*(n+1))*R*(np.cos(m*t) if m>0 else np.sin(abs(m)*t))


def pupil_psf(coeffs,grid=128,crop=17):
    axis=np.linspace(-1,1,grid,endpoint=False)
    xx,yy=np.meshgrid(axis,axis); r=np.hypot(xx,yy); t=np.arctan2(yy,xx)
    mask=r<=1; W=np.zeros_like(r)
    for (n,m),a in coeffs.items(): W+=float(a)*zernike(int(n),int(m),r,t)
    field=np.zeros((grid,grid),complex); field[mask]=np.exp(2j*np.pi*W[mask])
    intensity=np.abs(np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(field))))**2
    intensity/=intensity.sum()
    c=grid//2; h=crop//2
    kernel=intensity[c-h:c+h+1,c-h:c+h+1].copy()
    kernel/=kernel.sum()
    return kernel


def render_points(points2d,kernel,size=256,margin=35):
    p=np.asarray(points2d,float)
    lo=p.min(axis=0); hi=p.max(axis=0); span=np.maximum(hi-lo,1e-12)
    xy=margin+(p-lo)/span*(size-2*margin-1)
    image=np.zeros((size,size),float)
    for x,y in xy:
        image[int(round(y)),int(round(x))]+=1.0
    # Linear convolution with centered compact PSF, retaining the original image size.
    out=np.zeros_like(image); h=kernel.shape[0]//2
    for ky in range(kernel.shape[0]):
        for kx in range(kernel.shape[1]):
            dy,dx=ky-h,kx-h
            y0=max(0,dy); y1=min(size,size+dy)
            x0=max(0,dx); x1=min(size,size+dx)
            out[y0:y1,x0:x1]+=kernel[ky,kx]*image[y0-dy:y1-dy,x0-dx:x1-dx]
    return out,xy


def local_centroids(image,xy,radius=8):
    result=[]
    for x,y in xy:
        cx,cy=int(round(x)),int(round(y))
        patch=image[max(0,cy-radius):cy+radius+1,max(0,cx-radius):cx+radius+1]
        yy,xx=np.mgrid[max(0,cy-radius):cy+radius+1,max(0,cx-radius):cx+radius+1]
        mass=float(patch.sum())
        if mass<=0: result.append([float(cx),float(cy)])
        else: result.append([float((patch*xx).sum()/mass),float((patch*yy).sum()/mass)])
    return np.asarray(result)


def run():
    halfbase=.032; fixation=np.array([0.,0.,1.])
    eyes={"L":np.array([-halfbase,0.,0.]),"R":np.array([halfbase,0.,0.])}
    scene=six_conic_points()
    coeffs={
      "ideal":{},
      "left_aberrated":{(2,0):.08,(3,1):.035,(2,2):.02},
      "right_aberrated":{(2,0):.05,(3,1):-.025,(2,-2):.03}
    }
    out={}
    for eye,C in eyes.items():
        ideal=np.asarray([project(X,C,fixation) for X in scene])
        base_res=pascal_residual(ideal)
        for label,ab in coeffs.items():
            kernel=pupil_psf(ab)
            image,xy=render_points(ideal,kernel)
            cent=local_centroids(image,xy)
            displacement=float(np.sqrt(np.mean(np.sum((cent-xy)**2,axis=1))))
            out[f"{eye}_{label}"]={
              "psf_kernel_mass":float(kernel.sum()),
              "rms_centroid_displacement_pixels":displacement,
              "pascal_residual_from_local_centroids":pascal_residual(cent),
              "ideal_projective_pascal_residual":base_res
            }
    return {
      "scope":"synthetic point-image convolution using monochromatic Fraunhofer Zernike PSFs",
      "zernike_coefficients_in_waves":True,
      "results":out,
      "interpretation":"Centroid-based image localization proxy only; not a validated retinal correspondence or physiological Pascal computation.",
      "limitations":[
       "Six isolated point markers sample a conic; this is not a continuous contour reconstruction.",
       "Local centroid depends on crop radius and image sampling.",
       "Monochromatic scalar circular-pupil approximation; no chromatic or ocular-media model.",
       "A projective Pascal invariant applies to ideal point correspondences, not arbitrary blurred intensity contours.",
       "No Panum calibration, retinal sampling, or cortical matching."
      ]
    }


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
