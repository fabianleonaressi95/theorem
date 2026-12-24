#!/usr/bin/env python3
"""Deterministic audit of ideal retinal inversion and binocular cross-spectrum.
Synthetic mathematics only; not a physiological eye model. Requires NumPy.
"""
from __future__ import annotations
import json, math
from pathlib import Path
import numpy as np
N_THETA, N_RADII, M_MAX = 2048, 96, 12
DELTA, TOL = 0.037, 1e-10

def angular_coefficients(image):
    return np.fft.fft(image, axis=-1) / image.shape[-1]

def zernike_radial(n, m, r):
    m = abs(m)
    if n < m or (n-m) % 2: raise ValueError("inadmissible Zernike indices")
    out = np.zeros_like(r, dtype=float)
    for s in range((n-m)//2 + 1):
        num = (-1)**s * math.factorial(n-s)
        den = math.factorial(s)*math.factorial((n+m)//2-s)*math.factorial((n-m)//2-s)
        out += num/den*r**(n-2*s)
    return out

def zernike_parity_audit():
    r=np.linspace(0,1,101); theta=np.linspace(0,2*np.pi,512,endpoint=False)
    rr,tt=np.meshgrid(r,theta,indexing="ij"); rows=[]; maximum=0.0
    for n in range(7):
        for m in range(-n,n+1,2):
            z=zernike_radial(n,m,rr)*np.exp(1j*m*tt)
            zr=zernike_radial(n,m,rr)*np.exp(1j*m*(tt+np.pi))
            err=float(np.max(np.abs(zr-((-1)**m)*z))); maximum=max(maximum,err)
            rows.append({"n":n,"m":m,"parity_factor":int((-1)**m),"max_abs_error":err})
    return {"modes_tested":len(rows),"max_abs_error":maximum,
            "all_within_tolerance":maximum<TOL,"modes":rows}

def synthetic_ring_image(theta,radii,angular_shift=0.0):
    rr=radii[:,None]; tt=theta[None,:]-angular_shift
    image=np.broadcast_to(1+.35*np.exp(-((rr-.28)/.09)**2),
                          (len(radii),len(theta))).copy()
    modes=[(1,.18,.20,.25,.22),(2,.14,-.35,.48,.18),(3,.11,.55,.66,.16),
           (4,.08,.10,.80,.12),(5,.06,-.25,.38,.10),(8,.04,.45,.58,.14)]
    for m,amp,phase,r0,width in modes:
        image+=amp*np.exp(-((rr-r0)/width)**2)*np.cos(m*tt+phase)
    return image

def main():
    theta=2*np.pi*np.arange(N_THETA)/N_THETA; radii=np.linspace(.02,1,N_RADII)
    left=synthetic_ring_image(theta,radii,0); right=synthetic_ring_image(theta,radii,DELTA)
    # A pi rotation on the uniform angular grid is a half-period cyclic shift.
    left_ret=np.roll(left,N_THETA//2,axis=1); right_ret=np.roll(right,N_THETA//2,axis=1)
    cl,cr=angular_coefficients(left),angular_coefficients(right)
    clr,crr=angular_coefficients(left_ret),angular_coefficients(right_ret)
    parity=np.array([(-1)**m for m in range(M_MAX+1)])
    e_l=float(np.max(np.abs(clr[:,:M_MAX+1]-cl[:,:M_MAX+1]*parity)))
    e_r=float(np.max(np.abs(crr[:,:M_MAX+1]-cr[:,:M_MAX+1]*parity)))
    cross=cl[:,:M_MAX+1]*np.conjugate(cr[:,:M_MAX+1])
    cross_both=clr[:,:M_MAX+1]*np.conjugate(crr[:,:M_MAX+1])
    cross_one=clr[:,:M_MAX+1]*np.conjugate(cr[:,:M_MAX+1])
    e_both=float(np.max(np.abs(cross_both-cross)))
    e_one=float(np.max(np.abs(cross_one-cross*parity[None,:])))
    phases=[]
    for m in range(1,M_MAX+1):
        strength=np.abs(cross[:,m]); idx=int(np.argmax(strength))
        if strength[idx]>1e-12:
            observed=float(np.angle(cross[idx,m])); expected=float(np.angle(np.exp(1j*m*DELTA)))
            err=float(np.angle(np.exp(1j*(observed-expected))))
            phases.append({"m":m,"radius":float(radii[idx]),"observed_phase_rad":observed,
                           "expected_phase_rad":expected,"wrapped_error_rad":err})
    energy=np.sum(np.abs(cl[:,:M_MAX+1])**2,axis=1); zernike=zernike_parity_audit()
    result={
      "metadata":{"classification":"NUMERIC synthetic audit + EXACT algebraic parity",
        "angular_samples":N_THETA,"radial_samples":N_RADII,"maximum_angular_order_reported":M_MAX,
        "controlled_interocular_shift_rad":DELTA,"synthetic_modes":[1,2,3,4,5,8],
        "retinal_inversion_convention":"I_ret(r,theta)=I_obj(r,theta+pi)",
        "warning":"not physiological; no retinal sampling, measured data, or neural processing"},
      "retinal_inversion":{"left_max_coefficient_error":e_l,"right_max_coefficient_error":e_r,
        "law":"c_ret,m(r)=(-1)^m c_obj,m(r)","passed":max(e_l,e_r)<TOL},
      "binocular_cross_spectrum":{"both_eyes_inverted_max_error":e_both,
        "one_eye_only_inverted_max_error_vs_parity_law":e_one,
        "both_eye_inversion_invariant":e_both<TOL,"one_eye_only_parity_law_passed":e_one<TOL,
        "interpretation":"common inversion cancels in S_LR; one-channel inversion multiplies it by (-1)^m"},
      "controlled_phase":{"expected_relation":"arg(S_LR,m)=m*DELTA modulo 2pi","modes":phases,
        "max_abs_wrapped_error_rad":max(abs(x["wrapped_error_rad"]) for x in phases)},
      "radial_angular_separation":{"radial_coordinate":"r kept separate from angular order m",
        "energy_profile":[{"radius":float(radii[i]),"angular_mode_energy":float(energy[i])}
                          for i in range(0,N_RADII,8)],
        "interpretation":"synthetic descriptor; no evidence for Fibonacci scaling"},
      "zernike_parity":zernike,
      "verdict":{"ideal_inversion_parity":"EXACT identity; NUMERIC implementation check",
        "common_binocular_inversion":"EXACT cancellation with matched coordinates",
        "single_channel_inversion":"EXACT (-1)^m factor","controlled_phase_recovery":"NUMERIC synthetic check",
        "physiological_calibration":"OPEN","Fibonacci_or_Zeckendorf_spectral_preference":"OPEN; not assumed"}}
    out=Path(__file__).resolve().parents[1]/"audits"/"Q6_RETINAL_SPECTRAL_AUDIT.json"
    out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2)); return result

if __name__=="__main__": main()
