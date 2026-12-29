#!/usr/bin/env python3
"""Continuous conic imaging with field-dependent Zernike PSFs.

Synthetic scalar monochromatic model. Each curve sample is convolved with its
local PSF, then a local intensity centroid estimates six marked contour points.
This is a numerical stress test, not a physiological eye model.
"""
from __future__ import annotations
import json, math
import numpy as np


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


def psf(coeffs,grid=64,crop=13):
    ax=np.linspace(-1,1,grid,endpoint=False); x,y=np.meshgrid(ax,ax)
    r=np.hypot(x,y); th=np.arctan2(y,x); mask=r<=1
    w=np.zeros_like(r)
    for (n,m),a in coeffs.items(): w+=float(a)*zernike(n,m,r,th)
    pupil=np.zeros((grid,grid),complex); pupil[mask]=np.exp(2j*np.pi*w[mask])
    intensity=np.abs(np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(pupil))))**2
    intensity/=intensity.sum()
    c=grid//2; h=crop//2
    k=intensity[c-h:c+h+1,c-h:c+h+1].copy()
    return k/k.sum()


def conic_points(count=1200):
    t=np.linspace(0,2*np.pi,count,endpoint=False)
    # ellipse, a noncircular conic in the image plane
    return np.column_stack((0.34*np.cos(t)+0.04,0.22*np.sin(t)-0.025,t))


def coeffs_at(x,y,mode):
    # field coordinates normalized approximately to [-1,1]
    if mode=="ideal": return {}
    if mode=="constant":
        return {(2,0):0.04,(2,2):0.025,(3,1):0.018}
    # spatially varying defocus/astigmatism/coma; deliberately non-isoplanatic
    return {(2,0):0.035+0.025*x,
            (2,2):0.02+0.018*y,
            (3,1):0.012+0.035*x,
            (3,-1):0.008+0.025*y}


def render_field_dependent(points,size=256,scale=205):
    image=np.zeros((size,size),float)
    cache={}
    coords=[]
    for x,y,_ in points:
        px=(size-1)/2+scale*x; py=(size-1)/2-scale*y
        coords.append((px,py))
        # Quantize field position to 1/32 to bound cache size and runtime.
        qx=round(x*32)/32; qy=round(y*32)/32
        key=(qx,qy)
        if key not in cache: cache[key]=psf(coeffs_at(qx,qy,"varying"))
        k=cache[key]; h=k.shape[0]//2
        cx,cy=int(round(px)),int(round(py))
        for ky in range(k.shape[0]):
            for kx in range(k.shape[1]):
                iy,ix=cy+ky-h,cx+kx-h
                if 0<=iy<size and 0<=ix<size: image[iy,ix]+=k[ky,kx]
    return image,np.asarray(coords),len(cache)


def render_isoplanatic(points,mode,size=256,scale=205):
    image=np.zeros((size,size),float)
    coords=np.column_stack(((size-1)/2+scale*points[:,0],
                            (size-1)/2-scale*points[:,1]))
    k=psf(coeffs_at(0,0,mode)); h=k.shape[0]//2
    for px,py in coords:
        cx,cy=int(round(px)),int(round(py))
        for ky in range(k.shape[0]):
            for kx in range(k.shape[1]):
                iy,ix=cy+ky-h,cx+kx-h
                if 0<=iy<size and 0<=ix<size: image[iy,ix]+=k[ky,kx]
    return image,coords


def centroid_near(image,center,radius=5):
    x,y=center; cx,cy=int(round(x)),int(round(y))
    y0,y1=max(0,cy-radius),min(image.shape[0],cy+radius+1)
    x0,x1=max(0,cx-radius),min(image.shape[1],cx+radius+1)
    patch=image[y0:y1,x0:x1]
    yy,xx=np.mgrid[y0:y1,x0:x1]
    mass=float(patch.sum())
    if mass<=0: return np.array([x,y])
    return np.array([(patch*xx).sum()/mass,(patch*yy).sum()/mass])


def pascal_residual_xy(p):
    def line(a,b): return np.cross([a[0],a[1],1.],[b[0],b[1],1.])
    # Pascal hexagon pairing: (12,45), (23,56), (34,61)
    h=[]
    for a,b,c,d in ((0,1,3,4),(1,2,4,5),(2,3,5,0)):
        q=np.cross(line(p[a],p[b]),line(p[c],p[d]))
        if abs(q[2])>1e-14: q=q/q[2]
        else: q=q/max(np.linalg.norm(q),1e-15)
        h.append(q)
    h=np.asarray(h)
    return float(abs(np.linalg.det(h))/max(np.prod(np.linalg.norm(h,axis=1)),1e-15))


def conic_fit_residual(p):
    x,y=p[:,0],p[:,1]
    A=np.column_stack((x*x,x*y,y*y,x,y,np.ones_like(x)))
    _,s,_=np.linalg.svd(A,full_matrices=False)
    return float(s[-1]/max(s[0],1e-15))


def run():
    curve=conic_points()
    ideal_xy=np.column_stack(((255)/2+205*curve[:,0],(255)/2-205*curve[:,1]))
    # Six projectively ordered points, deliberately away from axis extrema.
    ids=np.array([17,181,367,559,773,1019])
    truth=ideal_xy[ids]
    results={}
    for mode in ("ideal","constant"):
        image,coords=render_isoplanatic(curve,mode)
        recovered_all=np.asarray([centroid_near(image,coords[j],radius=3) for j in range(len(coords))])
        recovered=recovered_all[ids]
        results[mode]={
          "landmark_rms_error_px":float(np.sqrt(np.mean(np.sum((recovered-truth)**2,axis=1)))),
          "pascal_residual":pascal_residual_xy(recovered),
          "conic_fit_residual_all_contour_samples":conic_fit_residual(recovered_all)
        }
    image,coords,ncache=render_field_dependent(curve)
    recovered_all=np.asarray([centroid_near(image,coords[j],radius=3) for j in range(len(coords))])
    recovered=recovered_all[ids]
    results["field_varying"]={
      "landmark_rms_error_px":float(np.sqrt(np.mean(np.sum((recovered-truth)**2,axis=1)))),
      "pascal_residual":pascal_residual_xy(recovered),
      "conic_fit_residual_all_contour_samples":conic_fit_residual(recovered_all),
      "field_psf_cache_entries":ncache
    }
    return {
      "scope":"continuous sampled ellipse with spatially varying monochromatic Zernike PSFs",
      "landmarks_curve_sample_indices":ids.tolist(),
      "results":results,
      "interpretation":"Centroid detector on a blurred sampled contour; Pascal residual is detector- and sampling-dependent.",
      "limitations":[
       "The curve is a dense sampled ellipse, not a physical retinal image.",
       "Local PSFs are scalar Fraunhofer approximations with a circular pupil.",
       "Field variation is prescribed synthetically, not inferred from ocular measurements.",
       "Centroid windows can mix neighboring contour segments and are not a validated contour detector.",
       "Pascal's theorem applies to exact points on an exact conic; residuals here quantify numerical reconstruction error."
      ]
    }


if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
