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

    # Permutation characters of the two GL(3,2)-orbits on point-line pairs.
    # A covector is fixed by g precisely when it is fixed by g^{-T}.
    def element_order(g):
        for n in range(1, 8):
            if power(g, n) == I3:
                return n
        raise AssertionError("unexpected element order")

    orbit_representatives = {}
    for n in (1, 2, 4, 3, 7):
        orbit_representatives[n] = next(g for g in gl if element_order(g) == n)

    fixed_pair_counts = {}
    for n, g in orbit_representatives.items():
        g_cov = transpose(inverse(g, gl))
        fixed_points = [v for v in points if apply(g, v) == v]
        fixed_covectors = [r for r in covectors if apply(g_cov, r) == r]
        fixed_flags = sum(dot(v, r) == 0
                          for v in fixed_points for r in fixed_covectors)
        fixed_nonflags = sum(dot(v, r) == 1
                             for v in fixed_points for r in fixed_covectors)
        fixed_pair_counts[n] = (fixed_flags, fixed_nonflags)

    assert fixed_pair_counts == {
        1: (21, 28), 2: (5, 4), 4: (1, 0), 3: (0, 1), 7: (0, 0)
    }

    # Character inner products, using the ordinary irreducible character
    # table of PSL(3,2) ~= PSL(2,7). Class order is 1,2,4,3,7a,7b.
    # The two degree-3 characters are conjugate; their order-7 values do
    # not contribute because both orbit characters vanish on order 7.
    class_sizes = (1, 21, 42, 56, 24, 24)
    flag_character = (21, 5, 1, 0, 0, 0)
    nonflag_character = (28, 4, 0, 1, 0, 0)
    irreducibles = {
        "1":  (1, 1, 1, 1, 1, 1),
        "3a": (3, -1, 1, 0, 0, 0),
        "3b": (3, -1, 1, 0, 0, 0),
        "6":  (6, 2, 0, 0, -1, -1),
        "7":  (7, -1, -1, 1, 0, 0),
        "8":  (8, 0, 0, -1, 1, 1),
    }

    def multiplicity(perm_character, irreducible):
        numerator = sum(class_sizes[i] * perm_character[i] * irreducible[i]
                        for i in range(6))
        assert numerator % 168 == 0
        return numerator // 168

    flag_decomposition = {
        name: multiplicity(flag_character, chi)
        for name, chi in irreducibles.items()
    }
    nonflag_decomposition = {
        name: multiplicity(nonflag_character, chi)
        for name, chi in irreducibles.items()
    }
    assert flag_decomposition == {
        "1": 1, "3a": 0, "3b": 0, "6": 2, "7": 0, "8": 1
    }
    assert nonflag_decomposition == {
        "1": 1, "3a": 0, "3b": 0, "6": 2, "7": 1, "8": 1
    }

    # The point permutation character is 1 + chi_6; hence the full
    # 49-state point-line module has decomposition 2*1 + 4*6 + 7 + 2*8.
    point_character = (7, 3, 1, 1, 0, 0)
    point_decomposition = {
        name: multiplicity(point_character, chi)
        for name, chi in irreducibles.items()
    }
    assert point_decomposition == {
        "1": 1, "3a": 0, "3b": 0, "6": 1, "7": 0, "8": 0
    }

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
    print("Fixed pair characters by element order (flags, nonflags):")
    print("  order 1:(21,28), 2:(5,4), 4:(1,0), 3:(0,1), 7:(0,0)")
    print("Complex permutation modules:")
    print("  points/lines: 1 + 6")
    print("  incident flags: 1 + 2*6 + 8")
    print("  nonincident pairs: 1 + 2*6 + 7 + 8")
    print("  all 49 pairs: 2*1 + 4*6 + 7 + 2*8")
    print("Incidence degrees: 3 on each 7-state channel")
    print("Singer orbit: 1,2,4,3,6,7,5 (all seven nonzero F_8 vectors)")
    print("Singer normalizer in collineations: 21 = 7*3")
    print("Singer normalizer with dualities: 42 = 7*6")
    print("C6 multipliers 1,2,4 are collineations; 3,5,6 are dualities")


if __name__ == "__main__":
    main()
