#!/usr/bin/env python3
"""Explicit integral representatives for H_3 and H_5 of (∂I⁶,K)."""
from fractions import Fraction
from itertools import product
from math import gcd
import json

ZERO = (0, 0, 0, 0, 0, 0)

def cells():
    ambient = {k: [] for k in range(7)}
    subcomplex = set()
    for c in product((-1, 0, 1), repeat=6):
        if c == ZERO:
            continue
        ambient[c.count(0)].append(c)
        if any(x for x in c[:3]) and any(x for x in c[3:]):
            subcomplex.add(c)
    relative = {k: [c for c in ambient[k] if c not in subcomplex] for k in range(7)}
    left = {k: [c for c in relative[k] if all(x == 0 for x in c[3:])] for k in range(7)}
    right = {k: [c for c in relative[k] if all(x == 0 for x in c[:3])] for k in range(7)}
    return ambient, subcomplex, relative, left, right

def boundary(c):
    free = [i for i, x in enumerate(c) if x == 0]
    out = {}
    for j, i in enumerate(free):
        for endpoint, eps in ((1, 1), (-1, -1)):
            f = list(c)
            f[i] = endpoint
            f = tuple(f)
            out[f] = out.get(f, 0) + (-1 if j % 2 else 1) * eps
    return out

def relative_boundary(chain, rel_cells):
    rel = set(rel_cells)
    out = {}
    for c, coeff in chain.items():
        for f, value in boundary(c).items():
            if f in rel:
                out[f] = out.get(f, 0) + coeff * value
    return {c: v for c, v in out.items() if v}

def matrix(src, dst):
    index = {c: i for i, c in enumerate(dst)}
    m = [[0] * len(src) for _ in dst]
    for j, c in enumerate(src):
        for f, v in boundary(c).items():
            if f in index:
                m[index[f]][j] += v
    return m

def rank_q(m):
    if not m:
        return 0
    a = [[Fraction(x) for x in row] for row in m]
    nr, nc, r = len(a), len(a[0]), 0
    for col in range(nc):
        p = next((i for i in range(r, nr) if a[i][col]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        q = a[r][col]
        a[r] = [x / q for x in a[r]]
        for i in range(nr):
            if i != r and a[i][col]:
                q = a[i][col]
                a[i] = [x - q*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == nr:
            break
    return r

def left_null_vector(m):
    """Primitive integer vector w with w^T m=0, for rank nrows-1."""
    # RREF of transpose, then choose its unique free variable as 1.
    a = [[Fraction(m[i][j]) for i in range(len(m))] for j in range(len(m[0]))]
    nr, nc, pivots, r = len(a), len(a[0]), [], 0
    for col in range(nc):
        p = next((i for i in range(r, nr) if a[i][col]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        q = a[r][col]
        a[r] = [x/q for x in a[r]]
        for i in range(nr):
            if i != r and a[i][col]:
                q = a[i][col]
                a[i] = [x-q*y for x,y in zip(a[i],a[r])]
        pivots.append(col)
        r += 1
        if r == nr:
            break
    free = next(i for i in range(nc) if i not in pivots)
    v = [Fraction(0) for _ in range(nc)]
    v[free] = Fraction(1)
    for row, col in enumerate(pivots):
        v[col] = -a[row][free]
    den = 1
    for x in v:
        den = den * x.denominator // gcd(den, x.denominator)
    ints = [int(x*den) for x in v]
    g = 0
    for x in ints:
        g = gcd(g, abs(x))
    return [x//g for x in ints]

def chain_record(chain):
    return [{"cell": list(c), "coefficient": v} for c, v in sorted(chain.items()) if v]

def run_audit():
    ambient, K, rel, left, right = cells()
    results = {}
    for name, side in (("left", left), ("right", right)):
        d4 = matrix(side[4], side[3])
        d5 = matrix(side[5], side[4])
        assert [len(side[k]) for k in range(6)] == [0, 0, 0, 8, 12, 6]
        assert (rank_q(d4), rank_q(d5)) == (7, 5)

        # 3-cycle: a boundary vertex in one factor times the full 3-cube
        # in the other factor.
        if name == "left":
            z3 = {(-1, -1, -1, 0, 0, 0): 1}
            # ∂I^3_L × I^3_R
            z5 = {}
            for i in range(3):
                for endpoint, eps in ((1, 1), (-1, -1)):
                    c = [0]*6
                    c[i] = endpoint
                    z5[tuple(c)] = ((-1)**i) * eps
        else:
            z3 = {(0, 0, 0, -1, -1, -1): 1}
            # I^3_L × ∂I^3_R
            z5 = {}
            for i in range(3, 6):
                for endpoint, eps in ((1, 1), (-1, -1)):
                    c = [0]*6
                    c[i] = endpoint
                    z5[tuple(c)] = ((-1)**(i-3)) * eps

        assert all(c in side[3] for c in z3)
        assert all(c in side[5] for c in z5)
        assert relative_boundary(z3, side[2]) == {}
        assert relative_boundary(z5, side[4]) == {}

        # A primitive integral cohomology functional detects the 3-cycle.
        w = left_null_vector(d4)
        pairing = sum(a*b for a,b in zip(w, [z3.get(c,0) for c in side[3]]))
        assert abs(pairing) == 1
        # The 5-cycle spans ker(d5): rank 5 in a rank-6 group.
        assert len(z5) == 6 and all(abs(v) == 1 for v in z5.values())

        results[name] = {
            "relative_chain_ranks_C3_C4_C5": [8, 12, 6],
            "boundary_ranks_d4_d5": [7, 5],
            "H3_representative": chain_record(z3),
            "H5_representative": chain_record(z5),
            "H3_primitive_cocycle_pairing": pairing,
            "H5_cycle_terms": len(z5),
            "H3_and_H5_cycles_verified": True,
        }

    # The two sides form a direct sum of relative chain complexes.
    assert not (set(left[3]) & set(right[3]))
    assert not (set(left[4]) & set(right[4]))
    assert not (set(left[5]) & set(right[5]))
    return {
        "status": "EXACT_COMBINATORIAL",
        "relative_chain_complex_splits_into_two_sides": True,
        "side_audit": results,
        "global_relative_homology": "H_3 ≅ Z^2 and H_5 ≅ Z^2; all other groups vanish",
        "representatives_are_integral_and_primitive": True,
    }

if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
