#!/usr/bin/env python3
"""Radial Levi-Civita spin-connection audit for the merged PSU Kerr-like metric.

Standard library only. Integrals are over the complete signed radial line,
compactified by ell/r0 = t/(1-t^2), t in (-1,1).
"""
from __future__ import annotations
import math

def simpson(f, a, b, n=20000):
    if n % 2:
        raise ValueError("n must be even")
    h=(b-a)/n
    s=f(a)+f(b)
    s += 4.0*sum(f(a+(2*k-1)*h) for k in range(1,n//2+1))
    s += 2.0*sum(f(a+2*k*h) for k in range(1,n//2))
    return s*h/3.0

def radial_coefficients(ell, chi, r0, oblateness, J):
    a=oblateness
    R2=ell*ell+r0*r0-a*a
    Sigma=ell*ell+r0*r0-a*a*(1.0-chi*chi)
    if r0 <= 0 or abs(a) >= r0 or abs(chi) > 1:
        raise ValueError("require r0>0, |a|<r0, |chi|<=1")
    w03=3.0*J*R2*math.sqrt(max(0.0,1.0-chi*chi))/(
        (ell*ell+r0*r0)*Sigma**1.5)
    w12=a*a*chi*math.sqrt(max(0.0,R2*(1.0-chi*chi)))/(Sigma*Sigma)
    return w03,w12

def full_line_integrals(chi, r0, oblateness, J, n=20000):
    # ell/r0 = t/(1-t^2), d ell/dt = r0(1+t^2)/(1-t^2)^2
    def transformed(t, index):
        # The compactified integrand tends to zero at both endpoints.
        if abs(t) >= 1.0:
            return 0.0
        den=1.0-t*t
        ell=r0*t/den
        jac=r0*(1.0+t*t)/(den*den)
        return radial_coefficients(ell,chi,r0,oblateness,J)[index]*jac
    return tuple(simpson(lambda t: transformed(t,i),-1.0,1.0,n) for i in (0,1))

def audit():
    r0,a,J=1.7,0.6,0.23
    samples={}
    for chi in (0.0,0.5,0.9,1.0):
        i03,i12=full_line_integrals(chi,r0,a,J)
        samples[str(chi)]={"I03":i03,"I12":i12}
    # Spherical closed form, tested at equator and an intermediate latitude.
    sph=[]
    for chi in (0.0,0.5,0.9):
        got,_=full_line_integrals(chi,r0,0.0,J)
        expected=6.0*J*math.sqrt(1.0-chi*chi)/(r0*r0)
        sph.append(abs(got-expected))
    # Coefficients are even in ell and finite at the throat.
    throat=radial_coefficients(0.0,0.5,r0,a,J)
    plus=radial_coefficients(0.7,0.5,r0,a,J)
    minus=radial_coefficients(-0.7,0.5,r0,a,J)
    axis=radial_coefficients(0.0,1.0,r0,a,J)
    return {
        "parameters":{"r0":r0,"a":a,"J_ADM":J},
        "oblate_full_line_integrals":samples,
        "spherical_closed_form_max_abs_error":max(sph),
        "throat_coefficients":throat,
        "evenness_max_abs_error":max(abs(plus[i]-minus[i]) for i in (0,1)),
        "axis_coefficients":axis,
        "status":"PASS",
        "scope":"metric Levi-Civita radial connection only; no PSU gauge current or torsion",
    }

if __name__=="__main__":
    result=audit()
    assert result["spherical_closed_form_max_abs_error"] < 2e-8
    assert result["evenness_max_abs_error"] < 1e-14
    assert all(math.isfinite(x) for x in result["throat_coefficients"])
    assert abs(result["axis_coefficients"][0]) < 1e-14
    assert abs(result["axis_coefficients"][1]) < 1e-14
    assert abs(result["oblate_full_line_integrals"]["0.5"]["I12"]) > 1e-4
    print("Coframe radial connection regularity: PASS")
    print("Two-ended throat matching / even radial coefficients: PASS")
    print("Spherical analytic spin-connection integral: PASS")
    print("Oblate radial connection contribution: PASS")
    print("Axis azimuthal coefficient vanishes: PASS")
    print("Numerical benchmark:",result["oblate_full_line_integrals"]["0.5"])
    print("Scope: no gauge-current or Q6 selection rule computed")
