#!/usr/bin/env python3
"""Controlled binocular projection of concentric shells and angular spectra.
Synthetic pinhole model only; no physiological claim. Requires NumPy and SciPy.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scipy.special import jv

E_L=np.array([-.5,0.,0.]); E_R=np.array([.5,0.,0.]); F=np.array([0.,0.,4.])
RADIAL_INDICES=list(range(1,14)); SCALE=.1; CONE_DEG=25.
N_DIR=2048; M_MAX=8; K_GRID=np.linspace(0.0,60.0,61)
FIB={1,2,3,5,8,13}

def unit(x):
    return x/np.linalg.norm(x)

def camera_basis(E):
    forward=unit(F-E); world_up=np.array([0.,1.,0.])
    right=unit(np.cross(forward,world_up)); up=unit(np.cross(right,forward))
    return forward,right,up

def project(P,E):
    forward,right,up=camera_basis(E)
    v=P-E; depth=v@forward
    if np.any(depth<=0): raise ValueError("point behind camera")
    x=(v@right)/depth; y=(v@up)/depth
    # Idealized retinal image is rotated by pi in the image plane.
    return -x,-y

def directions(n=N_DIR,seed=20261215):
    rng=np.random.default_rng(seed)
    cmin=np.cos(np.deg2rad(CONE_DEG))
    cos_t=rng.uniform(cmin,1.,n); phi=rng.uniform(0,2*np.pi,n)
    sin_t=np.sqrt(1-cos_t*cos_t)
    return np.column_stack((sin_t*np.cos(phi),sin_t*np.sin(phi),cos_t))

def harmonics(x,y,mmax=M_MAX):
    theta=np.arctan2(y,x); rho=np.hypot(x,y)
    edges=np.quantile(rho,[0,.25,.5,.75,1.])
    coeff=[]
    for j in range(4):
        mask=(rho>=edges[j]) & ((rho<=edges[j+1]) if j==3 else (rho<edges[j+1]))
        coeff.append([np.mean(np.exp(-1j*m*theta[mask])) if np.any(mask) else 0j
                      for m in range(mmax+1)])
    return np.asarray(coeff),edges

def bessel_harmonics(x,y):
    r=np.hypot(x,y); theta=np.arctan2(y,x)
    out=np.empty((len(K_GRID),M_MAX+1),dtype=complex)
    for ik,kval in enumerate(K_GRID):
        for m in range(M_MAX+1):
            out[ik,m]=np.mean(jv(m,kval*r)*np.exp(-1j*m*theta))
    return out

def main():
    U=directions(); rows=[]; pooled={"F":[],"N":[]}; all_errors=[]
    for k in RADIAL_INDICES:
        rho=SCALE*k; P=F+rho*U
        xl,yl=project(P,E_L); xr,yr=project(P,E_R)
        cl,el=harmonics(xl,yl); cr,er=harmonics(xr,yr)
        cross=cl*np.conjugate(cr)
        bl=bessel_harmonics(xl,yl); br=bessel_harmonics(xr,yr)
        bcross=bl*np.conjugate(br)
        ctest,_=harmonics(-xl,-yl)
        parity=np.array([(-1)**m for m in range(M_MAX+1)])
        parity_err=float(np.max(np.abs(ctest-cl*parity[None,:])))
        energy=float(np.sum(np.abs(bcross[:,1:])**2))
        bessel_peak=float(K_GRID[int(np.argmax(np.sum(np.abs(bcross[:,1:])**2,axis=1)))])
        cls="F" if k in FIB else "N"; pooled[cls].append(energy)
        rows.append({"index":k,"radius":rho,"zeckendorf_class":cls,
          "left_right_bessel_cross_spectral_energy_m1_8":energy,
          "dominant_radial_frequency":bessel_peak,
          "left_right_cross_spectral_phase_m1_8":[float(np.angle(cross[:,m].sum())) for m in range(1,9)],
          "left_annular_edges":el.tolist(),"right_annular_edges":er.tolist(),
          "retinal_pi_parity_max_error":parity_err,"front_facing_all_points":True})
        all_errors.append(parity_err)
    means={c:float(np.mean(v)) for c,v in pooled.items()}
    result={"metadata":{"model":"ideal calibrated pinhole stereo; F=(0,0,4), eyes at (+/-0.5,0,0)",
      "shell_radii":"rho=0.1*k, k=1..13, centered at fixation F","directions":N_DIR,
      "angular_distribution":"uniform solid angle in 25-degree forward spherical cap; same directions on every shell",
      "seed":20261215,"max_angular_order":M_MAX,"bessel_radial_frequency_grid":[float(x) for x in K_GRID],
      "Fibonacci_indices":sorted(FIB),"non_Fibonacci_indices":[k for k in RADIAL_INDICES if k not in FIB],
      "warning":"synthetic pinhole geometry; no PSF, aberrations, retina sampling, neural processing, or measured data"},
      "shells":rows,"group_summary":{"mean_bessel_cross_spectral_energy_F":means["F"],
        "mean_radius_F":float(np.mean([.1*k for k in RADIAL_INDICES if k in FIB])),
        "mean_bessel_cross_spectral_energy_N":means["N"],
        "mean_radius_N":float(np.mean([.1*k for k in RADIAL_INDICES if k not in FIB])),
        "ratio_F_over_N":means["F"]/means["N"] if means["N"] else None,
        "F_values":pooled["F"],"N_values":pooled["N"]},
      "inversion_parity":{"max_error":max(all_errors),"passed":max(all_errors)<1e-10,
        "identity":"c_m(r) -> (-1)^m c_m(r) under a 180-degree image-plane rotation"},
      "verdict":{"shell_projection":"NUMERIC controlled synthetic geometry",
        "Fibonacci_spectral_preference":"NOT ESTABLISHED; group means confounded by unequal radius distributions",
        "physiological_validation":"OPEN","canonical_Q6_quantizer":"OPEN"}}
    out=Path(__file__).resolve().parents[1]/"audits"/"Q6_RADIAL_SHELL_SPECTRAL_AUDIT.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))

if __name__=="__main__":
    main()
