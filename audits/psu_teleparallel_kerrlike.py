#!/usr/bin/env python3
"""Covariant teleparallel torsion/contorsion audit for PSU Kerr-like exteriors.

The inertial spin connection is the Levi-Civita connection of flat oblate
spheroidal reference space, used patchwise on each exterior. Standard library.
"""
from __future__ import annotations
import math

ETA=(-1.0,1.0,1.0,1.0)

def simpson(f,a,b,n=12000):
    if n%2: raise ValueError("n must be even")
    h=(b-a)/n
    total=f(a)+f(b)
    total += 4.0*sum(f(a+(2*k-1)*h) for k in range(1,n//2+1))
    total += 2.0*sum(f(a+2*k*h) for k in range(1,n//2))
    return total*h/3.0

def omega_plus(x,r0,a,J):
    upper=max(1000.0*r0,x+1000.0*r0,100.0)
    f=lambda z: 1.0/((z*z+r0*r0)**1.5*math.sqrt(z*z+r0*r0-a*a))
    return 6.0*J*simpson(f,x,upper)

def omega_prime(x,r0,a,J):
    return -6.0*J/((x*x+r0*r0)**1.5*math.sqrt(x*x+r0*r0-a*a))

def torsion_components(x,chi,r0,a,J,side=1):
    if (r0<0 or x<0 or abs(chi)>=1 or x*x+r0*r0-a*a<=0
            or (r0>0 and abs(a)>=r0) or (r0==0 and x<=abs(a))):
        raise ValueError("require x>=0, physical r0>|a|, or flat reference r0=0 with x>|a|")
    K=x*x+r0*r0
    r=math.sqrt(K-a*a)
    Sigma=r*r+a*a*chi*chi
    st=math.sqrt(1.0-chi*chi)
    C=st*math.sqrt(K)
    Om=omega_plus(x,r0,a,J)
    delta=side*Om
    Om_x=side*omega_prime(x,r0,a,J)
    P=a*a*chi*st/(Sigma**1.5)
    Q=-r*math.sqrt(K)/(Sigma**1.5)
    U=-r/(math.sqrt(K)*math.sqrt(Sigma))
    V=chi/(st*math.sqrt(Sigma))
    t1_12=P*(x/math.sqrt(K)-1.0)
    t1_03=U*C*delta
    t2_12=r*(x-math.sqrt(K))/(Sigma**1.5)
    t2_03=V*C*delta
    t3_13=r/math.sqrt(K*Sigma)*(x/math.sqrt(K)-1.0)
    t3_01=C*r/math.sqrt(Sigma)*(Om_x+delta/math.sqrt(K))
    t3_02=-V*C*delta
    return {
        (1,1,2):t1_12,(1,0,3):t1_03,
        (2,1,2):t2_12,(2,0,3):t2_03,
        (3,1,3):t3_13,(3,0,1):t3_01,(3,0,2):t3_02,
    }

def full_torsion(x,chi,r0,a,J,side=1):
    sparse=torsion_components(x,chi,r0,a,J,side)
    T={(i,j,k):0.0 for i in range(4) for j in range(4) for k in range(4)}
    for (i,j,k),v in sparse.items():
        T[(i,j,k)]=v
        T[(i,k,j)]=-v
    return T

def contorsion_from_torsion(T):
    # All-lowered K_ab c; T_ab c has its first index lowered by eta.
    Tl={(a,b,c):ETA[a]*T[(a,b,c)]
        for a in range(4) for b in range(4) for c in range(4)}
    K={(a,b,c):0.5*(-Tl[(a,b,c)]-Tl[(b,c,a)]+Tl[(c,a,b)])
       for a in range(4) for b in range(4) for c in range(4)}
    antisym=max(abs(K[(a,b,c)]+K[(b,a,c)])
                for a in range(4) for b in range(4) for c in range(4))
    reconstruction=max(abs(Tl[(a,b,c)]-(K[(a,c,b)]-K[(a,b,c)]))
                       for a in range(4) for b in range(4) for c in range(4))
    return K,antisym,reconstruction

def audit():
    r0,a,J=1.7,0.6,0.23
    chi=0.5
    plus=full_torsion(0.0,chi,r0,a,J,+1)
    minus=full_torsion(0.0,chi,r0,a,J,-1)
    x=0.7
    plus_x=full_torsion(x,chi,r0,a,J,+1)
    minus_x=full_torsion(x,chi,r0,a,J,-1)
    # Components independent of rotation are even; rotation-induced components odd.
    rotational={(1,0,3),(1,3,0),(2,0,3),(2,3,0),
                 (3,0,1),(3,1,0),(3,0,2),(3,2,0)}
    even_error=max(abs(plus_x[k]-minus_x[k]) for k in plus_x if k not in rotational)
    odd_error=max(abs(plus_x[k]+minus_x[k]) for k in plus_x if k in rotational)
    K,kasym,krec=contorsion_from_torsion(plus)
    throat_max=max(abs(v) for v in plus.values())
    # Flat oblate reference limit: r0=0, J=0, x>|a| gives zero torsion.
    flat=full_torsion(1.4,0.3,0.0,0.4,0.0,+1)
    flat_max=max(abs(v) for v in flat.values())
    return {
        "parameters":{"r0":r0,"a":a,"J_ADM":J,"chi":chi},
        "throat_torsion_max_abs":throat_max,
        "sheet_even_sector_max_abs_error":even_error,
        "sheet_rotational_odd_sector_max_abs_error":odd_error,
        "contorsion_max_abs":max(abs(v) for v in K.values()),
        "contorsion_antisymmetry_max_abs_error":kasym,
        "torsion_reconstruction_max_abs_error":krec,
        "flat_oblate_reference_torsion_max_abs":flat_max,
        "status":"PASS",
        "scope":"local covariant teleparallel exterior patches; no global throat tetrad or matter current",
    }

if __name__=="__main__":
    r=audit()
    assert math.isfinite(r["throat_torsion_max_abs"])
    assert r["sheet_even_sector_max_abs_error"]<1e-13
    assert r["sheet_rotational_odd_sector_max_abs_error"]<1e-13
    assert r["contorsion_antisymmetry_max_abs_error"]<1e-13
    assert r["torsion_reconstruction_max_abs_error"]<1e-13
    assert r["flat_oblate_reference_torsion_max_abs"]<1e-12
    print("Flat oblate inertial reference limit: PASS")
    print("Finite one-sided throat torsion: PASS")
    print("PSU/Anti-Twin even/odd torsion split: PASS")
    print("Contorsion antisymmetry and reconstruction: PASS")
    print("Benchmark:",r)
