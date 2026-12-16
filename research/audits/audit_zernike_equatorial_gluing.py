#!/usr/bin/env python3
"""Exact two-hemisphere de Rham gluing for low-degree polynomial charts.

Boundary matching is imposed on scalar traces and tangential one-form traces.
The two disks are identified along r=1 with the same longitude coordinate.
All trace and differential matrices are over Q.
"""
from fractions import Fraction as Q
from research.audits.audit_zernike_polynomial_derham import (
    monomials, d0_matrix, d1_matrix, zero_matrix, matmul, rank,
)


def cadd(x, y):
    return x[0]+y[0], x[1]+y[1]


def cmul(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def scale(c, x):
    return c*x[0], c*x[1]


def laurent_mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i+j] = cadd(out.get(i+j, (Q(0), Q(0))), cmul(x, y))
    return {k:v for k,v in out.items() if v != (0,0)}


COS = {1:(Q(1,2),Q(0)), -1:(Q(1,2),Q(0))}
SIN = {1:(Q(0),Q(-1,2)), -1:(Q(0),Q(1,2))}


def monomial_boundary_trace(a, b):
    out = {0:(Q(1),Q(0))}
    for _ in range(a):
        out = laurent_mul(out, COS)
    for _ in range(b):
        out = laurent_mul(out, SIN)
    return out


def trace_rows_for_scalar(n):
    mons = monomials(n)
    rows = []
    # Real and imaginary parts of nonnegative Fourier coefficients determine
    # a real trigonometric polynomial; negative modes are conjugates.
    for k in range(n+1):
        for part in (0,1):
            rows.append([monomial_boundary_trace(a,b).get(k,(Q(0),Q(0)))[part]
                         for a,b in mons])
    return rows


def trace_rows_for_tangential_oneforms(n):
    mons = monomials(n-1)
    rows = []
    # Pullback to r=1: (P du + Q dv)|boundary =
    # (-P sin(theta) + Q cos(theta)) dtheta.
    traces = []
    for a,b in mons:
        p = laurent_mul(monomial_boundary_trace(a,b), SIN)
        q = laurent_mul(monomial_boundary_trace(a,b), COS)
        traces.append({k:scale(Q(-1),v) for k,v in p.items()})
        traces.append(q)
    for k in range(n+1):
        for part in (0,1):
            rows.append([traces[j].get(k,(Q(0),Q(0)))[part]
                         for j in range(2*len(mons))])
    return rows


def paired_constraint(T):
    if not T:
        return []
    return [row+[-x for x in row] for row in T]


def rref(A):
    if not A:
        return [], []
    M = [list(map(Q,row)) for row in A]
    rows, cols = len(M), len(M[0])
    pivots=[]
    r=0
    for c in range(cols):
        p=next((i for i in range(r,rows) if M[i][c]),None)
        if p is None:
            continue
        M[r],M[p]=M[p],M[r]
        z=M[r][c]
        M[r]=[x/z for x in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]:
                z=M[i][c]
                M[i]=[M[i][j]-z*M[r][j] for j in range(cols)]
        pivots.append(c)
        r+=1
        if r==rows:
            break
    return M,pivots


def nullspace_basis(A):
    if not A:
        return [], list(range(0))
    R,pivots=rref(A)
    cols=len(A[0])
    free=[j for j in range(cols) if j not in pivots]
    B=zero_matrix(cols,len(free))
    for k,j in enumerate(free):
        B[j][k]=Q(1)
        for i,p in enumerate(pivots):
            B[p][k]=-R[i][j]
    return B,free


def block_diag(A,B):
    out=zero_matrix(len(A)+len(B),(len(A[0]) if A else 0)+(len(B[0]) if B else 0))
    ac=len(A[0]) if A else 0
    for i,row in enumerate(A):
        out[i][:ac]=row[:]
    for i,row in enumerate(B):
        out[len(A)+i][ac:]=row[:]
    return out


def restrict_codomain(D, free):
    # For a vector in the constrained image, coordinates in the nullspace
    # basis are precisely its entries at the free ambient coordinates.
    return [[row[j] for j in free] for row in D]


def global_complex(n):
    s0, _, d0 = d0_matrix(n)
    _, s1, d1 = d1_matrix(n)
    T0=paired_constraint(trace_rows_for_scalar(n))
    T1=paired_constraint(trace_rows_for_tangential_oneforms(n))
    B0,free0=nullspace_basis(T0)
    B1,free1=nullspace_basis(T1)
    D0ambient=block_diag(d0,d0)
    # Express both top-form coefficients in one global orientation: the
    # southern chart has the opposite local orientation, hence the minus sign.
    D1south=[[-x for x in row] for row in d1]
    D1ambient=block_diag(d1,D1south)
    image0=matmul(D0ambient,B0)
    image1=matmul(D1ambient,B1)
    # Verify matching is preserved by d0.
    assert matmul(T1,image0)==zero_matrix(len(T1),len(B0[0]) if B0 else 0)
    D0global=restrict_codomain(image0,free1)
    # d1 has no tangential boundary trace condition in degree two.
    D1global=image1
    assert matmul(D1global,D0global)==zero_matrix(len(D1global),len(B0[0]) if B0 else 0)
    return (B0,B1), (D0global,D1global), (T0,T1)


def audit_global_sphere_complex(n=2):
    (B0,B1),(D0,D1),(T0,T1)=global_complex(n)
    dim0=len(B0[0]) if B0 else 0
    dim1=len(B1[0]) if B1 else 0
    dim2=len(D1)
    r0,r1=rank(D0),rank(D1)
    assert r0==dim0-1
    assert r1==dim2-1
    assert dim1-r0-r1==0
    assert matmul(D1,D0)==zero_matrix(dim2,dim0)
    return (dim0,dim1,dim2),(r0,r1),(dim0-r0,dim1-r0-r1,dim2-r1)


def main():
    for n in range(2,6):
        dims,ranks,betti=audit_global_sphere_complex(n)
        print(f"PASS N={n}: dimensions={dims}, ranks={ranks}, Betti={betti}")
    print("PASS exact equatorial trace matching and global chain identity")
    print("LIMIT: matching tangential traces gives a conforming weak de Rham complex.")
    print("LIMIT: no higher smoothness matching, elliptic domain, or spectral convergence.")

if __name__=="__main__":
    main()
