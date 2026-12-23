#!/usr/bin/env python3
"""T311 exact Jessen/Kabai normal-axis audit; Python standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product, combinations
from math import isqrt


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm2(a):
    return dot(a, a)


def canonical_axis(v):
    """Choose one of v and -v by making the first nonzero entry positive."""
    first = next(x for x in v if x)
    return v if first > 0 else tuple(-x for x in v)


def jessen_vertices():
    out = set()
    for p in set(permutations((2, 1, 0))):
        for s2, s1 in product((-1, 1), repeat=2):
            v = tuple(s2 * x if x == 2 else s1 * x if x == 1 else 0 for x in p)
            out.add(v)
    return out


def kabai_normals():
    return {
        (1, 1, 1),
        (1, -1, -1),
        (-1, 1, -1),
        (-1, -1, 1),
    }


def gram_distribution(axes):
    counts = Counter()
    for a, b in combinations(sorted(axes), 2):
        numerator = abs(dot(a, b))
        denominator = isqrt(norm2(a) * norm2(b))
        assert denominator * denominator == norm2(a) * norm2(b)
        counts[Fraction(numerator, denominator)] += 1
    return counts


def main():
    vertices = jessen_vertices()
    assert len(vertices) == 24
    assert all(norm2(v) == 5 for v in vertices)
    j_axes = {canonical_axis(v) for v in vertices}
    assert len(j_axes) == 12

    k_normals = kabai_normals()
    assert len(k_normals) == 4
    assert all(norm2(v) == 3 for v in k_normals)
    k_axes = {canonical_axis(v) for v in k_normals}
    assert len(k_axes) == 4

    j_gram = gram_distribution(j_axes)
    k_gram = gram_distribution(k_axes)
    assert sum(j_gram.values()) == 66
    assert sum(k_gram.values()) == 6
    assert set(k_gram) == {Fraction(1, 3)}

    print("T311 Jessen/Kabai exact normal-axis audit: PASS")
    print(f"Jessen vertices={len(vertices)}, axes={len(j_axes)}, axis-pairs=66")
    print("Jessen |normalized dot| distribution:")
    for value, multiplicity in sorted(j_gram.items()):
        print(f"  {value}: {multiplicity}")
    print(f"Kabai normals={len(k_normals)}, axes={len(k_axes)}, axis-pairs=6")
    print("Kabai |normalized dot| distribution:")
    for value, multiplicity in sorted(k_gram.items()):
        print(f"  {value}: {multiplicity}")
    print("Complete circle-family cardinalities: Jessen=24, Kabai=8")
    print("Conclusion: no bijection of complete circle families.")


if __name__ == "__main__":
    main()
