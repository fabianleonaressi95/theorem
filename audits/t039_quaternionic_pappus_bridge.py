"""Exact rational quaternionic Pappus obstruction (GEOM-NARESSI-01O)."""
from fractions import Fraction as F

Q = tuple
ZERO = (F(0), F(0), F(0), F(0))
ONE = (F(1), F(0), F(0), F(0))
I = (F(0), F(1), F(0), F(0))
J = (F(0), F(0), F(1), F(0))
K = (F(0), F(0), F(0), F(1))

def add(a, b):
    return tuple(x + y for x, y in zip(a, b))

def neg(a):
    return tuple(-x for x in a)

def sub(a, b):
    return add(a, neg(b))

def scale(r, a):
    return tuple(F(r) * x for x in a)

def mul(a, b):
    a0,a1,a2,a3 = a
    b0,b1,b2,b3 = b
    return (
        a0*b0-a1*b1-a2*b2-a3*b3,
        a0*b1+a1*b0+a2*b3-a3*b2,
        a0*b2-a1*b3+a2*b0+a3*b1,
        a0*b3+a1*b2-a2*b1+a3*b0,
    )

def line_value(m, b, x, y):
    # The line y = m*x + b, with coefficients acting on the left.
    return sub(y, add(mul(m, x), b))

def audit():
    assert mul(I, J) == K
    assert mul(J, I) == neg(K)
    assert I != J

    # Pappus setup:
    # A1=(1,0), A2=(i,0), A3=(j,0);
    # B1=(0,1), B2=(0,-i), B3=(0,-j).
    # X=A1B2 ∩ A2B1: y=i*x-i and y=i*x+1.
    # Y=A1B3 ∩ A3B1: y=j*x-j and y=j*x+1.
    # Both pairs are distinct parallel lines, hence X,Y are distinct
    # points at infinity with directions i and j.
    assert I != ZERO and J != ZERO
    assert sub(neg(I), ONE) != ZERO
    assert sub(neg(J), ONE) != ZERO

    # Z=A2B3 ∩ A3B2: y=k*x-j and y=(-k)*x-i.
    # Solve exactly: x=(i+j)/2, y=-(i+j)/2.
    xz = scale(F(1, 2), add(I, J))
    yz = neg(xz)
    assert line_value(K, neg(J), xz, yz) == ZERO
    assert line_value(neg(K), neg(I), xz, yz) == ZERO

    # Z is affine (finite), whereas the line XY is the line at infinity.
    assert xz != ZERO or yz != ZERO
    assert K != neg(K)

    return {
        "passed": True,
        "hamilton_products": {"ij": "k", "ji": "-k"},
        "X": "point at infinity, direction i",
        "Y": "point at infinity, direction j",
        "X_neq_Y": True,
        "Z_affine": {"x": "(i+j)/2", "y": "-(i+j)/2"},
        "Z_incidence": "Z lies on both defining lines of the third Pappus point",
        "pappus_conclusion": "X,Y lie on the line at infinity; Z is affine; not collinear",
        "epistemic_status": "EXACT_CERTIFICATE",
        "scope": "A Pappus counterexample in PG(2,H); not a statement about A5 or the five-subgroup permutation module."
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
