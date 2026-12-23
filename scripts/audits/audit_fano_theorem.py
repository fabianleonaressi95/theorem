#!/usr/bin/env python3
"""Exact finite audit of the diagonal-point theorem in the Fano plane."""

from itertools import combinations


POINTS = tuple(range(1, 8))


def line_through(p: int, q: int) -> frozenset[int]:
    if p == q:
        raise ValueError("two distinct points are required")
    return frozenset((p, q, p ^ q))


def intersection_of_lines(line_a: frozenset[int], line_b: frozenset[int]) -> int:
    common = line_a & line_b
    if len(common) != 1:
        raise ValueError(f"expected a unique intersection, got {sorted(common)}")
    return next(iter(common))


def is_complete_quadrangle(points: tuple[int, ...]) -> bool:
    if len(points) != 4 or len(set(points)) != 4:
        return False
    return all(
        len(line_through(a, b) & set(points)) == 2
        for a, b in combinations(points, 2)
    )


def diagonal_points(a: int, b: int, c: int, d: int) -> tuple[int, int, int]:
    x = intersection_of_lines(line_through(a, b), line_through(c, d))
    y = intersection_of_lines(line_through(a, c), line_through(b, d))
    z = intersection_of_lines(line_through(a, d), line_through(b, c))
    return x, y, z


def audit() -> dict[str, int]:
    lines = {line_through(p, q) for p, q in combinations(POINTS, 2)}
    assert len(lines) == 7
    assert all(len(line) == 3 for line in lines)
    assert all(sum(p in line for line in lines) == 3 for p in POINTS)

    quadrangles = [
        quad for quad in combinations(POINTS, 4)
        if is_complete_quadrangle(quad)
    ]
    assert len(quadrangles) == 7

    for quad in quadrangles:
        x, y, z = diagonal_points(*quad)
        assert len({x, y, z}) == 3
        assert z in line_through(x, y)

    # In the normalized coordinate quadrangle, det([[1,1,0],[1,0,1],[0,1,1]])=-2.
    determinant_mod_2 = (-2) % 2
    determinant_mod_3 = (-2) % 3
    assert determinant_mod_2 == 0
    assert determinant_mod_3 != 0

    return {
        "points": len(POINTS),
        "lines": len(lines),
        "complete_quadrangles": len(quadrangles),
        "diagonal_collinearity_checks": len(quadrangles),
        "determinant_mod_2": determinant_mod_2,
        "determinant_mod_3": determinant_mod_3,
    }


if __name__ == "__main__":
    result = audit()
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS: every complete quadrangle in PG(2,2) has collinear diagonal points")
