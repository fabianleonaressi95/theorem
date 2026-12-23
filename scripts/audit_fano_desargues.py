#!/usr/bin/env python3
"""Exact finite audit of the Fano plane and Desargues configurations.

Standard library only. Run:
    python scripts/audit_fano_desargues.py

Points are the seven nonzero vectors of F_2^3, encoded by integers 1..7.
A projective line through distinct points a,b is {a,b,a XOR b}.
The Desargues enumeration states its admissibility conditions explicitly;
it is not a proof of Pappus => Desargues in arbitrary projective planes.
"""
from __future__ import annotations

import json
from itertools import combinations, permutations

POINTS = tuple(range(1, 8))


def line(a: int, b: int) -> frozenset[int]:
    if a == b:
        raise ValueError("A projective line needs two distinct points")
    return frozenset((a, b, a ^ b))


def collinear(a: int, b: int, c: int) -> bool:
    return (a ^ b ^ c) == 0


def label(point: int) -> str:
    return f"{point:03b}"


def main() -> None:
    lines = tuple(sorted(
        {line(a, b) for a, b in combinations(POINTS, 2)},
        key=lambda item: tuple(sorted(item)),
    ))
    assert len(lines) == 7
    assert all(len(item) == 3 for item in lines)

    incidences = sum(len(item) for item in lines)
    assert incidences == 21
    assert all(sum(point in item for item in lines) == 3 for point in POINTS)

    for a, b in combinations(POINTS, 2):
        containing = [item for item in lines if a in item and b in item]
        assert len(containing) == 1

    for first, second in combinations(lines, 2):
        assert len(first & second) == 1

    quadrangle = (1, 2, 4, 7)
    assert all(
        not collinear(*triple)
        for triple in combinations(quadrangle, 3)
    )

    triangles = tuple(
        triple for triple in permutations(POINTS, 3)
        if not collinear(*triple)
    )
    assert len(triangles) == 168

    configurations = 0
    axis_failures = 0
    repeated_axis_triples = 0
    center_on_a_vertex = 0
    proper_centers = 0

    for a, b, c in triangles:
        ab, bc, ca = line(a, b), line(b, c), line(c, a)

        for ap, bp, cp in triangles:
            if a == ap or b == bp or c == cp:
                continue

            apbp = line(ap, bp)
            bpcp = line(bp, cp)
            cpap = line(cp, ap)

            if ab == apbp or bc == bpcp or ca == cpap:
                continue

            xs = ab & apbp
            ys = bc & bpcp
            zs = ca & cpap
            assert len(xs) == len(ys) == len(zs) == 1
            x, y, z = next(iter(xs)), next(iter(ys)), next(iter(zs))

            for center in POINTS:
                if (
                    center in line(a, ap)
                    and center in line(b, bp)
                    and center in line(c, cp)
                ):
                    configurations += 1
                    if not collinear(x, y, z):
                        axis_failures += 1
                    if len({x, y, z}) != 3:
                        repeated_axis_triples += 1
                    if center in (a, b, c, ap, bp, cp):
                        center_on_a_vertex += 1
                    else:
                        proper_centers += 1

    assert configurations == 3024
    assert axis_failures == 0
    assert repeated_axis_triples == 0
    assert center_on_a_vertex == configurations
    assert proper_centers == 0

    result = {
        "status": "PASS",
        "arithmetic": "exact_exhaustive_finite_enumeration",
        "field": "F_2",
        "points": 7,
        "lines": 7,
        "incidences": incidences,
        "points_per_line": 3,
        "lines_per_point": 3,
        "unique_line_through_each_pair_of_points": True,
        "unique_intersection_for_each_pair_of_lines": True,
        "nondegenerate_quadrangle": [label(p) for p in quadrangle],
        "line_triples": [
            [label(p) for p in sorted(item)] for item in lines
        ],
        "ordered_noncollinear_triangles": len(triangles),
        "admissible_desargues_configurations": configurations,
        "axis_collinearity_failures": axis_failures,
        "axis_points_always_distinct": repeated_axis_triples == 0,
        "center_coincides_with_one_of_six_vertices_in_all_cases":
            center_on_a_vertex == configurations,
        "configurations_with_center_distinct_from_all_six_vertices":
            proper_centers,
        "scope": (
            "Exact finite certificate for the incidence conditions encoded "
            "above; not a proof of Pappus => Desargues in arbitrary "
            "projective planes."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
