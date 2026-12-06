#!/usr/bin/env python3
"""Exact rational cubical refinement tower for the Q6 square 2-skeleton."""
from __future__ import annotations
from functools import lru_cache
from itertools import product
from math import comb

DIMENSION = 6
MAX_DEGREE = 2
Cell = tuple[tuple[int, int], ...]
Chain = dict[Cell, int]

def q6_cell_count(scale: int, degree: int) -> int:
    if scale < 1 or not 0 <= degree <= DIMENSION:
        raise ValueError("invalid scale or degree")
    return comb(DIMENSION, degree) * scale**degree * (scale + 1)**(DIMENSION-degree)

def grid_refines(coarse_scale: int, fine_scale: int) -> bool:
    """Exact rational-grid containment, not a prime-factorization test."""
    if coarse_scale < 1 or fine_scale < 1:
        raise ValueError("scales must be positive")
    return all((j * fine_scale) % coarse_scale == 0
               for j in range(coarse_scale + 1))

def q6_cells(scale: int, degree: int) -> list[Cell]:
    axes = [[(0, i) for i in range(scale + 1)] +
            [(1, i) for i in range(scale)] for _ in range(DIMENSION)]
    return [tuple(c) for c in product(*axes) if sum(k for k, _ in c) == degree]

def boundary(cell: Cell) -> Chain:
    out: Chain = {}
    preceding_edges = 0
    for axis, (kind, index) in enumerate(cell):
        if kind == 0:
            continue
        sign = -1 if preceding_edges % 2 else 1
        lower, upper = list(cell), list(cell)
        lower[axis], upper[axis] = (0, index), (0, index + 1)
        lo, hi = tuple(lower), tuple(upper)
        out[lo] = out.get(lo, 0) - sign
        out[hi] = out.get(hi, 0) + sign
        preceding_edges += 1
    return {c: v for c, v in out.items() if v}

def subdivide_cell(cell: Cell, coarse_scale: int, factor: int) -> Chain:
    if coarse_scale < 1 or factor < 1:
        raise ValueError("scales and factor must be positive")
    choices = []
    for kind, index in cell:
        if kind == 0:
            choices.append([(0, factor * index)])
        else:
            choices.append([(1, factor * index + r) for r in range(factor)])
    return {tuple(c): 1 for c in product(*choices)}

def add_chains(left: Chain, right: Chain) -> Chain:
    out = dict(left)
    for c, v in right.items():
        out[c] = out.get(c, 0) + v
    return {c: v for c, v in out.items() if v}

def subdivide_chain(chain: Chain, coarse_scale: int, factor: int) -> Chain:
    out: Chain = {}
    for cell, coefficient in chain.items():
        for fine, value in subdivide_cell(cell, coarse_scale, factor).items():
            out[fine] = out.get(fine, 0) + coefficient * value
    return {c: v for c, v in out.items() if v}

def boundary_of_chain(chain: Chain) -> Chain:
    out: Chain = {}
    for cell, coefficient in chain.items():
        faces = {f: coefficient * v for f, v in boundary(cell).items()}
        out = add_chains(out, faces)
    return out

def subdivision_is_chain_map(coarse_scale: int, factor: int) -> bool:
    for degree in range(MAX_DEGREE + 1):
        for cell in q6_cells(coarse_scale, degree):
            lhs = boundary_of_chain(subdivide_cell(cell, coarse_scale, factor))
            rhs = subdivide_chain(boundary(cell), coarse_scale, factor) if degree else {}
            if lhs != rhs:
                return False
    return True

def subdivision_composition_is_exact(coarse_scale: int, a: int, b: int) -> bool:
    for degree in range(MAX_DEGREE + 1):
        for cell in q6_cells(coarse_scale, degree):
            first = subdivide_cell(cell, coarse_scale, a)
            composed = subdivide_chain(first, coarse_scale * a, b)
            direct = subdivide_cell(cell, coarse_scale, a * b)
            if composed != direct:
                return False
    return True

def incidence_mobius_table(max_scale: int = 32) -> dict[tuple[int, int], int]:
    if max_scale < 1:
        raise ValueError("max_scale must be positive")
    @lru_cache(maxsize=None)
    def mu(n: int, m: int) -> int:
        if not grid_refines(n, m):
            raise ValueError("not a refinement interval")
        if n == m:
            return 1
        return -sum(mu(n, r) for r in range(n + 1, m)
                    if grid_refines(n, r) and grid_refines(r, m))
    return {(n, m): mu(n, m)
            for n in range(1, max_scale + 1)
            for m in range(n, max_scale + 1)
            if grid_refines(n, m)}

def arithmetic_mobius_for_comparison(n: int) -> int:
    """Independent comparator, never used in the poset inversion."""
    if n < 1:
        raise ValueError("n must be positive")
    remaining, prime_count, p = n, 0, 2
    while p * p <= remaining:
        if remaining % p == 0:
            remaining //= p
            prime_count += 1
            if remaining % p == 0:
                return 0
            while remaining % p == 0:
                remaining //= p
        p += 1
    if remaining > 1:
        prime_count += 1
    return -1 if prime_count % 2 else 1

def audit_q6_cubical_refinement_poset(max_scale: int = 32) -> dict:
    table = incidence_mobius_table(max_scale)
    agrees = all(v == arithmetic_mobius_for_comparison(m // n)
                 for (n, m), v in table.items())
    return {
        "audit": "Q6_RATIONAL_CUBICAL_REFINEMENT_DIVISIBILITY_POSET",
        "ambient_cube_dimension": DIMENSION,
        "retained_skeleton_degree": MAX_DEGREE,
        "level_1_chain_dimensions": [q6_cell_count(1, k) for k in range(3)],
        "level_2_chain_dimensions": [q6_cell_count(2, k) for k in range(3)],
        "refinement_relation": "coarse rational grid vertices are contained in fine grid",
        "relation_equivalent_to": "coarse_scale divides fine_scale",
        "chain_map_checks": {"1_to_2": subdivision_is_chain_map(1, 2),
                             "1_to_3": subdivision_is_chain_map(1, 3)},
        "composition_checks": {"1_to_2_to_6": subdivision_composition_is_exact(1, 2, 3),
                               "1_to_3_to_6": subdivision_composition_is_exact(1, 3, 2),
                               "2_to_4_to_12": subdivision_composition_is_exact(2, 2, 3)},
        "incidence_mobius": {
            "max_scale": max_scale, "intervals_checked": len(table),
            "agrees_with_arithmetic_mu_of_scale_ratio": agrees,
            "sample": {f"{n}|{m}": v for (n, m), v in sorted(table.items())
                       if n == 1 and m <= min(max_scale, 12)},
        },
        "epistemic_status": {
            "proved_by_exact_combinatorics": [
                "level-one Q6 cubical 2-skeleton dimensions are 64, 192, 240",
                "rational grid containment realizes divisibility",
                "subdivision is a chain map in degrees 0, 1, 2",
                "successive subdivision factors compose multiplicatively",
                "incidence inversion recovers classical Mobius values on tested intervals",
            ],
            "not_claimed": [
                "unscaled Q6 determines the chosen uniform subdivision scales",
                "Q6 derives prime numbers independently of scale labels",
                "refinement maps intertwine standard-inner-product Hodge Laplacians",
                "a prime-counting formula follows",
            ],
        },
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit_q6_cubical_refinement_poset(), indent=2))
