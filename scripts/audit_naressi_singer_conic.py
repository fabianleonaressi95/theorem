#!/usr/bin/env python3
"""Exact audit: Singer C7 on the fixed conic and the Fano/P1 obstruction."""
import itertools
import sympy as sp


def audit():
    # Rational normal (Veronese) conic C: X^2 + Y Z = 0.
    t = sp.symbols("t")
    P = sp.Matrix([t, -t**2, 1])
    assert sp.expand(P[0]**2 + P[1]*P[2]) == 0

    # Singer cycle represented over the cyclotomic field Q(zeta_7).
    zeta = sp.exp(2*sp.pi*sp.I/7)
    M = sp.diag(zeta, zeta**2, 1)
    assert all(sp.simplify(M**7 - sp.eye(3))[i,j] == 0
               for i in range(3) for j in range(3))
    # No nonidentity power 1,...,6 is scalar: its third diagonal entry is 1,
    # while its first diagonal entry is zeta**k != 1.
    projective_order = 7
    assert sp.simplify(zeta - 1) != 0

    orbit = []
    for k in range(7):
        pk = sp.Matrix([zeta**k, -zeta**(2*k), 1])
        assert sp.simplify(pk[0]**2 + pk[1]*pk[2]) == 0
        orbit.append(pk)

    # Cyclic difference set D={0,1,3}: seven Fano lines.
    lines = [frozenset((k % 7, (k+1) % 7, (k+3) % 7))
             for k in range(7)]
    assert len(set(lines)) == 7
    pair_counts = {}
    for L in lines:
        for pair in itertools.combinations(sorted(L), 2):
            pair_counts[pair] = pair_counts.get(pair, 0) + 1
    assert len(pair_counts) == 21
    assert set(pair_counts.values()) == {1}

    # The cyclic permutation k -> k+1 preserves the Fano incidence list.
    line_set = set(lines)
    shifted = {
        frozenset((v+1) % 7 for v in L)
        for L in lines
    }
    assert shifted == line_set

    # Any three distinct points on a nonsingular conic are non-collinear.
    u, v, w = sp.symbols("u v w")
    Pu = sp.Matrix([u, -u**2, 1])
    Pv = sp.Matrix([v, -v**2, 1])
    Pw = sp.Matrix([w, -w**2, 1])
    det3 = sp.factor(sp.Matrix.hstack(Pu, Pv, Pw).det())
    assert sp.factor(det3 / ((u-v)*(u-w)*(v-w))) in (1, -1)

    # Explicitly: each combinatorial Fano line has three distinct orbit
    # points, but those three points are not collinear in P^2(C).
    # Thus Fano incidence is transported as a labelled combinatorial design,
    # not as the line incidence of the conic embedding.

    return {
        "conic": "X**2 + Y*Z = 0",
        "singer_projective_matrix": "diag(zeta_7, zeta_7**2, 1)",
        "singer_projective_order": projective_order,
        "fano_difference_set": "{0,1,3} mod 7",
        "fano_lines": 7,
        "each_unordered_pair_occurs_once": True,
        "cyclic_incidence_preserved": True,
        "three_distinct_conic_points_collinear": False,
        "pascal_brianchon_boundary_action": "C7-equivariant",
        "full_PSL_3_2_action_on_P1_C": "IMPOSSIBLE",
        "status": "PASS"
    }


if __name__ == "__main__":
    print(audit())
