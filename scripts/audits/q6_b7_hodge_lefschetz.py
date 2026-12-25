#!/usr/bin/env python3
"""Exact Hodge/parity audit for Example 5.3 and Lefschetz traces on Q6.

The bipyramid calculation uses SymPy exact integer matrices. The Q6 part
uses exact combinatorial enumeration of oriented cells and the block-swap
involution; it combines those traces with the independently established
Betti numbers (1,0,111) to obtain the H^2 parity dimensions.
"""
from itertools import combinations
import sympy as sp

Q = (1, 6, 11, 8, 11, 6, 1)
QA = QB = 3


def bipyramid_matrices():
    d0 = sp.zeros(21, 9)
    d1 = sp.zeros(14, 21)
    # Vertex columns: A, B, v_0,...,v_6.
    # Edge order: e_i, a_i, b_i. Face order: U_i, L_i.
    for i in range(7):
        j = (i + 1) % 7
        d0[i, 2 + i] = -Q[j]
        d0[i, 2 + j] = Q[i]
        d0[7 + i, 0] = -Q[i]
        d0[7 + i, 2 + i] = QA
        d0[14 + i, 1] = -Q[i]
        d0[14 + i, 2 + i] = QB

        d1[i, i] = QA
        d1[i, 7 + i] = Q[j]
        d1[i, 7 + j] = -Q[i]
        d1[7 + i, i] = -QB
        d1[7 + i, 14 + i] = -Q[j]
        d1[7 + i, 14 + j] = Q[i]
    return d0, d1


def bipyramid_swap():
    # Pullback on oriented cellular bases:
    # A<->B; e_i fixed; a_i<->b_i; U_i<->-L_i.
    j0, j1, j2 = sp.zeros(9), sp.zeros(21), sp.zeros(14)
    j0[0, 1] = j0[1, 0] = 1
    for i in range(7):
        j0[2 + i, 2 + i] = 1
        j1[i, i] = 1
        j1[7 + i, 14 + i] = j1[14 + i, 7 + i] = 1
        j2[i, 7 + i] = j2[7 + i, i] = -1
    return j0, j1, j2


def audit_bipyramid():
    d0, d1 = bipyramid_matrices()
    j0, j1, j2 = bipyramid_swap()
    assert d1 * d0 == sp.zeros(14, 9)
    assert (d0.rank(), d1.rank()) == (8, 13)
    assert j0*j0 == sp.eye(9) and j1*j1 == sp.eye(21) and j2*j2 == sp.eye(14)
    assert d0*j0 == j1*d0
    assert d1*j1 == j2*d1

    deltas = (d0.T*d0, d0*d0.T + d1.T*d1, d1*d1.T)
    js = (j0, j1, j2)
    expected = ((8, 1), (14, 7), (7, 7))
    harmonic_signs = (1, None, -1)
    results = []
    for k, (delta, j, (dim_plus, dim_minus)) in enumerate(zip(deltas, js, expected)):
        assert delta == delta.T
        assert delta*j == j*delta
        assert (sp.eye(j.rows)+j).rank() == dim_plus
        assert (sp.eye(j.rows)-j).rank() == dim_minus
        assert j.rows-delta.rank() == (1 if k in (0, 2) else 0)
        ns = delta.nullspace()
        if ns:
            sign = harmonic_signs[k]
            assert sign in (-1, 1)
            for v in ns:
                assert j*v == sign*v
        results.append({"degree": k, "rank": delta.rank(), "harmonic_dim": len(ns),
                        "cochain_plus": dim_plus, "cochain_minus": dim_minus,
                        "harmonic_sign": harmonic_signs[k]})
    assert [x["harmonic_dim"] for x in results] == [1, 0, 1]
    return results


def swap6(x):
    left, right = x & 0b111, (x >> 3) & 0b111
    return right | (left << 3)


def cell_swap_trace(dim):
    """Trace on oriented dim-cells of the 6-cube under block swap.

    A cell is (base vertex, sorted free-coordinate tuple), with base bits zero
    on free coordinates and orientation given by increasing free coordinates.
    """
    trace = 0
    for free in combinations(range(6), dim):
        for base in range(64):
            if any((base >> i) & 1 for i in free):
                continue
            mapped_free = tuple(sorted((i + 3) % 6 for i in free))
            mapped_base = swap6(base)
            if mapped_free == free and mapped_base == base:
                perm = [(i + 3) % 6 for i in free]
                inversions = sum(perm[a] > perm[b]
                                 for a in range(dim) for b in range(a+1, dim))
                trace += -1 if inversions % 2 else 1
    return trace


def audit_q6_lefschetz():
    traces = tuple(cell_swap_trace(k) for k in range(3))
    assert traces == (8, 0, -12)
    lefschetz = traces[0] - traces[1] + traces[2]
    assert lefschetz == -4
    # Q6 is the 2-skeleton of the 6-cube: b0=1,b1=0,b2=111.
    # The swap is an involution, so H^2 splits into +/- eigenspaces.
    trace_h2 = lefschetz - 1
    assert trace_h2 == -5
    plus = (111 + trace_h2) // 2
    minus = (111 - trace_h2) // 2
    assert (plus, minus) == (53, 58)
    return {"cell_traces_C0_C1_C2": traces, "lefschetz": lefschetz,
            "trace_H2": trace_h2, "H2_plus": plus, "H2_minus": minus}


def main():
    print("B7 exact Hodge audit:", audit_bipyramid())
    print("Q6 exact Lefschetz audit:", audit_q6_lefschetz())
    print("STATUS: all exact assertions passed")


if __name__ == "__main__":
    main()
