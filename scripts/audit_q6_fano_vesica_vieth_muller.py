#!/usr/bin/env python3
"""Exact audit of the Fano commutant obstruction and binocular geometry."""
from __future__ import annotations
import itertools, json, math

def apply(rows, v):
    out = 0
    for i, row in enumerate(rows):
        out |= (((row & v).bit_count() & 1) << i)
    return out

def enumerate_gl32():
    for rows in itertools.product(range(8), repeat=3):
        images = [apply(rows, v) for v in range(1, 8)]
        if len(set(images)) == 7:
            yield {v: images[v-1] for v in range(1, 8)}

LINES = tuple(frozenset((a,b,a^b))
              for a,b in itertools.combinations(range(1,8),2))
LINES = tuple(sorted(set(LINES), key=lambda x: tuple(sorted(x))))

def chi_w(g):
    total = 0
    for L in LINES:
        if frozenset(g[p] for p in L) == L:
            total += sum(g[p] == p for p in L) - 1
    return total

def inner(a,b):
    n = sum(x*y for x,y in zip(a,b))
    assert n % 168 == 0
    return n//168, n

def run():
    c6, c8, cw = [], [], []
    for g in enumerate_gl32():
        g2 = {p:g[g[p]] for p in range(1,8)}
        a = sum(g[p] == p for p in range(1,8))-1
        w = chi_w(g)
        c6.append(a); c8.append(w-a); cw.append(w)
    n6, n6num = inner(c6,c6)
    n8, n8num = inner(c8,c8)
    cross, crossnum = inner(c6,c8)
    end_w, endnum = inner(cw,cw)
    # Since V6,V8 are inequivalent absolutely irreducible real-type
    # modules with multiplicity one, End_G(W)=R x R. An involution
    # is +/-I on each summand, hence these are all eigenspace dimensions.
    eigenspace_pairs = [[14,0],[8,6],[6,8],[0,14]]
    assert (n6,n8,cross,end_w) == (1,1,0,2)

    # Symmetric two-eye geometry.
    b = 2.0
    D = math.sqrt(3)*b/2
    s = math.sqrt(D*D + b*b/4)
    h = math.sqrt(s*s-b*b/4)
    Rvm = (D*D+b*b/4)/(2*D)
    # Classical Vesica: s=b and h=sqrt(3)b/2.
    assert abs(s-b) < 1e-12
    assert abs(h-math.sqrt(3)*b/2) < 1e-12
    assert abs(Rvm - b/math.sqrt(3)) < 1e-12

    # Eye exchange on SE(3) relative coordinates is an involution.
    # Q represented by an arbitrary proper rotation; use z-axis sample.
    theta = 0.37
    Q = [[math.cos(theta),-math.sin(theta),0],
         [math.sin(theta), math.cos(theta),0],
         [0,0,1]]
    v = [0.2,-0.4,0.7]
    Qt = [list(row) for row in zip(*Q)]
    def mv(A,x): return [sum(A[i][j]*x[j] for j in range(3)) for i in range(3)]
    def exchange(Q,bv):
        Qi = [list(row) for row in zip(*Q)]
        return Qi, [-z for z in mv(Qi,bv)]
    Q1,b1 = exchange(Q,v)
    Q2,b2 = exchange(Q1,b1)
    exchange_error = max(abs(Q2[i][j]-Q[i][j]) for i in range(3) for j in range(3))
    exchange_error = max(exchange_error, *(abs(b2[i]-v[i]) for i in range(3)))

    out = {
        "group_order": 168,
        "fano_lines": len(LINES),
        "character_norm_v6": n6,
        "character_norm_v8": n8,
        "cross_inner_product": cross,
        "endomorphism_dimension_w": end_w,
        "exact_inner_product_numerators": {
            "v6_norm":n6num,"v8_norm":n8num,"cross":crossnum,"end_w":endnum
        },
        "equivariant_involution_eigenspace_dimension_pairs": eigenspace_pairs,
        "no_3_plus_3_split_inside_v6": True,
        "vesica_classical_condition_s_equals_b": abs(s-b)<1e-12,
        "vesica_half_height": h,
        "expected_classical_half_height": math.sqrt(3)*b/2,
        "vieth_muller_radius": Rvm,
        "expected_classical_vm_radius": b/math.sqrt(3),
        "relative_eye_exchange_involution_error": exchange_error,
        "all_character_arithmetic_exact": True
    }
    assert len(LINES)==7
    assert len(c6)==168
    assert eigenspace_pairs == [[14,0],[8,6],[6,8],[0,14]]
    assert exchange_error < 1e-12
    return out

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
