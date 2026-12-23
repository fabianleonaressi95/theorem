#!/usr/bin/env python3
"""Exhaustive exact audit of strict Pappus/Desargues configurations in PG(2,2)."""
from __future__ import annotations
from itertools import combinations, permutations, product

POINTS = tuple(range(1, 8))

def join_line(p: int, q: int) -> frozenset[int]:
    if p == q:
        raise ValueError("join_line requires distinct Fano points")
    return frozenset((p, q, p ^ q))

def all_lines():
    return tuple(sorted({join_line(p, q) for p, q in combinations(POINTS, 2)},
                        key=lambda line: tuple(sorted(line))))

def collinear(a, b, c, lines):
    return frozenset((a, b, c)) in lines

def audit():
    lines = all_lines()
    line_set = set(lines)
    assert len(POINTS) == len(lines) == 7
    assert all(len(line) == 3 for line in lines)
    assert all(sum(p in line for line in lines) == 3 for p in POINTS)

    ordered_line_pairs = 0
    pappus_six_point_inputs = 0
    for first in lines:
        for second in lines:
            if first == second:
                continue
            ordered_line_pairs += 1
            assert len(first & second) == 1
            assert len(first | second) == 5
            if len(first | second) == 6:
                pappus_six_point_inputs += 1
    assert ordered_line_pairs == 42
    assert pappus_six_point_inputs == 0

    assignments = 0
    both_nondegenerate = 0
    strict_desargues_inputs = 0
    for center in POINTS:
        remaining = set(POINTS) - {center}
        rays = []
        while remaining:
            p = min(remaining)
            q = p ^ center
            assert q in remaining and q != p
            rays.append((p, q))
            remaining.remove(p)
            remaining.remove(q)
        assert len(rays) == 3
        for ordered_rays in permutations(rays):
            for choices in product((0, 1), repeat=3):
                A, B, C = (ray[choice]
                           for ray, choice in zip(ordered_rays, choices))
                Ap, Bp, Cp = (ray[1-choice]
                              for ray, choice in zip(ordered_rays, choices))
                assignments += 1
                first_ok = not collinear(A, B, C, line_set)
                second_ok = not collinear(Ap, Bp, Cp, line_set)
                if first_ok and second_ok:
                    both_nondegenerate += 1
                    side_pairs_distinct = all(
                        join_line(*left) != join_line(*right)
                        for left, right in (
                            ((A, B), (Ap, Bp)),
                            ((A, C), (Ap, Cp)),
                            ((B, C), (Bp, Cp)),
                        )
                    )
                    if side_pairs_distinct:
                        strict_desargues_inputs += 1

    assert assignments == 7 * 6 * 8 == 336
    assert both_nondegenerate == 0
    assert strict_desargues_inputs == 0
    return {
        "status": "PASS_FANO_STRICT_CONFIGURATION_BOUNDARY",
        "points": 7,
        "lines": 7,
        "ordered_distinct_line_pairs": ordered_line_pairs,
        "union_size_for_distinct_lines": 5,
        "six_distinct_point_pappus_inputs": pappus_six_point_inputs,
        "center_ray_endpoint_assignments": assignments,
        "assignments_with_both_triangles_nondegenerate": both_nondegenerate,
        "strict_seven_distinct_point_desargues_inputs": strict_desargues_inputs,
        "epistemic": {
            "fano_projective_plane_axioms": "EXACT_FINITE_CERTIFICATE",
            "strict_pappus_configuration_absence": "EXACT_FINITE_CERTIFICATE",
            "strict_afp_desargues_configuration_absence": "EXACT_FINITE_CERTIFICATE",
            "general_hessenberg_implication": "OPEN",
        },
    }

def main():
    for key, value in audit().items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()
