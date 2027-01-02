#!/usr/bin/env python3
"""Exact audit for the Fano permutation module and Singer Fourier splitting."""
from itertools import product
import sympy as sp

ID = (1,0,0, 0,1,0, 0,0,1)
S = (0,0,1, 1,0,1, 0,1,0)
E1 = (1,0,0)

def mv(A, v):
    return tuple(sum(A[3*i+j]*v[j] for j in range(3)) % 2 for i in range(3))

def mm(A, B):
    return tuple(sum(A[3*i+k]*B[3*k+j] for k in range(3)) % 2
                 for i in range(3) for j in range(3))

def rank(A):
    a=[list(A[3*i:3*i+3]) for i in range(3)]
    r=0
    for c in range(3):
        p=next((i for i in range(r,3) if a[i][c]),None)
        if p is None: continue
        a[r],a[p]=a[p],a[r]
        for i in range(3):
            if i!=r and a[i][c]:
                a[i]=[x^y for x,y in zip(a[i],a[r])]
        r+=1
    return r

def powm(A,n):
    out=ID
    for _ in range(n): out=mm(out,A)
    return out

def main():
    points=[v for v in product((0,1),repeat=3) if v!=(0,0,0)]
    G=[A for A in product((0,1),repeat=9) if rank(A)==3]
    assert len(G)==168
    orbit=[mv(powm(S,k),E1) for k in range(7)]
    assert len(set(orbit))==7 and set(orbit)==set(points)

    # The action is 2-transitive: the orbit of (e1,e2) contains
    # every ordered pair of distinct nonzero vectors.
    e2=(0,1,0)
    pair_orbit={(mv(A,E1),mv(A,e2)) for A in G}
    assert len(pair_orbit)==7*6
    assert all(u!=v for u,v in pair_orbit)

    # In the Singer-ordered basis the permutation matrix is a 7-cycle.
    P=sp.zeros(7)
    for j in range(7):
        P[(j+1)%7,j]=1
    lam=sp.symbols("lambda")
    cp=sp.factor(P.charpoly(lam).as_expr())
    cyclo=sp.cyclotomic_poly(7,lam)
    assert sp.expand(cp-(lam-1)*cyclo)==0
    assert sp.expand(cyclo-(lam**6+lam**5+lam**4+lam**3+lam**2+lam+1))==0

    # 2-transitivity gives exactly two orbits on P x P (diagonal/off-diagonal).
    # Thus the complex permutation representation has commutant dimension 2;
    # after removing the unique trivial summand, the 6D augmentation module
    # is irreducible over C.
    print({
        "audit":"GEOM_NARESSI_05_FANO_PERMUTATION_FOURIER",
        "status":"EXACT_CERTIFICATE",
        "GL3_F2_order":len(G),
        "Singer_orbit_size":len(set(orbit)),
        "ordered_distinct_pair_orbit_size":len(pair_orbit),
        "2_transitive":len(pair_orbit)==42,
        "permutation_characteristic_polynomial":str(cp),
        "cyclotomic_factor":str(cyclo),
        "real_C7_decomposition":"1 + 2 + 2 + 2",
        "full_G_augmentation_dimension":6,
        "full_G_augmentation_irreducible":True,
        "no_full_G_invariant_real_2D_subspace":True
    })

if __name__=="__main__":
    main()
