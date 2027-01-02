#!/usr/bin/env python3
"""Exact bridge audit: Pappus additive defect vs quaternionic group commutator."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Q:
    a: int = 0
    b: int = 0
    c: int = 0
    d: int = 0

    def __add__(x, y):
        return Q(x.a+y.a, x.b+y.b, x.c+y.c, x.d+y.d)

    def __neg__(x):
        return Q(-x.a, -x.b, -x.c, -x.d)

    def __sub__(x, y):
        return x + (-y)

    def __mul__(x, y):
        a,b,c,d=x.a,x.b,x.c,x.d
        e,f,g,h=y.a,y.b,y.c,y.d
        return Q(a*e-b*f-c*g-d*h,
                 a*f+b*e+c*h-d*g,
                 a*g-b*h+c*e+d*f,
                 a*h+b*g-c*f+d*e)

    def conj(x):
        return Q(x.a,-x.b,-x.c,-x.d)

    def norm2(x):
        return x.a*x.a+x.b*x.b+x.c*x.c+x.d*x.d

    def inv(x):
        n=x.norm2()
        if n == 0:
            raise ZeroDivisionError
        q=x.conj()
        # This audit uses integer unit quaternions only.
        if n != 1:
            raise ValueError("inverse is integral here only for norm-one inputs")
        return q

ONE=Q(1)
I=Q(0,1)
J=Q(0,0,1)
K=Q(0,0,0,1)
ZERO=Q()

def audit():
    a,b=I,J
    additive=a*b-b*a
    group=a*b*a.inv()*b.inv()
    assert additive == Q(0,0,0,2)
    assert group == Q(-1)
    assert group-ONE == additive*a.inv()*b.inv()

    # An abelian U(1) transport group has trivial group commutators.
    # This is the exact group-theoretic obstruction, independent of coordinates.
    u,v=1+0j,0+1j
    u1=u*v*(1/u)*(1/v)
    assert abs(u1-1) < 1e-15
    return {
        "additive_pappus_defect": additive.__dict__,
        "quaternionic_group_commutator": group.__dict__,
        "identity_K_minus_1_equals_D_times_inverse_product": True,
        "abelian_U1_commutator": [u1.real,u1.imag],
        "status": "EXACT_CERTIFICATE_AND_ABELIAN_NO_GO",
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit(), sort_keys=True))
