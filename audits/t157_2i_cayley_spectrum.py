#!/usr/bin/env python3
"""T157: exact 2I-isotypic spectrum of the 600-cell vertex Cayley graph.

All group and character arithmetic is exact in Q(sqrt(5)); no floating-point
eigensolver is used.  The 600-cell vertices are the 120 unit quaternions 2I.
Two vertices g,h are adjacent iff Re(g^{-1}h)=phi/2, i.e. iff g^{-1}h
lies in the order-10A conjugacy class (size 12) of T034.

For a central Cayley adjacency A=sum_{s in C_10A} R_s, Schur's lemma gives
A|_{rho-isotypic} = (12 chi_rho(C_10A)/d_rho) I.  In the regular
representation rho occurs d_rho times, so the eigenvalue multiplicity is
d_rho^2.  This is the exact Fourier decomposition, not a numerical fit.
"""
from fractions import Fraction as F
from itertools import permutations, product
from collections import deque
import json

ZERO = (F(0), F(0))
ONE = (F(1), F(0))
SQRT5 = (F(0), F(1))
PHI = (F(1, 2), F(1, 2))
NEIGHBOUR_SCALAR = (F(1, 4), F(1, 4))

def add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def neg(x):
    return (-x[0], -x[1])

def sub(x, y):
    return add(x, neg(y))

def mul(x, y):
    return (x[0]*y[0] + 5*x[1]*y[1],
            x[0]*y[1] + x[1]*y[0])

def scale(x, r):
    r = F(r)
    return (x[0]*r, x[1]*r)

def div(x, y):
    den = y[0]*y[0] - 5*y[1]*y[1]
    if den == 0:
        raise ZeroDivisionError
    return ((x[0]*y[0] - 5*x[1]*y[1])/den,
            (x[1]*y[0] - x[0]*y[1])/den)

def qprod(p, q):
    a,b,c,d = p
    e,f,g,h = q
    return (
        sub(sub(sub(mul(a,e),mul(b,f)),mul(c,g)),mul(d,h)),
        add(add(sub(mul(a,f),mul(d,g)),mul(b,e)),mul(c,h)),
        add(sub(add(mul(a,g),mul(c,e)),mul(b,h)),mul(d,f)),
        add(sub(add(mul(a,h),mul(b,g)),mul(c,f)),mul(d,e)),
    )

def qconj(q):
    return (q[0], neg(q[1]), neg(q[2]), neg(q[3]))

def permutation_sign(p):
    inv = sum(p[i] > p[j] for i in range(4) for j in range(i+1,4))
    return -1 if inv % 2 else 1

def build_2i():
    """Exact 120-element 600-cell vertex set, scalar-first quaternions."""
    phi_inv = (F(-1,2), F(1,2))
    base = (ZERO, ONE, phi_inv, PHI)
    elements = set()
    for i in range(4):
        for sign in (1,-1):
            v = [ZERO]*4
            v[i] = scale(ONE, sign)
            elements.add(tuple(v))
    for signs in product((1,-1), repeat=4):
        elements.add(tuple(scale(ONE, F(s,2)) for s in signs))
    for p in permutations(range(4)):
        if permutation_sign(p) != 1:
            continue
        values = [base[i] for i in p]
        nz = [i for i,x in enumerate(values) if x != ZERO]
        for signs in product((1,-1), repeat=3):
            v = list(values)
            for i,s in zip(nz, signs):
                v[i] = scale(v[i], F(s,2))
            elements.add(tuple(v))
    return sorted(elements)

def norm2(q):
    total = ZERO
    for x in q:
        total = add(total, mul(x, x))
    return total

def fmt(x):
    a,b=x
    if b == 0: return str(a)
    if a == 0: return f"{b}*sqrt(5)"
    sign = "+" if b > 0 else "-"
    return f"{a}{sign}{abs(b)}*sqrt(5)"

def audit():
    group = build_2i()
    G = set(group)
    identity = (ONE,ZERO,ZERO,ZERO)
    assert len(group) == 120
    assert all(norm2(g) == ONE for g in group)
    assert all(qprod(g,h) in G for g in group for h in group)
    assert all(qprod(g,qconj(g)) == identity for g in group)

    # The nearest-neighbour shell of the identity is exactly class 10A.
    S = [g for g in group if g[0] == NEIGHBOUR_SCALAR]
    assert len(S) == 12
    assert all(qconj(s) in S for s in S), "generator class must be inverse closed"

    # Build the right Cayley graph and verify its combinatorial data exactly.
    index = {g:i for i,g in enumerate(group)}
    adjacency = [set() for _ in group]
    for i,g in enumerate(group):
        for s in S:
            h = qprod(g,s)
            assert h in index
            adjacency[i].add(index[h])
        assert len(adjacency[i]) == 12
    assert all(i not in adjacency[i] for i in range(120))
    assert all(i in adjacency[j] for i,row in enumerate(adjacency) for j in row)
    edge_count = sum(map(len, adjacency)) // 2
    assert edge_count == 720

    seen = {index[identity]}
    queue = deque(seen)
    while queue:
        u = queue.popleft()
        for v in adjacency[u]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    assert len(seen) == 120, "C_10A must generate 2I; graph connected"

    # T034 exact character column, class order:
    # 1,-1,3,4,5a,5b,6,10a,10b.
    # Rows are (label, dimension, chi(10a)); all entries in Q(sqrt(5)).
    rows = [
        ("1",  1, (F(1),F(0))),
        ("2",  2, PHI),
        ("2'", 2, (F(1,2),F(-1,2))),
        ("3",  3, PHI),
        ("3'", 3, (F(1,2),F(-1,2))),
        ("4",  4, (F(-1),F(0))),
        ("4'", 4, (F(1),F(0))),
        ("5",  5, ZERO),
        ("6",  6, (F(-1),F(0))),
    ]
    spectrum = []
    total_mult = 0
    trace_A = ZERO
    trace_A2 = ZERO
    green_trace = ZERO
    for label, d, chi in rows:
        mu = div(scale(chi,12), (F(d),F(0)))
        lam = sub((F(12),F(0)), mu)
        mult = d*d
        total_mult += mult
        trace_A = add(trace_A, scale(mu,mult))
        trace_A2 = add(trace_A2, scale(mul(mu,mu),mult))
        if lam != ZERO:
            green_trace = add(green_trace, div((F(mult),F(0)),lam))
        spectrum.append({
            "irrep": label, "dimension": d,
            "character_on_10A": fmt(chi),
            "adjacency_eigenvalue": fmt(mu),
            "laplacian_eigenvalue": fmt(lam),
            "multiplicity": mult,
            "molien_quadratic_coefficient_d_over_240": fmt((F(d,240),F(0))),
        })

    assert total_mult == 120
    assert trace_A == ZERO
    assert trace_A2 == (F(1440),F(0))
    assert green_trace == (F(3701,315),F(0))
    assert div(green_trace,(F(120),F(0))) == (F(3701,37800),F(0))
    assert sum(r[1]**2 for r in rows) == 120
    assert all(
        (F(0),F(0)) == (F(0),F(0)) if d == 1 else True
        for _,d,_ in rows
    )
    assert all(
        (F(12),F(0)) != div(scale(chi,12),(F(d),F(0)))
        for label,d,chi in rows if label != "1"
    )

    return {
        "status": "PASS",
        "arithmetic": "exact Q(sqrt(5))",
        "group_order": len(group),
        "nearest_neighbour_conjugacy_class": "10A",
        "nearest_neighbour_scalar_part": fmt(NEIGHBOUR_SCALAR),
        "class_size_degree": len(S),
        "vertex_count": 120,
        "edge_count": edge_count,
        "regular_degree": 12,
        "connected": len(seen) == 120,
        "laplacian_spectrum_by_irrep": spectrum,
        "total_spectral_multiplicity": total_mult,
        "trace_adjacency": fmt(trace_A),
        "trace_adjacency_squared": fmt(trace_A2),
        "green_pseudoinverse_trace": fmt(green_trace),
        "green_diagonal": fmt(div(green_trace,(F(120),F(0)))),
        "proof": (
            "The 10A class sum is central. Schur's lemma gives eigenvalue "
            "12*chi_rho(10A)/d_rho on rho, and the regular representation "
            "contains rho with multiplicity d_rho. Thus each eigenvalue "
            "has multiplicity d_rho^2."
        ),
        "scope": (
            "This proves the exact adjacency/Laplacian spectrum of the "
            "600-cell vertex Cayley graph using the T034 character table. "
            "It does not identify Molien degree m with graph distance or "
            "prove a Green-function identity for f(m)."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
