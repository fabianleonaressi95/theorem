"""Exact finite audits for Hurwitz units, Fano geometry, Lucas mod 10 and Q6.

All quaternion arithmetic is exact integer arithmetic in doubled coordinates.
The Q6 action is GL(3,2) x GL(3,2) on F_2^3 x F_2^3.  No 24-cell-to-Q6
equivariant map is assumed: that geometric bridge remains OPEN.
"""
from itertools import product

def hurwitz_vertices_doubled():
    # Coordinates are twice the quaternion coordinates.
    # Eight integral units become (±2,0,0,0) permutations;
    # sixteen half-integral units become (±1,±1,±1,±1).
    out = set()
    for i in range(4):
        for s in (-2, 2):
            v = [0, 0, 0, 0]
            v[i] = s
            out.add(tuple(v))
    out.update(product((-1, 1), repeat=4))
    return out

def qmul(a, b):
    w,x,y,z = a; W,X,Y,Z = b
    return (w*W-x*X-y*Y-z*Z,
            w*X+x*W+y*Z-z*Y,
            w*Y-x*Z+y*W+z*X,
            w*Z+x*Y-y*X+z*W)

def doubled_product(a, b):
    # a/2 and b/2 are quaternions; return doubled coordinates of product.
    raw = qmul(a, b)
    assert all(t % 2 == 0 for t in raw)
    return tuple(t // 2 for t in raw)

def f2_mat_vec(rows, v):
    return tuple(sum(rows[i][j]*v[j] for j in range(3)) % 2 for i in range(3))

def invertible(rows):
    cols = [tuple(rows[i][j] for i in range(3)) for j in range(3)]
    span = {(0,0,0)}
    for c in cols:
        span |= {tuple((a[k]+c[k])%2 for k in range(3)) for a in tuple(span)}
    return len(span) == 8

def gl32():
    mats = []
    for bits in product((0,1), repeat=9):
        m = tuple(tuple(bits[3*i+j] for j in range(3)) for i in range(3))
        if invertible(m):
            mats.append(m)
    return mats

def nonzero_vectors():
    return [v for v in product((0,1), repeat=3) if v != (0,0,0)]

def fano_lines():
    lines = set()
    for a in nonzero_vectors():
        for b in nonzero_vectors():
            if a != b:
                c = tuple((a[i]+b[i])%2 for i in range(3))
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
    # The recurrence state is (L_n, L_{n+1}) modulo 10.
    # Its first positive return to (2, 1) is the minimal period.
    state = (2, 1)
    cycle = [state[0]]
    current = (state[1], (state[0] + state[1]) % 10)
    period = 1
    while current != state:
        cycle.append(current[0])
        current = (current[1], (current[0] + current[1]) % 10)
        period += 1
        if period > 100:
            raise AssertionError("Lucas state failed to return within safety bound")
    return period, cycle

def q6_product_orbits(group):
    # Compute the four orbits from actual images under GL(3,2) x GL(3,2).
    zero = (0, 0, 0)
    e1 = (1, 0, 0)
    representatives = ((zero, zero), (e1, zero), (zero, e1), (e1, e1))
    orbits = []
    for left, right in representatives:
        orbit = {
            (f2_mat_vec(g, left), f2_mat_vec(h, right))
            for g in group for h in group
        }
        orbits.append(orbit)
    universe = set(product(tuple(product((0, 1), repeat=3)),
                           tuple(product((0, 1), repeat=3))))
    assert all(orbits[i].isdisjoint(orbits[j])
               for i in range(4) for j in range(i + 1, 4))
    assert set.union(*orbits) == universe
    return orbits

def audit():
    H = hurwitz_vertices_doubled()
    assert len(H) == 24
    # Norm squared in doubled coordinates is 4 for every unit.
    assert {sum(t*t for t in q) for q in H} == {4}
    # Exact closure of all 24 Hurwitz units under quaternion multiplication.
    products = {doubled_product(a,b) for a in H for b in H}
    assert products == H
    # Conjugation supplies inverses because all original units have norm one.
    inverses = {(q[0], -q[1], -q[2], -q[3]) for q in H}
    assert inverses == H

    G = gl32()
    points, lines = nonzero_vectors(), fano_lines()
    assert len(G) == 168 and len(points) == 7 and len(lines) == 7
    for g in G:
        for line in lines:
            assert tuple(sorted(f2_mat_vec(g,v) for v in line)) in lines

    period, cycle = lucas_period()
    assert (period, cycle) == (12, [2,1,3,4,7,1,8,9,7,6,3,9])

    # Verify the actual product action, not hard-coded orbit cardinalities.
    orbits = q6_product_orbits(G)
    orbit_sizes = sorted(len(orbit) for orbit in orbits)
    assert orbit_sizes == [1, 7, 7, 49]
    assert len(G)**2 == 28224
    return {
        "Hurwitz_units": len(H),
        "quaternion_products_checked": len(H)**2,
        "GL(3,2)": len(G),
        "Fano_points": len(points),
        "Fano_lines": len(lines),
        "Lucas_mod10_period": period,
        "Lucas_cycle": cycle,
        "Q6_product_group_order": len(G)**2,
        "Q6_orbits": orbit_sizes,
        "24cell_to_Q6_equivariant_map": "OPEN"
    }

if __name__ == "__main__":
    print(audit())
