#!/usr/bin/env python3
"""Exact integer Hard-Lefschetz certificate for the T212 six-torus.

The cohomology algebra is the exterior algebra on a_0,...,a_5 and
omega = a_0^a_1 + a_2^a_3 + a_4^a_5.  No floating point is used.
"""
from __future__ import annotations
import itertools
import json
from pathlib import Path

PAIRS=((0,1),(2,3),(4,5))
N=6

def basis(degree):
    return list(itertools.combinations(range(N),degree))

def wedge_sign(left,right):
    if set(left).intersection(right):
        return 0
    inversions=sum(1 for i in left for j in right if i>j)
    return -1 if inversions%2 else 1

def apply_L(vector, degree):
    """Apply omega wedge to a sparse coefficient vector in Lambda^degree."""
    src=basis(degree)
    tgt=basis(degree+2)
    target_index={b:i for i,b in enumerate(tgt)}
    out=[0]*len(tgt)
    for j,monomial in enumerate(src):
        coeff=vector[j]
        if not coeff:
            continue
        for pair in PAIRS:
            sign=wedge_sign(pair,monomial)
            if sign:
                union=tuple(sorted(pair+monomial))
                out[target_index[union]] += coeff*sign
    return out

def multiply_L_power(degree,power):
    src=basis(degree)
    target_degree=degree+2*power
    if power==0:
        return [[int(i==j) for j in range(len(src))] for i in range(len(src))]
    columns=[]
    for j in range(len(src)):
        v=[int(i==j) for i in range(len(src))]
        current=degree
        for _ in range(power):
            v=apply_L(v,current)
            current+=2
        columns.append(v)
    # Convert column vectors to row-major matrix.
    return [list(row) for row in zip(*columns)]

def bareiss_det(matrix):
    a=[list(map(int,row)) for row in matrix]
    n=len(a)
    if n==0:
        return 1
    sign=1
    previous=1
    for k in range(n-1):
        pivot_row=next((r for r in range(k,n) if a[r][k]),None)
        if pivot_row is None:
            return 0
        if pivot_row!=k:
            a[k],a[pivot_row]=a[pivot_row],a[k]
            sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                numerator=a[i][j]*pivot-a[i][k]*a[k][j]
                if numerator%previous:
                    raise ArithmeticError("Bareiss division was not exact")
                a[i][j]=numerator//previous
        for i in range(k+1,n):
            a[i][k]=0
        previous=pivot
    return sign*a[n-1][n-1]

def audit():
    rows={}
    for k in range(4):
        power=3-k
        matrix=multiply_L_power(k,power)
        det=bareiss_det(matrix)
        rows[str(k)]={
            "source_dimension":len(basis(k)),
            "target_dimension":len(basis(6-k)),
            "power":power,
            "matrix_shape":[len(matrix),len(matrix[0])],
            "determinant":det,
            "isomorphism_exact":det!=0,
        }
        assert len(matrix)==len(basis(6-k))
        assert len(matrix[0])==len(basis(k))
        assert det!=0, f"Hard Lefschetz determinant vanishes for k={k}"
    return {
        "status":"EXACT_CERTIFICATE",
        "ring":"H*(T^6;Z)=exterior algebra on six degree-one generators",
        "kahler_class":"a0^a1 + a2^a3 + a4^a5",
        "cohomology_betti":[len(basis(k)) for k in range(7)],
        "hard_lefschetz_maps":rows,
        "floating_point_used":False,
        "scope_warning":"This certifies the torus quotient T^6, not the T225 relative pair or the AHK face ring."
    }

if __name__=="__main__":
    result=audit()
    print(json.dumps(result,indent=2))
    print("T212 EXACT HARD LEFSCHETZ AUDIT: PASS")
