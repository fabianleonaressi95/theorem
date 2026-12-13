"""Separate geometric and operator quantization models for spheres."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from math import sqrt
from typing import Literal

Q = Fraction

def _spin(value):
    j = Fraction(value)
    if j < 0 or (2*j).denominator != 1:
        raise ValueError("spin must be a nonnegative integer or half-integer")
    return j

@dataclass(frozen=True)
class GeometricQuantum:
    radial_index: int
    radial_length: Fraction
    spin: Fraction
    def __post_init__(self):
        if not isinstance(self.radial_index, int) or self.radial_index < 0:
            raise ValueError("radial_index must be a nonnegative integer")
        if Fraction(self.radial_length) <= 0:
            raise ValueError("radial_length must be positive")
        object.__setattr__(self, "radial_length", Fraction(self.radial_length))
        object.__setattr__(self, "spin", _spin(self.spin))
    @property
    def radius(self): return self.radial_index*self.radial_length
    @property
    def area_over_pi(self): return 4*self.radius**2
    @property
    def area_spectrum_radicand(self): return self.spin*(self.spin+1)
    @property
    def magnetic_labels(self):
        return tuple(-self.spin+k for k in range(int(2*self.spin)+1))

def radial_shell(index, length_unit):
    if not isinstance(index,int) or index < 0: raise ValueError("invalid shell index")
    unit=Fraction(length_unit)
    if unit <= 0: raise ValueError("length unit must be positive")
    return index*unit

def lqg_area_spectrum(spin, gamma, planck_length):
    j=_spin(spin); gamma=Fraction(gamma); lp=Fraction(planck_length)
    if gamma <= 0 or lp <= 0: raise ValueError("gamma and Planck length must be positive")
    return 8*gamma*lp**2, j*(j+1)

def spin_magnetic_spectrum(spin):
    j=_spin(spin)
    return tuple(-j+k for k in range(int(2*j)+1))

@dataclass(frozen=True)
class FuzzySphere:
    spin: Fraction
    radius: float
    dimension: int
    x: tuple
    y: tuple
    z: tuple
    classification: Literal["fuzzy_sphere","degenerate_point"]

def _zeros(n): return [[0j for _ in range(n)] for _ in range(n)]

def fuzzy_sphere(spin, radius=1.0):
    j=_spin(spin)
    if radius < 0: raise ValueError("radius must be nonnegative")
    n=int(2*j)+1
    if j == 0 or radius == 0:
        zero=tuple(tuple(0j for _ in range(n)) for _ in range(n))
        return FuzzySphere(j,float(radius),n,zero,zero,zero,"degenerate_point")
    mvals=[-float(j)+k for k in range(n)]
    jp=_zeros(n)
    for col,m in enumerate(mvals):
        if col+1<n: jp[col+1][col]=sqrt((float(j)-m)*(float(j)+m+1))
    jm=[[jp[jj][ii].conjugate() for jj in range(n)] for ii in range(n)]
    scale=float(radius)/sqrt(float(j*(j+1)))
    xx,yy,zz=_zeros(n),_zeros(n),_zeros(n)
    for i in range(n):
        for k in range(n):
            xx[i][k]=scale*(jp[i][k]+jm[i][k])/2
            yy[i][k]=scale*(jp[i][k]-jm[i][k])/(2*1j)
            zz[i][k]=scale*(mvals[i] if i==k else 0)
    return FuzzySphere(j,float(radius),n,tuple(map(tuple,xx)),
                       tuple(map(tuple,yy)),tuple(map(tuple,zz)),"fuzzy_sphere")

def _mul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))
def _comm(a,b):
    ab,ba=_mul(a,b),_mul(b,a)
    return tuple(tuple(ab[i][j]-ba[i][j] for j in range(len(ab)))
                 for i in range(len(ab)))

def fuzzy_sphere_audit(model,tolerance=1e-10):
    if model.classification=="degenerate_point":
        return {"status":"DEGENERATE_POINT","dimension":model.dimension}
    x,y,z=model.x,model.y,model.z; n=model.dimension
    xx,yy,zz=(_mul(a,a) for a in (x,y,z))
    cas=max(abs(xx[i][k]+yy[i][k]+zz[i][k]-
                (model.radius**2 if i==k else 0)) for i in range(n) for k in range(n))
    lam=model.radius/sqrt(float(model.spin*(model.spin+1)))
    comm=_comm(x,y)
    ce=max(abs(comm[i][k]-1j*lam*z[i][k]) for i in range(n) for k in range(n))
    he=max(abs(a[i][k]-a[k][i].conjugate()) for a in (x,y,z)
           for i in range(n) for k in range(n))
    return {"status":"NUMERIC_PASS" if max(cas,ce,he)<=tolerance else "NUMERIC_FAIL",
            "casimir_error":cas,"commutator_error":ce,"hermitian_error":he,
            "tolerance":tolerance}

def fuzzy_laplacian_spectrum(spin):
    j=_spin(spin)
    return tuple({"l":l,"eigenvalue":Fraction(l*(l+1)),"multiplicity":2*l+1}
                 for l in range(int(2*j)+1))

def rotor_energy_spectrum(spin_cutoff,hbar=Fraction(1),moment_of_inertia=Fraction(1)):
    hbar=Fraction(hbar); inertia=Fraction(moment_of_inertia)
    if inertia<=0: raise ValueError("moment of inertia must be positive")
    return tuple({"l":v["l"],"energy":hbar**2*v["eigenvalue"]/(2*inertia),
                  "multiplicity":v["multiplicity"]}
                 for v in fuzzy_laplacian_spectrum(spin_cutoff))
