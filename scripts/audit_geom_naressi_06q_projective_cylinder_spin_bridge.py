#!/usr/bin/env python3
"""Exact finite audit for GEOM-NARESSI-06Q."""
from fractions import Fraction as Q

def p(q):
    q = q % 4
    if 0 <= q <= 1:
        return (q, Q(0))
    if 1 <= q <= 2:
        return (Q(1), q-Q(1))
    if 2 <= q <= 3:
        return (Q(3)-q, Q(1))
    return (Q(0), Q(4)-q)

def swap(v):
    return (v[1], v[0])

def audit_base():
    # Exact rational mesh; the PL formula proves the identity on each segment.
    samples = [Q(k, 16) for k in range(65)]
    for r in samples:
        assert p(-4*r) == swap(p(4*r))
    assert p(0) == p(4) == (Q(0), Q(0))
    assert p(1) == (Q(1), Q(0))
    assert p(2) == (Q(1), Q(1))
    assert p(3) == (Q(0), Q(1))
    # The RP1 parameter r modulo 1 maps once around the square perimeter.
    vertices = [p(4*Q(k, 4)) for k in range(5)]
    assert vertices == [(Q(0),Q(0)),(Q(1),Q(0)),
                        (Q(1),Q(1)),(Q(0),Q(1)),(Q(0),Q(0))]
    print("RP1 / CYLINDER-CORE PL IDENTIFICATION: PASS")

# Gaussian-integer 2x2 matrices; all operations are exact.
I2 = ((1+0j,0j),(0j,1+0j))
X = ((0j,-1+0j),(-1+0j,0j))
U = ((-1j,0j),(0j,1j))
V = ((1+0j,0j),(0j,-1+0j))
ZC = ((-1+0j,0j),(0j,-1+0j))

def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))

def neg(A):
    return tuple(tuple(-x for x in row) for row in A)

def audit_lifts():
    assert mm(X,X)==I2
    assert mm(U,U)==ZC
    assert mm(mm(X,U),X)==neg(U)
    assert mm(U,neg(U))==I2
    assert mm(V,V)==I2
    assert mm(mm(X,V),X)==neg(V)
    assert mm(mm(X,V),X)==mm(ZC,V)
    assert mm(X,ZC)==mm(ZC,X) and mm(V,ZC)==mm(ZC,V)
    assert mm(mm(X,V),mm(X,V))==ZC
    print("SPIN STRICT D_INFINITY: PASS")
    print("SPINc CENTRAL EXTENSION: PASS")

def main():
    audit_base()
    audit_lifts()
    print("LIMIT: no microscopic Hamiltonian/connection derivation is asserted.")

if __name__ == "__main__":
    main()
