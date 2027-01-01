#!/usr/bin/env python3
"""GEOM-BB-19 exact determinant-line audit for the S4 tetrahedral action."""
from itertools import permutations

def parity(p):
    inv=sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
    return -1 if inv%2 else 1

def compose(p,q):
    """Permutation p after q."""
    return tuple(p[q[i]] for i in range(4))

def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))

def standard_matrix(p):
    """S4 standard module in basis e_i-e_4, i=0,1,2."""
    cols=[]
    for j in range(3):
        v=[0,0,0,0]; v[j]=1; v[3]=-1
        w=[0,0,0,0]
        for i in range(4): w[p[i]]=v[i]
        cols.append((w[0],w[1],w[2]))
    return tuple(tuple(cols[j][i] for j in range(3)) for i in range(3))

def audit():
    S4=tuple(permutations(range(4)))
    assert len(S4)==24
    identity=(0,1,2,3)
    multiplicativity=det_checks=twist_checks=transpositions=0
    for p in S4:
        eps=parity(p); U=standard_matrix(p)
        assert det3(U)==eps; det_checks+=1
        rho=tuple(tuple(eps*x for x in row) for row in U)
        assert det3(rho)==1; twist_checks+=1
        moved=sum(p[i] != i for i in range(4))
        if moved==2:
            assert eps==-1 and compose(p,p)==identity
            transpositions+=1
        for q in S4:
            assert parity(compose(p,q))==parity(p)*parity(q)
            multiplicativity+=1
    assert transpositions==6
    return {
        "status":"PASS","S4_order":24,
        "det_standard_equals_sign_checks":det_checks,
        "twisted_SO3_determinant_checks":twist_checks,
        "sign_multiplicativity_checks":multiplicativity,
        "transposition_C2_restrictions":transpositions,
        "orientation_line":"det(U3) = sign representation",
        "twisted_representation":"rho = sign tensor U3; det(rho)=+1",
        "geometric_boundary":"eye-pair data determines only a C2 restriction; full S4 completion remains additional data",
        "all_arithmetic_exact":True}

if __name__=="__main__":
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))
