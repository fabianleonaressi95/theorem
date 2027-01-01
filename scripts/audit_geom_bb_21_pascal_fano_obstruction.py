#!/usr/bin/env python3
"""Exact finite audit for the Pascal 6-cap / Fano-plane obstruction."""

from itertools import combinations


def fano_points():
    return tuple(range(1, 8))


def fano_lines():
    lines = set()
    for a, b in combinations(fano_points(), 2):
        c = a ^ b
        lines.add(tuple(sorted((a, b, c))))
    return tuple(sorted(lines))


def main():
    points = fano_points()
    lines = fano_lines()
    assert len(points) == 7
    assert len(lines) == 7
    assert all(len(line) == 3 for line in lines)

    pair_counts = {}
    for line in lines:
        for pair in combinations(line, 2):
            pair_counts[pair] = pair_counts.get(pair, 0) + 1
    assert len(pair_counts) == 21
    assert set(pair_counts.values()) == {1}

    six_subsets = tuple(combinations(points, 6))
    assert len(six_subsets) == 7
    cap_subsets = []
    line_containing_counts = []
    for subset in six_subsets:
        subset_set = set(subset)
        contained = [line for line in lines if set(line) <= subset_set]
        line_containing_counts.append(len(contained))
        if not contained:
            cap_subsets.append(subset)
    assert not cap_subsets
    assert min(line_containing_counts) >= 3

    # Six source points in general position determine 15 distinct joining
    # lines. Fano has only seven lines, so an incidence-preserving injection
    # of a 6-cap is impossible.
    assert len(tuple(combinations(range(6), 2))) == 15
    assert 15 > len(lines)

    print("GEOM-BB-21 exact finite audit: PASS")
    print(f"Fano points: {len(points)}")
    print(f"Fano lines: {len(lines)}")
    print(f"point-pairs uniquely covered: {len(pair_counts)}")
    print(f"six-point subsets checked: {len(six_subsets)}")
    print(f"six-point caps found: {len(cap_subsets)}")
    print(f"minimum Fano lines contained in a six-set: {min(line_containing_counts)}")
    print("Pascal 6-cap -> Fano point injection: IMPOSSIBLE (15 > 7)")


if __name__ == "__main__":
    main()
