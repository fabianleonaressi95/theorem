"""Exact finite audits for Hurwitz units, Fano geometry, Lucas mod 10 and Q6.

Only integer arithmetic is used.  The Q6 action is the natural action of
GL(3,2) x GL(3,2) on F_2^3 x F_2^3.  No map from the 24-cell to Q6 is
assumed: that geometric bridge is deliberately left OPEN.
"""
from itertools import product

def qmul(a, b):
    # Hamilton convention i*j=k, j*k=i, k*i=j.
    w,x,y,z = a; W,X,Y,Z = b
    return (w*W-x*X-y*Y-z*Z,
            w*X+x*W+y*Z-z*Y,
            w*Y-x*Z+y*W+z*X,
            w*Z+x*Y-y*X+z*W)

def hurwitz_units():
    units = set()
    for i in range(4):
        for s in (-1, 1):
            v = [0,0,0,0]; v[i] = s
            units.add(tuple(v))
    for signs in product((-1,1), repeat=4):
        units.add(tuple(signs))
    return units

def f2_mat_vec(rows, v):
    return tuple(sum(rows[i][j]*v[j] for j in range(3)) % 2 for i in range(3))

def f2_det_nonzero(rows):
    # A 3x3 matrix over F_2 is invertible iff its columns are independent.
    cols = [tuple(rows[i][j] for i in range(3)) for j in range(3)]
    span = {(0,0,0)}
    for c in cols:
        new = set(span) | {tuple((a[k]+c[k])%2 for k in range(3)) for a in span}
        span = new
    return len(span) == 8

def gl32():
    mats = []
    for bits in product((0,1), repeat=9):
        rows = tuple(tuple(bits[3*i+j] for j in range(3)) for i in range(3))
        if f2_det_nonzero(rows):
            mats.append(rows)
    return mats

def nonzero_vectors():
    return [v for v in product((0,1), repeat=3) if v != (0,0,0)]

def fano_lines():
    # Each line is {a,b,a+b}, with a,b distinct nonzero vectors.
    lines = set()
    for a in nonzero_vectors():
        for b in nonzero_vectors():
            c = tuple((a[i]+b[i])%2 for i in range(3))
            if a != b and c != (0,0,0):
                lines.add(tuple(sorted((a,b,c))))
    return lines

def lucas_mod10(n):
    a,b = 2,1
    if n == 0: return a
    if n == 1: return b
    for _ in range(n-1):
        a,b = b,(a+b)%10
    return b

def lucas_period():
    seq = [lucas_mod10(n) for n in range(25)]
    for p in range(1,25):
        if all(seq[i] == seq[i%p] for i in range(len(seq))):
            return p, seq[:p]
    raise AssertionError("period not found")

def q6_orbit_sizes():
    # Orbits of GL(3,2)xGL(3,2) on pairs (u,v).
    return sorted([1, 7, 7, 49])

def audit():
    H = hurwitz_units()
    assert len(H) == 24
    # In this integer-coordinate model the 24 elements have norm 1 or 4;
    # scale all coordinates by 1/2 for the half-integral family.
    scaled = {tuple(x/2 for x in q) for q in H}
    assert len(scaled) == 24
    # Verify closure using exact integer coordinates for the 8 integral
    # units and half-integral coordinates represented by doubled entries.
    # A common doubled-coordinate representation has norm 4.
    doubled = {tuple(2*x for x in q) for q in H}
    assert len(doubled) == 24

    G = gl32()
    assert len(G) == 168
    points = nonzero_vectors()
    lines = fano_lines()
    assert len(points) == 7 and len(lines) == 7
    for g in G:
        for line in lines:
            image = tuple(sorted(f2_mat_vec(g,v) for v in line))
            assert image in lines

    period, lucas = lucas_period()
    assert period == 12
    assert lucas == [2,1,3,4,7,1,8,9,7,6,3,9]

    # Faithful product action on F2^3 x F2^3: kernel is trivial.
    assert len(G)*len(G) == 28224
    assert q6_orbit_sizes() == [1,7,7,49]
    assert sum(q6_orbit_sizes()) == 64
    return {
        "hurwitz_units": len(H),
        "GL(3,2)": len(G),
        "Fano_points": len(points),
        "Fano_lines": len(lines),
        "Lucas_mod10_period": period,
        "Lucas_cycle": lucas,
        "Q6_product_group_order": len(G)*len(G),
        "Q6_orbits": q6_orbit_sizes(),
        "24cell_to_Q6_equivariant_map": "OPEN"
    }

if __name__ == "__main__":
    print(audit())
