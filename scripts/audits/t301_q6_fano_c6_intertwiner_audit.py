#!/usr/bin/env python3
"""T301-E: exact Q6 / Fano point-line / C6-normalizer audit.

Python standard library only. Matrices are 3x3 over F_2, encoded by
three 3-bit rows. The two Q6 channels are interpreted as points and
covectors (lines), with the standard perfect pairing.
"""
from itertools import product
from collections import Counter


def apply(M, v):
    out = 0
    for i, row in enumerate(M):
        out |= ((row & v).bit_count() & 1) << i
    return out


def matmul(A, B):
    rows = []
    for row in A:
        rr = 0
        for j in range(3):
            if (row >> j) & 1:
                rr ^= B[j]
        rows.append(rr)
    return tuple(rows)


I3 = (1, 2, 4)


def inverse(A, group):
    for B in group:
        if matmul(A, B) == I3 and matmul(B, A) == I3:
            return B
    raise AssertionError("matrix is not invertible")


def transpose(A):
    return tuple(
        sum(((A[i] >> j) & 1) << i for i in range(3))
        for j in range(3)
    )


def power(A, n):
    out = I3
    for _ in range(n):
        out = matmul(out, A)
    return out


def dot(x, y):
    return (x & y).bit_count() & 1


def main():
    vectors = range(8)
    points = tuple(range(1, 8))
    covectors = tuple(range(1, 8))

    # Enumerate GL(3,2) by its faithful action on all eight vectors.
    gl = []
    for M in product(range(8), repeat=3):
        if len({apply(M, v) for v in vectors}) == 8:
            gl.append(tuple(M))
    assert len(gl) == 168
    orders = Counter()
    for M in gl:
        for n in range(1, 8):
            if power(M, n) == I3:
                orders[n] += 1
                break
    assert orders == Counter({1: 1, 2: 21, 3: 56, 4: 42, 7: 48})
    assert not any(n == 6 for n in orders)

    # Q6 = F_2^3 x F_2^3: exact 1+7+7+49 split.
    states = tuple(product(vectors, repeat=2))
    origin = [(L, R) for L, R in states if L == 0 and R == 0]
    left = [(L, R) for L, R in states if L != 0 and R == 0]
    right = [(L, R) for L, R in states if L == 0 and R != 0]
    mixed = [(L, R) for L, R in states if L != 0 and R != 0]
    assert (len(origin), len(left), len(right), len(mixed)) == (1, 7, 7, 49)

    # Interpret left as projective points, right as projective lines
    # (nonzero covectors), and mixed states as ordered point-line pairs.
    incidence = {(v, r): dot(v, r) == 0 for v in points for r in covectors}
    assert sum(incidence.values()) == 21
    assert sum(not flag for flag in incidence.values()) == 28
    assert all(sum(incidence[v, r] for r in covectors) == 3 for v in points)
    assert all(sum(incidence[v, r] for v in points) == 3 for r in covectors)

    # Every pair of points lies on exactly one line; equivalently the
    # Fano 2-(7,3,1) incidence matrix M has M M^T = 2I + J.
    line_points = {
        r: {v for v in points if dot(v, r) == 0}
        for r in covectors
    }
    assert all(len(line_points[r]) == 3 for r in covectors)
    pair_count = Counter()
    for r in covectors:
        line = sorted(line_points[r])
        for i in range(3):
            for j in range(i + 1, 3):
                pair_count[tuple((line[i], line[j]))] += 1
    assert len(pair_count) == 21 and set(pair_count.values()) == {1}

    # Contragradient GL action on points/covectors preserves incidence:
    # v -> g v, r -> g^{-T} r.
    for g in gl:
        git = transpose(inverse(g, gl))
        for v in points:
            for r in covectors:
                assert dot(apply(g, v), apply(git, r)) == dot(v, r)

    # Polarity delta swaps point and line labels and preserves incidence.
    for v in points:
        for r in covectors:
            assert dot(v, r) == dot(r, v)

    # Singer cycle: multiplication by u in F_8, u^3=u+1.
    A = (4, 5, 2)
    assert power(A, 7) == I3
    assert power(A, 1) != I3
    singer_orbit = [1]
    for _ in range(6):
        singer_orbit.append(apply(A, singer_orbit[-1]))
    assert singer_orbit == [1, 2, 4, 3, 6, 7, 5]
    powers = {k: power(A, k) for k in range(7)}

    # Full incidence group used here is GL(3,2) plus its polarity coset.
    # A collineation g conjugates A to gAg^-1.
    # A duality g*delta conjugates A to g A^{-T} g^-1.
    A_dual = transpose(inverse(A, gl))
    normalizer_counts = {}
    for kind in ("collineation", "duality"):
        for k in range(1, 7):
            count = 0
            target = powers[k]
            for g in gl:
                source = A if kind == "collineation" else A_dual
                conjugate = matmul(matmul(g, source), inverse(g, gl))
                if conjugate == target:
                    count += 1
            normalizer_counts[(kind, k)] = count

    expected = {
        ("collineation", 1): 7,
        ("collineation", 2): 7,
        ("collineation", 3): 0,
        ("collineation", 4): 7,
        ("collineation", 5): 0,
        ("collineation", 6): 0,
        ("duality", 1): 0,
        ("duality", 2): 0,
        ("duality", 3): 7,
        ("duality", 4): 0,
        ("duality", 5): 7,
        ("duality", 6): 7,
    }
    assert normalizer_counts == expected
    assert sum(normalizer_counts.values()) == 42
    assert all(
        normalizer_counts[("collineation", k)] +
        normalizer_counts[("duality", k)] == 7
        for k in range(1, 7)
    )

    print("T301-E exact Q6/Fano/C6 audit: PASS")
    print("GL(3,2) order: 168; element-order counts: {1:1,2:21,3:56,4:42,7:48}")
    print("Q6 split: 1 + 7 points + 7 lines + 49 ordered point-line pairs")
    print("Fano mixed sector: 21 incident + 28 nonincident pairs")
    print("Incidence degrees: 3 on each 7-state channel")
    print("Singer orbit: 1,2,4,3,6,7,5 (all seven nonzero F_8 vectors)")
    print("Singer normalizer in collineations: 21 = 7*3")
    print("Singer normalizer with dualities: 42 = 7*6")
    print("C6 multipliers 1,2,4 are collineations; 3,5,6 are dualities")


if __name__ == "__main__":
    main()
