#!/usr/bin/env python3
"""T313: exact incidence audit for rational plane sections of a sphere.

Input is a JSON transcription of source equations. Standard library only;
all arithmetic and comparisons use fractions.Fraction.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def Q(value):
    return Fraction(str(value))


def vec(values):
    result = tuple(Q(x) for x in values)
    if len(result) != 3:
        raise ValueError("each normal must have exactly three coordinates")
    if all(x == 0 for x in result):
        raise ValueError("a plane normal cannot be zero")
    return result


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), Fraction(0))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def parse_model(data):
    radius_sq = Q(data["sphere_radius_sq"])
    if radius_sq <= 0:
        raise ValueError("sphere_radius_sq must be positive")
    sections = []
    seen = set()
    for raw in data["sections"]:
        label = str(raw["id"])
        if label in seen:
            raise ValueError(f"duplicate section id: {label}")
        seen.add(label)
        normal = vec(raw["normal"])
        offset = Q(raw["offset"])
        if offset * offset >= radius_sq * dot(normal, normal):
            raise ValueError(f"section {label} is not a nondegenerate circle on the sphere")
        sections.append((label, normal, offset))
    return radius_sq, sections


def parallel_relation(n, d, m, e):
    """Return 'coincident' or 'disjoint' for parallel plane equations."""
    k = next(i for i, x in enumerate(n) if x != 0)
    scale = m[k] / n[k]
    if all(m[i] == scale * n[i] for i in range(3)) and e == scale * d:
        return "coincident"
    return "disjoint"


def pair_relation(radius_sq, first, second):
    _, n, d = first
    _, m, e = second
    if all(x == 0 for x in cross(n, m)):
        return parallel_relation(n, d, m, e)

    nn = dot(n, n)
    mm = dot(m, m)
    nm = dot(n, m)
    denominator = nn * mm - nm * nm
    numerator = d * d * mm - 2 * d * e * nm + e * e * nn
    q = numerator / denominator

    if q < radius_sq:
        return "two_points"
    if q == radius_sq:
        return "tangent"
    return "disjoint"


def audit(radius_sq, sections):
    result = {
        "section_count": len(sections),
        "two_point_intersections": [],
        "tangencies": [],
        "disjoint_pairs": [],
        "coincident_pairs": [],
        "degrees": {label: 0 for label, _, _ in sections},
    }
    for i, first in enumerate(sections):
        for second in sections[i + 1:]:
            a, b = first[0], second[0]
            relation = pair_relation(radius_sq, first, second)
            target = {
                "two_points": "two_point_intersections",
                "tangent": "tangencies",
                "disjoint": "disjoint_pairs",
                "coincident": "coincident_pairs",
            }[relation]
            result[target].append([a, b])
            if relation == "two_points":
                result["degrees"][a] += 1
                result["degrees"][b] += 1
    result["edge_count"] = len(result["two_point_intersections"])
    result["degree_sequence"] = sorted(result["degrees"].values())
    return result


def self_test():
    normals = (
        (1, 1, 1),
        (1, -1, -1),
        (-1, 1, -1),
        (-1, -1, 1),
    )
    sections = []
    for i, normal in enumerate(normals, 1):
        for sign in (1, -1):
            sections.append((f"u{i}_{sign:+d}", vec(normal), Fraction(sign)))
    result = audit(Fraction(3), sections)
    assert result["section_count"] == 8
    assert result["edge_count"] == 24
    assert result["degree_sequence"] == [6] * 8
    assert len(result["disjoint_pairs"]) == 4
    assert not result["tangencies"]
    assert not result["coincident_pairs"]
    print("T313 utility self-test: PASS (T308 rational candidate only)")
    print("vertices=8 edges=24 degree_sequence=[6,6,6,6,6,6,6,6]")
    print("complement=4 disjoint pairs; target graph=K_{2,2,2,2}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON file with sphere and plane sections")
    parser.add_argument("--self-test", action="store_true",
                        help="test the T308 candidate equations only")
    args = parser.parse_args()

    if args.self_test:
        self_test()
        return
    if not args.input:
        parser.error("provide an input JSON file or use --self-test")

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    radius_sq, sections = parse_model(data)
    print(json.dumps(audit(radius_sq, sections), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
