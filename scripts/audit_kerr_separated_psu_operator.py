"""Kerr separated scalar operator: sign and limit audit.

This module supplies the Boyer-Lindquist separated radial potential for a
massive scalar mode exp(-i omega t + i m phi) on Kerr. It deliberately does
not identify the Kerr ring singularity with a smooth PSU/Anti-Twin throat.
Units G=c=1.
"""
from __future__ import annotations
import numpy as np

def delta(r, mass, spin):
    r=np.asarray(r,dtype=float)
    if mass<=0 or abs(spin)>mass:
        raise ValueError("Kerr parameters require M>0 and |a|<=M")
    return r*r-2.0*mass*r+spin*spin

def radial_potential(r, mass, spin, omega, azimuthal_m, separation_lambda,
                     scalar_mass=0.0):
    """V_K = K^2/Delta - a^2 omega^2 + 2 a m omega
       - mu_s^2 r^2 - lambda, K=(r^2+a^2)omega-a*m.
       Radial equation: d_r(Delta d_r R) + V_K R = 0.
    """
    r=np.asarray(r,dtype=float)
    d=delta(r,mass,spin)
    if np.any(np.isclose(d,0.0,atol=1e-14,rtol=0.0)):
        raise ValueError("radial potential singular at a Kerr horizon Delta=0")
    k=(r*r+spin*spin)*omega-spin*azimuthal_m
    return (k*k/d - spin*spin*omega*omega
            +2.0*spin*azimuthal_m*omega
            -scalar_mass*scalar_mass*r*r-separation_lambda)

def radial_flux_coefficient(r,mass,spin):
    """Principal radial coefficient Delta in d_r(Delta d_r R)."""
    return delta(r,mass,spin)

def audit():
    M=1.0
    radii=np.array([3.0,4.0,5.0,7.0])
    # Schwarzschild limit: a=0, m=0, omega=0 -> V=-mu_s^2 r^2-lambda.
    v0=radial_potential(radii,M,0.0,0.0,0,2.0,0.3)
    expected=-(0.3**2*radii**2+2.0)
    # Kerr reversal symmetry: (a,m)->(-a,-m) leaves separated potential.
    vplus=radial_potential(radii,M,0.4,0.17,2,3.2,0.1)
    vminus=radial_potential(radii,M,-0.4,0.17,-2,3.2,0.1)
    # Static axisymmetric m=0 mode has no explicit spin in V, though Delta
    # still depends on a: verify only the potential's algebraic terms.
    va=radial_potential(radii,M,0.4,0.0,0,2.0,0.0)
    expected_static=np.zeros_like(radii)-2.0
    return {
      "status":"EXACT_FORMULA_NUMERICAL_IDENTITY_AUDIT",
      "units":"G=c=1",
      "radial_equation":"d_r(Delta d_r R)+V_K R=0",
      "Delta":"r^2-2Mr+a^2",
      "K":"(r^2+a^2)*omega-a*m",
      "V_K":"K^2/Delta-a^2*omega^2+2*a*m*omega-mu_s^2*r^2-lambda",
      "checks":{
        "Schwarzschild_limit_residual":float(np.max(np.abs(v0-expected))),
        "spin_reversal_residual":float(np.max(np.abs(vplus-vminus))),
        "static_m0_potential_residual":float(np.max(np.abs(va-expected_static))),
      },
      "horizons":{
        "r_plus":"M+sqrt(M^2-a^2)",
        "r_minus":"M-sqrt(M^2-a^2)",
        "extremal":"|a|=M; Delta has a double root"
      },
      "limitations":[
        "Kerr is stationary and axisymmetric, not spherically symmetric.",
        "The separated radial potential alone is not the full Green operator; angular spheroidal eigenvalues and boundary conditions are required.",
        "The standard Kerr maximal extension has a ring singularity at Sigma=r^2+a^2*cos(theta)^2=0; it is not a regular traversable PSU/Anti-Twin throat.",
        "No 64-site Q6 projection is asserted until a coordinate/representation map and throat matching conditions are supplied."
      ]
    }

if __name__=="__main__":
    import json
    print(json.dumps(audit(),indent=2))
