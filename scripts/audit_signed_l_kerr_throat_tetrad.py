"""Regular signed-l throat tetrad and Kerr-inspired scalar rotation coupling.

This is an explicit ansatz, not an exact Kerr solution or a solution of
Einstein's equations. Units G=c=1. The radial coordinate l is signed:
l<0 Anti-Twin, l=0 throat, l>0 PSU.
"""
from __future__ import annotations
import numpy as np

def radius(l, r0):
    if r0<=0: raise ValueError("r0 must be positive")
    return np.sqrt(np.asarray(l,dtype=float)**2+r0**2)

def kerr_delta(r,M,a):
    if M<=0 or abs(a)>M: raise ValueError("require M>0 and |a|<=M")
    return r*r-2*M*r+a*a

def kerr_A(r,theta,M,a):
    d=kerr_delta(r,M,a)
    return (r*r+a*a)**2-a*a*d*np.sin(theta)**2

def frame_dragging(l,theta,M,a,r0):
    """Kerr BL angular velocity 2 M a r/A, evaluated at r(l)."""
    r=radius(l,r0)
    return 2*M*a*r/kerr_A(r,theta,M,a)

def lapse(l,theta,M,a,r0,n0=0.25):
    """Positive phenomenological lapse; n0 is a throat regularizer.

    Not the Kerr lapse. It is declared so the ansatz remains Lorentzian
    through l=0 even when the Kerr Delta would vanish or change sign.
    """
    if n0<=0: raise ValueError("n0 must be strictly positive")
    r=radius(l,r0)
    sig=r*r+a*a*np.cos(theta)**2
    A=kerr_A(r,theta,M,a)
    # Dimensionless, positive, smooth, and bounded away from zero.
    return np.sqrt(n0*n0 + (r*r/(sig))*((r0*r0)/(A**0.5))**2)

def coframe(l,theta,M,a,r0,n0=0.25):
    """Coframe 1-forms as coefficient rows in (dt,dl,dtheta,dphi)."""
    r=radius(l,r0); N=lapse(l,theta,M,a,r0,n0)
    om=frame_dragging(l,theta,M,a,r0)
    return np.array([
      [N,0.0,0.0,0.0],
      [0.0,1.0,0.0,0.0],
      [0.0,0.0,r,0.0],
      [-r*np.sin(theta)*om,0.0,0.0,r*np.sin(theta)]
    ])

def metric(l,theta,M,a,r0,n0=0.25):
    e=coframe(l,theta,M,a,r0,n0)
    eta=np.diag([-1.0,1.0,1.0,1.0])
    return e.T@eta@e

def scalar_rotation_shift(omega,m,l,theta,M,a,r0,n0=0.25):
    """Change in the separated time/azimuthal term from a=0:
       ((omega-m Omega)^2-omega^2)/N^2.
    """
    N=lapse(l,theta,M,a,r0,n0)
    om=frame_dragging(l,theta,M,a,r0)
    return ((omega-m*om)**2-omega**2)/(N*N)

def audit():
    M=1.0; r0=2.0; th=np.pi/2
    ls=np.array([-2.0,-1.0,0.0,1.0,2.0])
    a=0.6; w=0.3; m=2
    op=frame_dragging(ls,th,M,a,r0)
    om=frame_dragging(ls,th,M,-a,r0)
    sp=scalar_rotation_shift(w,m,ls,th,M,a,r0)
    sm=scalar_rotation_shift(w,m,ls,th,M,-a,r0)
    odd=0.5*(sp-sm)
    even=0.5*(sp+sm)
    g0=metric(0.0,th,M,a,r0)
    eig=np.linalg.eigvalsh(g0)
    return {
      "status":"NUMERIC_ANSATZ_AUDIT_PHYSICAL_FIELD_EQUATIONS_OPEN",
      "coordinate_sides":{"Anti_Twin":"l<0","throat":"l=0","PSU":"l>0"},
      "coframe":["e0=N dt","e1=dl","e2=r(l) dtheta","e3=r(l) sin(theta) (dphi-Omega dt)"],
      "r_l":"sqrt(l^2+r0^2)",
      "Omega":"2 M a r / ((r^2+a^2)^2-a^2 Delta sin(theta)^2)",
      "lapse":"N^2=n0^2+(r^2/Sigma)*(r0^2/sqrt(A))^2; phenomenological positive regularizer, not Kerr lapse",
      "metric_signature_eigenvalues_at_throat":eig.tolist(),
      "Omega_profile":op.tolist(),
      "rotation_shift_profile":sp.tolist(),
      "rotation_odd_profile":odd.tolist(),
      "rotation_even_profile":even.tolist(),
      "checks":{
        "Omega_odd_in_spin":float(np.max(np.abs(op+om))),
        "Omega_even_in_l":float(np.max(np.abs(op-op[::-1]))),
        "rotation_odd_reversal":float(np.max(np.abs(odd+0.5*(sm-sp)))),
        "throat_Omega_nonzero":bool(abs(frame_dragging(0,th,M,a,r0))>0),
        "metric_lorentzian_at_throat":bool(np.sum(eig<0)==1 and np.sum(eig>0)==3)
      },
      "interpretation":{
        "odd_term":"-2 omega m Omega/N^2",
        "throat_channel":"nonzero locally for omega*m*a != 0",
        "q6_block_projection":"OPEN: requires a declared map from angular/radial modes to the 64 Q6 states"
      },
      "limitations":[
        "Kerr-inspired regularized throat ansatz, not exact Kerr and not a derived Einstein solution.",
        "The chosen lapse is phenomenological; it must be replaced by a solution of the selected field equations.",
        "The calculation establishes a local rotation-odd scalar coupling, not a nonzero projected P_AT G P_PSU block.",
        "No physical charge-exchange claim follows without field equations and throat matching."
      ]
    }

if __name__=="__main__":
    import json
    print(json.dumps(audit(),indent=2))
