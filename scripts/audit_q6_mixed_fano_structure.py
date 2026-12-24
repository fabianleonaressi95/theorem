#!/usr/bin/env python3
"""Exact audit of the 49 mixed Q6 states via the Fano plane.

Standard library only. Run:
    python scripts/audit_q6_mixed_fano_structure.py
This audit does not assert a canonical identification with cubical H_3.
"""
from __future__ import annotations
import json
from collections import Counter
from itertools import product

def rotate(v: int) -> int:
    return sum(((v >> i) & 1) << ((i + 1) % 3) for i in range(3))

def fano_lines():
    return sorted({tuple(sorted((u, v, u ^ v)))
                   for u in range(1, 8) for v in range(u + 1, 8)})

def determinant_bareiss(matrix):
    a = [row[:] for row in matrix]
    n, sign, previous = len(a), 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        pivot_value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot_value - a[i][k] * a[k][j]
                if numerator % previous:
                    raise AssertionError("Non-exact Bareiss division")
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot_value
    return sign * a[n - 1][n - 1]

def orbits(items, action):
    unseen, result = set(items), []
    while unseen:
        start, current, orbit = min(unseen), min(unseen), []
        for _ in range(3):
            orbit.append(current)
            current = action(current)
        if current != start:
            raise AssertionError("Action does not have order three")
        unique = tuple(dict.fromkeys(orbit))
        if len(unique) not in (1, 3):
            raise AssertionError("Unexpected orbit size")
        result.append(unique)
        unseen.difference_update(unique)
    return result

def main():
    points = tuple(range(1, 8))
    states = tuple(product(points, repeat=2))
    diagonal = tuple((u, u) for u in points)
    off = tuple((u, v) for u in points for v in points if u != v)
    lines = fano_lines()
    assert (len(states), len(diagonal), len(off), len(lines)) == (49, 7, 42, 7)

    line_of_pair, per_line = {}, Counter()
    for u, v in off:
        matches = [line for line in lines if u in line and v in line]
        if len(matches) != 1:
            raise AssertionError(f"Pair {(u, v)} lies on {len(matches)} lines")
        line_of_pair[(u, v)] = matches[0]
        per_line[matches[0]] += 1
    if set(per_line.values()) != {6}:
        raise AssertionError("Each line must contain six ordered pairs")

    incidence = [[int(p in line) for line in lines] for p in points]
    gram = [[sum(incidence[i][k] * incidence[j][k] for k in range(7))
             for j in range(7)] for i in range(7)]
    expected = [[3 if i == j else 1 for j in range(7)] for i in range(7)]
    if gram != expected:
        raise AssertionError("Incidence Gram identity failed")
    det = determinant_bareiss(incidence)
    if abs(det) != 24:
        raise AssertionError(f"Unexpected |det(B)|={abs(det)}")

    action = lambda state: (rotate(state[0]), rotate(state[1]))
    diagonal_orbits = orbits(diagonal, action)
    off_orbits = orbits(off, action)
    all_orbits = orbits(states, action)
    line_action = lambda line: tuple(sorted(rotate(x) for x in line))
    line_orbits = orbits(lines, line_action)
    if sorted(map(len, diagonal_orbits)) != [1, 3, 3]:
        raise AssertionError("Unexpected diagonal C3 orbits")
    if sorted(map(len, off_orbits)) != [3] * 14:
        raise AssertionError("Unexpected off-diagonal C3 orbits")
    if sorted(map(len, all_orbits)) != [1] + [3] * 16:
        raise AssertionError("Unexpected mixed-state C3 orbits")
    if sorted(map(len, line_orbits)) != [1, 3, 3]:
        raise AssertionError("Unexpected Fano-line C3 orbits")
    for pair, line in line_of_pair.items():
        if line_of_pair[action(pair)] != line_action(line):
            raise AssertionError("Pair-to-line map is not C3-equivariant")

    print(json.dumps({
        "status": "PASS",
        "arithmetic": "exact_integer",
        "mixed_states": 49,
        "diagonal_states": 7,
        "off_diagonal_states": 42,
        "decomposition": "49 = 7 + 42",
        "fano_points": 7,
        "fano_lines": 7,
        "ordered_off_diagonal_pairs_per_line": 6,
        "pair_to_unique_fano_line": True,
        "fano_incidence_gram": "2I + J",
        "absolute_fano_incidence_determinant": abs(det),
        "C3_orbits_diagonal": sorted(map(len, diagonal_orbits)),
        "C3_orbits_off_diagonal": sorted(map(len, off_orbits)),
        "C3_orbits_all_49": sorted(map(len, all_orbits)),
        "C3_orbits_fano_lines": sorted(map(len, line_orbits)),
        "pair_to_line_map_C3_equivariant": True,
        "scope_limit": "No canonical identification with ker(partial_3) or H_3 is asserted."
    }, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
