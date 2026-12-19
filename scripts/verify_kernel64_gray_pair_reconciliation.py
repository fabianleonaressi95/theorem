#!/usr/bin/env python3
"""Exact finite check of the Gray-pair identification Q_6^(1) ~= C4 □ C4 □ C4.

This verifies a candidate-model identity only. It does not assert that an
external kernel-64 source has these incidences.
"""
from itertools import combinations, product


BITS = tuple(product((0, 1), repeat=6))
GRAY = {(0, 0): 0, (0, 1): 1, (1, 1): 2, (1, 0): 3}


def gray_pair(a: int, b: int) -> int:
    return GRAY[(a, b)]


def phi(x: tuple[int, ...]) -> tuple[int, int, int]:
    return tuple(gray_pair(x[2 * i], x[2 * i + 1]) for i in range(3))


def is_c4_product_edge(u: tuple[int, ...], v: tuple[int, ...]) -> bool:
    differences = tuple((v[i] - u[i]) % 4 for i in range(3))
    return sum(d in (1, 3) for d in differences) == 1 and all(
        d in (0, 1, 3) for d in differences
    )


def verify_graph_isomorphism() -> tuple[int, int]:
    image = {phi(x) for x in BITS}
    assert len(BITS) == len(image) == 64

    q6_edges = 0
    for x in BITS:
        for direction in range(6):
            y = list(x)
            y[direction] ^= 1
            y = tuple(y)
            if x < y:  # count each undirected Q6 edge once
                q6_edges += 1
                assert is_c4_product_edge(phi(x), phi(y))

    product_edges = 0
    for u in product(range(4), repeat=3):
        for direction in range(3):
            v = list(u)
            v[direction] = (v[direction] + 1) % 4
            v = tuple(v)
            product_edges += 1
            # The inverse Gray map is bijective, so the edge has a Q6 preimage.
            inverse = {phi(x): x for x in BITS}
            x, y = inverse[u], inverse[v]
            assert sum(a != b for a, b in zip(x, y)) == 1

    assert q6_edges == product_edges == 192
    return len(image), q6_edges


def verify_square_partition() -> tuple[int, int, int]:
    within_pair = 0
    cross_pair = 0
    for directions in combinations(range(6), 2):
        if directions[0] // 2 == directions[1] // 2:
            within_pair += 2**4
        else:
            cross_pair += 2**4
    assert (within_pair, cross_pair, within_pair + cross_pair) == (48, 192, 240)
    return within_pair, cross_pair, within_pair + cross_pair


def verify_cube_partition() -> tuple[int, int, int]:
    product_cubes = 0
    additional_cubes = 0
    for directions in combinations(range(6), 3):
        occupancy = tuple(
            sum(direction // 2 == pair for direction in directions)
            for pair in range(3)
        )
        if occupancy == (1, 1, 1):
            product_cubes += 2**3
        else:
            assert sorted(occupancy) == [0, 1, 2]
            additional_cubes += 2**3

    assert (product_cubes, additional_cubes, product_cubes + additional_cubes) == (
        64,
        96,
        160,
    )
    return product_cubes, additional_cubes, product_cubes + additional_cubes


def verify_commutator_plaquette_law() -> tuple[int, int, int]:
    """Enumerate all generator-pair orbits and certify the flat square closures."""
    total = within_pair = cross_pair = 0
    for i, j in combinations(range(6), 2):
        remaining = [k for k in range(6) if k not in (i, j)]
        for fixed_values in product((0, 1), repeat=4):
            base = [0] * 6
            for axis, value in zip(remaining, fixed_values):
                base[axis] = value
            x = tuple(base)
            xi = list(x); xi[i] ^= 1; xi = tuple(xi)
            xj = list(x); xj[j] ^= 1; xj = tuple(xj)
            xij_a = list(xi); xij_a[j] ^= 1; xij_a = tuple(xij_a)
            xij_b = list(xj); xij_b[i] ^= 1; xij_b = tuple(xij_b)
            assert xij_a == xij_b
            assert len({x, xi, xij_a, xj}) == 4
            assert all(sum(a != b for a, b in zip(u, v)) == 1 for u, v in ((x, xi), (xi, xij_a), (xij_a, xj), (xj, x)))
            total += 1
            if i // 2 == j // 2:
                within_pair += 1
            else:
                cross_pair += 1
    assert (within_pair, cross_pair, total) == (48, 192, 240)
    return within_pair, cross_pair, total

def main() -> None:
    vertices, edges = verify_graph_isomorphism()
    within, cross, squares = verify_square_partition()
    product_cubes, additional_cubes, cubes = verify_cube_partition()
    flat_within, flat_cross, flat_total = verify_commutator_plaquette_law()
    print("EXACT_CERTIFICATE")
    print(f"vertices={vertices}")
    print(f"edges={edges}")
    print(f"squares: within_pair={within}, cross_pair={cross}, total={squares}")
    print(f"commutator plaquettes: within_pair={flat_within}, cross_pair={flat_cross}, total={flat_total}")
    print(
        "cubes: product_type_1+1+1="
        f"{product_cubes}, additional_type_2+1+0={additional_cubes}, total={cubes}"
    )


if __name__ == "__main__":
    main()
