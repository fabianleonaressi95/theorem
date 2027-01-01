#!/usr/bin/env python3
"""Exact finite-group audit for GEOM-NARESSI-04.

Checks GL(3,F2) order, Singer order seven, and explicit noncommutation.
The noncommutation proves GL(3,F2) cannot embed faithfully into SO(2),
because SO(2) is abelian.
"""
from itertools import product

def mm(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) % 2
                       for j in range(3)) for i in range(3))

def eye():
    return ((1,0,0),(0,1,0),(0,0,1))

def power(A, n):
    out = eye()
    for _ in range(n):
        out = mm(out, A)
    return out

def det2(A):
    # determinant over F2, via permutation expansion
    from itertools import permutations
    total = 0
    for p in permutations(range(3)):
        inv = sum(p[i] > p[j] for i in range(3) for j in range(i+1,3))
        term = 1
        for i in range(3):
            term &= A[i][p[i]]
        total ^= term
    return total

def main():
    mats = []
    for entries in product((0,1), repeat=9):
        A = tuple(tuple(entries[3*i+j] for j in range(3)) for i in range(3))
        if det2(A):
            mats.append(A)
    assert len(mats) == 168

    # Singer cycle represented by a 3x3 matrix over F2:
    # companion matrix of x^3+x+1, irreducible over F2.
    S = ((0,0,1),(1,0,1),(0,1,0))
    assert power(S, 7) == eye()
    assert all(power(S, k) != eye() for k in range(1,7))

    # Two elementary transvections; their products differ.
    A = ((1,1,0),(0,1,0),(0,0,1))
    B = ((1,0,0),(1,1,0),(0,0,1))
    AB, BA = mm(A,B), mm(B,A)
    assert AB != BA
    assert A in mats and B in mats

    print({
        "audit": "GEOM_NARESSI_04_FINITE_GROUP_OBSTRUCTION",
        "status": "EXACT_CERTIFICATE",
        "GL3_F2_order": len(mats),
        "Singer_order": 7,
        "Singer_power_7_identity": power(S,7) == eye(),
        "Singer_nontrivial_powers_nonidentity": True,
        "explicit_noncommuting_pair": True,
        "AB": AB,
        "BA": BA,
        "conclusion": "No faithful GL(3,F2) -> SO(2) homomorphism: GL(3,F2) is nonabelian and SO(2) is abelian."
    })

if __name__ == "__main__":
    main()
