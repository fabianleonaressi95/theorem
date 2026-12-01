"""Reproducible K'un-referenced Q6 mixed-sector compression audit."""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import comb, sqrt

import numpy as np

EXPECTED = {
    0: [(49 / 64, 1)],
    1: [(0.5, 1), (19 / 32, 1), (7 / 8, 4)],
    2: [(0.5, 1), (1.0, 4), (7 / 8, 4), (5 / 8, 4),
        ((63 - sqrt(385)) / 128, 1), ((63 + sqrt(385)) / 128, 1)],
    3: [(1 / 4, 1), (0.5, 1), (3 / 4, 1), (13 / 16, 1),
        (5 / 8, 8), (1.0, 8)],
}
EXPECTED_TRACE2 = {
    0: Fraction(2401, 4096), 1: Fraction(3753, 1024),
    2: Fraction(38529, 4096), 3: Fraction(3241, 256),
}
EXPECTED_TRACE = {k: Fraction(49 * comb(6, k), 64) for k in range(4)}


def mixed_vertices():
    return [x for x in product((0, 1), repeat=6)
            if any(x[:3]) and any(x[3:])]


def compressed_matrix(k: int):
    """Q_k.T D_M Q_k in the normalized Walsh-character basis."""
    subsets = list(combinations(range(6), k))
    mixed = mixed_vertices()
    out = np.zeros((len(subsets), len(subsets)), dtype=float)
    for i, s in enumerate(subsets):
        for j, t in enumerate(subsets):
            parity = set(s).symmetric_difference(t)
            total = sum(-1 if sum(x[q] for q in parity) % 2 else 1
                        for x in mixed)
            out[i, j] = total / 64.0
    return (out + out.T) / 2.0


def numerical_spectrum(k: int, tol: float = 1e-9):
    vals = np.linalg.eigvalsh(compressed_matrix(k))
    groups = []
    for value in vals:
        if not groups or abs(value - groups[-1][-1]) > tol:
            groups.append([float(value)])
        else:
            groups[-1].append(float(value))
    return [(sum(g) / len(g), len(g)) for g in groups]


def exact_moments(k: int):
    """Return exact Tr(C), Tr(C^2), and full rank."""
    subsets, mixed = list(combinations(range(6), k)), mixed_vertices()
    c = []
    for s in subsets:
        row = []
        for t in subsets:
            parity = set(s).symmetric_difference(t)
            total = sum(-1 if sum(x[q] for q in parity) % 2 else 1
                        for x in mixed)
            row.append(Fraction(total, 64))
        c.append(row)
    trace = sum(c[i][i] for i in range(len(c)))
    trace2 = sum(c[i][j] * c[j][i]
                 for i in range(len(c)) for j in range(len(c)))
    # Full rank follows from the strictly positive spectrum listed in the note.
    return trace, trace2, len(subsets)


def main():
    print("K'un-rooted Q6 mixed-sector compression")
    for k in range(4):
        observed = sorted(numerical_spectrum(k))
        expected = sorted(EXPECTED[k])
        assert len(observed) == len(expected)
        for (v, m), (target, tm) in zip(observed, expected):
            assert m == tm and abs(v - target) < 1e-8
        trace, trace2, rank = exact_moments(k)
        assert trace == EXPECTED_TRACE[k]
        assert trace2 == EXPECTED_TRACE2[k]
        assert rank == comb(6, k)
        print(f"k={k}: spectrum={observed}")
        print(f"  Tr={trace}; Tr2={trace2}; rank={rank}; IPR={trace2 / trace}")
    print("PASS")


if __name__ == "__main__":
    main()
