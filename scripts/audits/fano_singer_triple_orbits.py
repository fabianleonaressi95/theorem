#!/usr/bin/env python3
"""Exact classification of 3-subsets of F_8^* under the Singer 7-cycle.

A triple is a Fano line exactly when its vector sum in F_8 is zero.
The audit partitions all C(7,3)=35 triples into five Singer orbits.
It does not assign a metric meaning to the word 'anisotropic'.
"""

from itertools import combinations

# Elements of F_8 in the polynomial basis (1, alpha, alpha^2),
# alpha^3 = alpha + 1. Tuples are bit vectors over F_2.
def mul_alpha(x: tuple[int, int, int]) -> tuple[int, int, int]:
    x0, x1, x2 = x
    return (x2, x0 ^ x2, x1)


def add(x: tuple[int, int, int], y: tuple[int, int, int]) -> tuple[int, int, int]:
    return tuple(a ^ b for a, b in zip(x, y))


def main() -> None:
    powers = []
    x = (1, 0, 0)
    for _ in range(7):
        powers.append(x)
        x = mul_alpha(x)
    assert x == (1, 0, 0)
    assert len(set(powers)) == 7

    triples = set(combinations(range(7), 3))
    assert len(triples) == 35

    def singer_orbit(t: tuple[int, int, int]) -> set[tuple[int, int, int]]:
        return {
            tuple(sorted((i + k) % 7 for i in t))
            for k in range(7)
        }

    orbit_representatives = []
    unseen = set(triples)
    while unseen:
        representative = min(unseen)
        orbit = singer_orbit(representative)
        assert len(orbit) == 7
        assert orbit <= unseen
        unseen -= orbit
        orbit_representatives.append(representative)

    assert len(orbit_representatives) == 5
    assert not unseen

    line_representatives = []
    nonline_representatives = []
    for t in orbit_representatives:
        total = add(add(powers[t[0]], powers[t[1]]), powers[t[2]])
        if total == (0, 0, 0):
            line_representatives.append(t)
        else:
            nonline_representatives.append((t, total))

    assert len(line_representatives) == 1
    assert len(nonline_representatives) == 4
    assert sum(1 for t in triples
               if add(add(powers[t[0]], powers[t[1]]), powers[t[2]]) == (0, 0, 0)) == 7

    print("PASS: all 35 triples are partitioned into five Singer orbits of size 7")
    print(f"Fano-line orbit representative: {line_representatives[0]}")
    for t, total in nonline_representatives:
        print(f"non-line orbit representative: {t}; vector sum={total}")
    print("PASS: exactly 7 triples satisfy p_i + p_j + p_k = 0")
    print("PASS: the remaining 28 triples form four Singer orbits")
    print("LIMIT: 'anisotropic' requires a separately specified quadratic form or metric")


if __name__ == "__main__":
    main()
