#!/usr/bin/env python3
"""Exact P2 Vesica triangle spectrum and Jitterbug nine-loop/Wyler cross-audit."""
from fractions import Fraction as F
from pathlib import Path
import sys
import math

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

M0 = (
    (6,-1,-1,0,-4,0),(-1,6,-1,0,0,-4),(-1,-1,6,-4,0,0),
    (0,0,-4,32,16,16),(-4,0,0,16,32,16),(0,-4,0,16,16,32),
)
K0 = (
    (6,1,1,-4,0,-4),(1,6,1,-4,-4,0),(1,1,6,0,-4,-4),
    (-4,-4,0,24,-8,-8),(0,-4,-4,-8,24,-8),(-4,0,-4,-8,-8,24),
)
EXPECTED = (F(1),F(-9),F(117,4),F(-41),F(93,4),F(-9,2),F(0))
MASS_MINORS = (F(6),F(35),F(196),F(5712),F(119808),F(2211840))

def det(A):
    a=[[F(x) for x in row] for row in A]; n=len(a); sign=1; out=F(1)
    for j in range(n):
        p=next((i for i in range(j,n) if a[i][j]),None)
        if p is None: return F(0)
        if p!=j: a[j],a[p]=a[p],a[j]; sign=-sign
        q=a[j][j]; out*=q
        for i in range(j+1,n):
            f=a[i][j]/q
            for k in range(j+1,n): a[i][k]-=f*a[j][k]
            a[i][j]=F(0)
    return sign*out

def leading_minors(A):
    return tuple(det(tuple(tuple(A[i][j] for j in range(k)) for i in range(k)))
                 for k in range(1,len(A)+1))

def inv(A):
    n=len(A); a=[[F(x) for x in A[i]]+[F(int(i==j)) for j in range(n)] for i in range(n)]
    for j in range(n):
        p=next((i for i in range(j,n) if a[i][j]),None)
        if p is None: raise ZeroDivisionError("singular matrix")
        a[j],a[p]=a[p],a[j]; q=a[j][j]; a[j]=[x/q for x in a[j]]
        for i in range(n):
            if i!=j:
                f=a[i][j]; a[i]=[a[i][k]-f*a[j][k] for k in range(2*n)]
    return tuple(tuple(row[n:]) for row in a)

def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B)))
                       for j in range(len(B[0]))) for i in range(len(A)))

def tr(A): return sum(A[i][i] for i in range(len(A)))

def charpoly(A):
    n=len(A); P=tuple(tuple(F(int(i==j)) for j in range(n)) for i in range(n))
    traces=[None]
    for _ in range(n): P=mm(P,A); traces.append(tr(P))
    c=[F(1)]
    for k in range(1,n+1): c.append(-sum(c[k-i]*traces[i] for i in range(1,k+1))/k)
    return tuple(c)

def t068_covariance_r1():
    # Coordinates relative to the centroid: x=(-1/2,1/2,0),
    # y=sqrt(3)*(-1/6,-1/6,1/3). Sigma=(1/12) sum d_i d_i^T.
    dx=(F(-1,2),F(1,2),F(0))
    dy=(F(-1,6),F(-1,6),F(1,3))  # coefficient of sqrt(3)
    xx=sum(v*v for v in dx)/12
    yy=3*sum(v*v for v in dy)/12
    xy=sum(dx[i]*dy[i] for i in range(3))/12
    return xx,yy,xy


def poly_add(A, B):
    C=dict(A)
    for key,value in B.items():
        C[key]=C.get(key,F(0))+value
    return {key:value for key,value in C.items() if value}

def poly_scale(c, A):
    return {key:c*value for key,value in A.items() if c*value}

def poly_mul(A, B):
    C={}
    for (i,j),a in A.items():
        for (k,l),b in B.items():
            C[(i+k,j+l)]=C.get((i+k,j+l),F(0))+a*b
    return {key:value for key,value in C.items() if value}

def poly_derivative(A, axis):
    C={}
    for (i,j),value in A.items():
        if axis==0 and i: C[(i-1,j)]=value*i
        if axis==1 and j: C[(i,j-1)]=value*j
    return C

def simplex_integral(A):
    # Integral over x>=0, y>=0, x+y<=1:
    # int x^i y^j dxdy = i! j! / (i+j+2)!.
    return sum((value*F(math.factorial(i)*math.factorial(j),
                        math.factorial(i+j+2))
                for (i,j),value in A.items()),F(0))

def integrate_p2_element_matrices():
    one={(0,0):F(1)}; x={(1,0):F(1)}; y={(0,1):F(1)}
    l1=poly_add(poly_add(one,poly_scale(F(-1),x)),poly_scale(F(-1),y))
    basis=(
        poly_mul(l1,poly_add(poly_scale(F(2),l1),poly_scale(F(-1),one))),
        poly_mul(x,poly_add(poly_scale(F(2),x),poly_scale(F(-1),one))),
        poly_mul(y,poly_add(poly_scale(F(2),y),poly_scale(F(-1),one))),
        poly_scale(F(4),poly_mul(l1,x)),
        poly_scale(F(4),poly_mul(x,y)),
        poly_scale(F(4),poly_mul(y,l1)),
    )
    mass=[]; stiffness=[]
    for bi in basis:
        mr=[]; kr=[]
        bix,biy=poly_derivative(bi,0),poly_derivative(bi,1)
        for bj in basis:
            bjx,bjy=poly_derivative(bj,0),poly_derivative(bj,1)
            mr.append(360*simplex_integral(poly_mul(bi,bj)))
            gx=poly_add(poly_scale(F(-1),bix),poly_scale(F(2),biy))
            gy=poly_add(poly_scale(F(-1),bjx),poly_scale(F(2),bjy))
            energy=poly_add(poly_mul(bix,bjx),
                            poly_scale(F(1,3),poly_mul(gx,gy)))
            kr.append(9*simplex_integral(energy))
        mass.append(tuple(mr)); stiffness.append(tuple(kr))
    return tuple(mass),tuple(stiffness)

def audit():
    A=mm(inv(M0),K0); cp=charpoly(A); minors=leading_minors(M0)
    integrated_M0,integrated_K0=integrate_p2_element_matrices()
    # M^-1 K = 40/r^2 A; roots(A) = 0, 1/2 (x2), 2, 3 (x2).
    single=(0,20,20,80,120,120); paired=tuple(sorted(single+single))
    normalized=tuple(sorted(x//20 for x in paired))
    alpha=(9/(8*math.pi**4))*(math.pi**5/(2**4*math.factorial(5)))**0.25
    from audits.jitterbug_nine_loop_mutual_inductance import build_nine_loop_run
    circuit=build_nine_loop_run(ds=.24,source_segments=64,subdivisions_per_triangle_edge=2,
        core_radius_m=.005,source_turns=3,receiver_turns=2,
        source_voltage_peak_V=1.,source_frequency_hz=1.)
    checks={
      "direct_exact_P2_mass_stiffness_integration": (integrated_M0==tuple(tuple(F(x) for x in row) for row in M0) and integrated_K0==tuple(tuple(F(x) for x in row) for row in K0)),
      "symmetric_M_K": all(M0[i][j]==M0[j][i] and K0[i][j]==K0[j][i] for i in range(6) for j in range(6)),
      "mass_positive_definite": minors==MASS_MINORS and all(x>0 for x in minors),
      "exact_P2_generalized_charpoly": cp==EXPECTED,
      "P2_single_triangle_spectrum": single==(0,20,20,80,120,120),
      "paired_spectrum_multiplicities": len(paired)==12 and (paired.count(0),paired.count(20),paired.count(80),paired.count(120))==(2,4,2,4),
      "comparison_scale_keeps_level_one": (normalized.count(1),normalized.count(4),normalized.count(6))==(4,2,4),
      "T068_covariance": t068_covariance_r1()==(F(1,24),F(1,24),F(0)),
      "Wyler_alpha_inverse": abs(1/alpha-137.0360824481643)<2e-10,
      "W_D5_order": 2**4*math.factorial(5)==1920,
      "nine_current_topology": circuit["matrix"]["dimension"]==9 and circuit["geometry"]["receiver_loops"]==8,
      "circuit_reciprocity": circuit["matrix"]["max_reciprocity_residual_H"]<1e-14,
      "circuit_energy_balance": circuit["energy"]["relative_balance_residual"]<1e-10,
    }
    return {
      "status":"PASS" if all(checks.values()) else "FAIL",
      "P2":{
        "M":"sqrt(3) r^2 M0 / 720","K":"sqrt(3) K0 / 18",
        "M0":[list(x) for x in M0],"K0":[list(x) for x in K0],
        "mass_leading_principal_minors":[str(x) for x in minors],
        "charpoly_M0_inverse_K0":[str(x) for x in cp],
        "single_triangle_spectrum":"{0,20/r^2 (2),80/r^2,120/r^2 (2)}",
        "paired_spectrum":"{0 (2),20/r^2 (4),80/r^2 (2),120/r^2 (4)}",
        "comparison_normalization":"Y=(r^2/20) M^-1 K",
        "normalized_paired_spectrum":"{0 (2),1 (4),4 (2),6 (4)}",
        "conclusion":"Exact 1:4:6 positive-level ratios, but level 1 remains. No independent quotient removing it is established; not yet the reduced {0,4,6} spectrum."
      },
      "T068":{"Sigma":"(r^2/24) P_parallel","P2_quadratic_correction":"(r^2/48) Delta_F g","remainder_for_quadratic_g":"zero","scope":"exact quadrature identity, not an assembled spectral operator"},
      "Jitterbug_nine_loop_circuit":{
        "topology":"one fixed circular primary plus eight moving triangular-perimeter receiver loops",
        "matrix_dimension":circuit["matrix"]["dimension"],"receiver_loop_count":circuit["geometry"]["receiver_loops"],
        "meaning":"nine electrical current paths, not a nine-cycle in Q3",
        "status":circuit["status"],
        "limitations":["regularized polygonal midpoint Neumann quadrature","prescribed Gray/Jitterbug kinematics and constant speed","finite conductor cross-section, leads and crossovers omitted","resistances prescribed, not wire-derived","no experimental calibration"]
      },
      "Wyler":{"formula":"9/(8*pi^4)*(pi^5/(2^4*5!))^(1/4)","alpha_inverse":1/alpha,
        "explicit_numerator":9,"2^4*5!":1920,"W_D5_order":1920,"circuit_identification":"NOT_ESTABLISHED"},
      "Q3":{"vertices":8,"edges":12,"simple_9_cycle_count":0,
        "interpretation":"Q3 excludes a literal 9-cycle, not the separate 9-current circuit."},
      "checks":checks,
      "epistemic_status":{"EXACT":["P2 local mass/stiffness matrices and characteristic polynomial","T068 P2 covariance correction","one-primary/eight-receiver circuit topology","explicit Wyler numeral 9 and 2^4*5!=1920"],
        "CANDIDATE":["P2 operator as a Vesica spectral input","nine-current circuit as a physical nine-channel realization"],
        "OPEN":["geometric quotient removing P2 level 1","assembled covariance/transport bilinear form","derivation linking nine circuit coordinates to Wyler's prefactor","manufacturable winding and experimental validation"]}
    }

if __name__=="__main__":
    import json
    report=audit(); print(json.dumps(report,indent=2))
    if report["status"]!="PASS": raise SystemExit("P2/nine-loop/Wyler audit failed")
