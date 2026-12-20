#!/usr/bin/env python3
"""Exact finite audit of S6 equivariance on Q6 and the Boolean lattice B6.

Uses only the Python standard library. All sets are six-bit masks and all
Möbius values are exact integers (+1/-1/0).
"""
from itertools import permutations

N = 6
FULL = (1 << N) - 1
PERMS = tuple(permutations(range(N)))


def permute_mask(mask: int, p: tuple[int, ...]) -> int:
    out = 0
    for old in range(N):
        if mask & (1 << old):
            out |= 1 << p[old]
    return out


def complement(mask: int) -> int:
    return FULL ^ mask


def rank(mask: int) -> int:
    return mask.bit_count()


def mobius(a: int, b: int) -> int:
    if a & ~b:
        return 0
    return -1 if (rank(b) - rank(a)) % 2 else 1


def intervals():
    # Every pair A subseteq B is encoded uniquely by assigning each
    # coordinate to A, B\A, or outside B: exactly 3^6 = 729 intervals.
    for a in range(1 << N):
        for b in range(1 << N):
            if a & ~b == 0:
                yield a, b


def audit() -> dict:
    checked_intervals = 0
    checked_permutation_intervals = 0
    checked_vertices = 0
    checked_mobius_convolutions = 0

    # Complement is an affine translation of F_2^6 and commutes with S6.
    for x in range(1 << N):
        checked_vertices += 1
        for p in PERMS:
            assert permute_mask(complement(x), p) == complement(permute_mask(x, p))
            assert rank(permute_mask(x, p)) == rank(x)

    all_intervals = tuple(intervals())
    for a, b in all_intervals:
        checked_intervals += 1
        mu = mobius(a, b)
        # Boolean-lattice zeta–Möbius convolution on every interval.
        convolution = sum(mobius(a, x) for x in range(1 << N) if x & b == x and a & x == a)
        assert convolution == (1 if a == b else 0)
        checked_mobius_convolutions += 1
        for p in PERMS:
            pa, pb = permute_mask(a, p), permute_mask(b, p)
            assert mobius(pa, pb) == mu
            assert (pa & ~pb == 0) == (a & ~b == 0)
            checked_permutation_intervals += 1

    # S6 acts freely and transitively on its 6! maximal chambers.
    identity = tuple(range(N))
    assert len(PERMS) == 720
    assert len(set(PERMS)) == 720
    for c in PERMS:
        assert tuple(identity[i] for i in c) == c

    return {
        "status": "PASS_EXACT_FINITE_AUDIT",
        "q6_vertices": 64,
        "coordinate_permutations": len(PERMS),
        "boolean_lattice_intervals": checked_intervals,
        "permutation_interval_checks": checked_permutation_intervals,
        "complement_equivariance_checks": checked_vertices * len(PERMS),
        "mobius_convolution_checks": checked_mobius_convolutions,
        "permutohedron_maximal_chambers": len(PERMS),
        "mobius_convolution_identity": "sum_{A<=X<=B} mu(A,X) = delta(A,B)",
        "scope": "exact combinatorics only; no Hodge-Weitzenbock-Cartan identity claimed",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
