#!/usr/bin/env python3
"""Exact Cayley-Dickson octonion / Fano incidence audit for the Q6 programme.

All arithmetic is over Z (and therefore exact). This is an algebraic audit,
not a physical identification of Q6 states with particle or black-hole charges.
"""
from itertools import combinations
import json
import random

ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)


def qadd(x, y):
    return tuple(a + b for a, b in zip(x, y))


def qneg(x):
    return tuple(-a for a in x)


def qconj(x):
    return (x[0], -x[1], -x[2], -x[3])


def qmul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    # Hamilton product in coordinates (1,i,j,k).
    return (
        a*e - b*f - c*g - d*h,
        a*f + b*e + c*h - d*g,
        a*g - b*h + c*e + d*f,
        a*h + b*g - c*f + d*e,
    )


def oadd(x, y):
    return (qadd(x[0], y[0]), qadd(x[1], y[1]))


def oneg(x):
    return (qneg(x[0]), qneg(x[1]))


def oconj(x):
    return (qconj(x[0]), qneg(x[1]))


def omul(x, y):
    # Cayley-Dickson convention: (a,b)(c,d)=(ac-conj(d)b, da+b conj(c)).
    a, b = x
    c, d = y
    return (qadd(qmul(a, c), qneg(qmul(qconj(d), b))),
            qadd(qmul(d, a), qmul(b, qconj(c))))


def onorm(x):
    return sum(v*v for q in x for v in q)


def basis(i):
    """Octonion basis e_0,...,e_7; e_0 is the real unit."""
    coords = [0] * 8
    coords[i] = 1
    return ((coords[0], coords[1], coords[2], coords[3]),
            (coords[4], coords[5], coords[6], coords[7]))


def associator(x, y, z):
    return oadd(omul(omul(x, y), z), oneg(omul(x, omul(y, z))))


def audit():
    E = [basis(i) for i in range(8)]
    assert omul(E[0], E[0]) == E[0]
    assert all(omul(E[0], x) == x and omul(x, E[0]) == x for x in E)

    # Imaginary units square to -1 and anticommute pairwise.
    for i in range(1, 8):
        assert omul(E[i], E[i]) == oneg(E[0])
        for j in range(i + 1, 8):
            assert oadd(omul(E[i], E[j]), omul(E[j], E[i])) == ((0,0,0,0),(0,0,0,0))

    # Read the seven Fano lines from the nonzero basis product e_i e_j = +/- e_k.
    lines = set()
    oriented_products = []
    for i, j in combinations(range(1, 8), 2):
        p = omul(E[i], E[j])
        flat = p[0] + p[1]
        support = [k for k, value in enumerate(flat) if value]
        assert len(support) == 1 and abs(flat[support[0]]) == 1
        k = support[0]
        assert k not in (0, i, j)
        lines.add(tuple(sorted((i, j, k))))
        oriented_products.append([i, j, k, flat[k]])
    assert len(lines) == 7
    assert all(sum(p in L for L in lines) == 3 for p in range(1, 8))
    assert all(sum(a in L and b in L for L in lines) == 1
               for a, b in combinations(range(1, 8), 2))

    # Alternativity: associator(x,x,y)=(y,x,x)=0, checked on basis pairs.
    for x in E:
        for y in E:
            assert associator(x, x, y) == ((0,0,0,0),(0,0,0,0))
            assert associator(y, x, x) == ((0,0,0,0),(0,0,0,0))

    # Non-associativity is exhibited by an explicit exact basis triple.
    nonzero_associators = []
    for i in range(1, 8):
        for j in range(1, 8):
            for k in range(1, 8):
                if associator(E[i], E[j], E[k]) != ((0,0,0,0),(0,0,0,0)):
                    nonzero_associators.append([i, j, k])
    assert nonzero_associators

    # Composition norm: deterministic integer vectors, exact arithmetic.
    rng = random.Random(20261220)
    norm_checks = 0
    for _ in range(250):
        x = tuple(rng.randint(-2, 2) for _ in range(8))
        y = tuple(rng.randint(-2, 2) for _ in range(8))
        ox = (x[:4], x[4:])
        oy = (y[:4], y[4:])
        assert onorm(omul(ox, oy)) == onorm(ox) * onorm(oy)
        norm_checks += 1

    # Q6 bookkeeping: two independent F2^3 Singer sectors yield 1+7+7+49.
    q6_partition = [1, 7, 7, 49]
    assert sum(q6_partition) == 64

    # The E7 fundamental representation has dimension 56. 7x8 is only a
    # cardinality factorization here; no E7 action/intertwiner is constructed.
    e7_dimension = 56
    assert e7_dimension == 7 * 8

    return {
        "status": "PASS_Q6_FANO_OCTONION_EXACT",
        "octonions": {
            "construction": "Cayley-Dickson doubling of Hamilton quaternions",
            "integer_arithmetic": True,
            "imaginary_units": 7,
            "imaginary_units_square_minus_one": True,
            "pairwise_anticommuting": True,
            "fano_lines": [list(L) for L in sorted(lines)],
            "fano_steiner_axioms": True,
            "oriented_basis_products_i_j_k_sign": oriented_products,
            "alternativity_basis_checks": 8 * 8 * 2,
            "nonzero_associator_examples": nonzero_associators[:8],
            "norm_composition_checks": norm_checks
        },
        "q6": {
            "sector_partition": q6_partition,
            "total_states": 64,
            "status": "CARDINALITY_AND_ORBIT_BOOKKEEPING_ONLY"
        },
        "e7": {
            "fundamental_dimension": e7_dimension,
            "factorization_7_times_8": True,
            "representation_realization_on_q6": "OPEN",
            "black_hole_charge_identification": "NOT_CLAIMED"
        },
        "epistemic": {
            "cayley_dickson_products": "EXACT_CERTIFICATE",
            "fano_incidence_from_octonion_products": "EXACT_CERTIFICATE",
            "alternativity_on_basis": "EXACT_CERTIFICATE",
            "nonassociativity_witness": "EXACT_CERTIFICATE",
            "norm_composition_samples": "EXACT_CERTIFICATE",
            "q6_fano_octonion_intertwiner": "OPEN",
            "e7_equivariant_56_state_model": "OPEN",
            "physical_interpretation": "CONDITIONAL"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
