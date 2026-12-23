#!/usr/bin/env python3
"""Exact orbit audit for the natural/dual S4 action on Q6 = F_2^3 x F_2^3.

Vectors are three-bit integers; matrices are encoded by their three columns.
H <= GL(3,2) is the stabilizer of e1. It is AGL(2,2) ~= S4.
The action is g.(x,y) = (g*x, (g^{-1})^T*y).
"""
from itertools import product

STATES = [(x, y) for x in range(8) for y in range(8)]


def apply_matrix(cols, v):
    out = 0
    for j in range(3):
        if (v >> j) & 1:
            out ^= cols[j]
    return out


def invertible(cols):
    return len({apply_matrix(cols, v) for v in range(1, 8)}) == 7


def rows_from_cols(cols):
    return tuple(tuple((cols[j] >> i) & 1 for j in range(3))
                 for i in range(3))


def cols_from_rows(rows):
    return tuple(sum((rows[i][j] & 1) << i for i in range(3))
                 for j in range(3))


def inverse_mod2(rows):
    aug = [list(rows[i]) + [int(i == j) for j in range(3)]
           for i in range(3)]
    for col in range(3):
        pivot = next(r for r in range(col, 3) if aug[r][col])
        aug[col], aug[pivot] = aug[pivot], aug[col]
        for r in range(3):
            if r != col and aug[r][col]:
                aug[r] = [a ^ b for a, b in zip(aug[r], aug[col])]
    return tuple(tuple(row[3:]) for row in aug)


def transpose(rows):
    return tuple(tuple(rows[j][i] for j in range(3)) for i in range(3))


def dual_matrix(cols):
    return cols_from_rows(transpose(inverse_mod2(rows_from_cols(cols))))


def compose(g, h):
    return tuple(apply_matrix(g, col) for col in h)


def build_groups():
    gl = [g for g in product(range(1, 8), repeat=3) if invertible(g)]
    h = [g for g in gl if apply_matrix(g, 1) == 1]
    assert len(gl) == 168
    assert len(h) == 24
    identity = (1, 2, 4)
    hset = set(h)
    assert identity in hset
    assert all(compose(g, k) in hset for g in h for k in h)

    # Contragradient is a homomorphism and maps H into GL(3,2).
    duals = {g: dual_matrix(g) for g in h}
    assert len(set(duals.values())) == 24
    assert all(duals[compose(g, k)] == compose(duals[g], duals[k])
               for g in h for k in h)
    return gl, h, duals


def action(g, state, duals):
    x, y = state
    return (apply_matrix(g, x), apply_matrix(duals[g], y))


def coarse_block(state):
    x, y = state
    if x == 0 and y == 0:
        return "zero"
    if x != 0 and y == 0:
        return "left"
    if x == 0 and y != 0:
        return "right"
    return "mixed"


def orbit_decomposition(h, duals):
    unseen = set(STATES)
    orbits = []
    while unseen:
        seed = min(unseen)
        orb = {action(g, seed, duals) for g in h}
        assert orb <= unseen
        orbits.append((seed, orb))
        unseen -= orb
    return orbits


def main():
    gl, h, duals = build_groups()
    orbits = orbit_decomposition(h, duals)

    for g in h:
        for state in STATES:
            assert coarse_block(action(g, state, duals)) == coarse_block(state)

    expected = [
        ((0, 0), 1), ((0, 1), 4), ((0, 2), 3),
        ((1, 0), 1), ((1, 1), 4), ((1, 2), 3),
        ((2, 0), 6), ((2, 1), 12), ((2, 2), 12),
        ((2, 3), 12), ((2, 4), 6),
    ]
    observed = [(seed, len(orb)) for seed, orb in orbits]
    assert observed == expected
    assert sum(len(orb) for _, orb in orbits) == 64
    flattened = [state for _, orb in orbits for state in orb]
    assert len(flattened) == len(set(flattened)) == 64

    by_block = {}
    for seed, orb in orbits:
        by_block.setdefault(coarse_block(seed), []).append(len(orb))
    assert sorted(by_block["zero"]) == [1]
    assert sorted(by_block["left"]) == [1, 6]
    assert sorted(by_block["right"]) == [3, 4]
    assert sorted(by_block["mixed"]) == [3, 4, 6, 12, 12, 12]

    print("T314 S4-on-Q6 orbit audit: PASS")
    print(f"|GL(3,2)|={len(gl)}, |H|=|S4|={len(h)}")
    print("Q6 coarse blocks preserved: 1 + 7 + 7 + 49")
    print("Orbit representatives (x,y) and sizes:")
    for seed, orb in orbits:
        print(f"  {seed}: {len(orb)}")
    print("Orbit-size multiset: 1,1,3,3,4,4,6,6,12,12,12")
    print("Total states covered exactly once: 64")


if __name__ == "__main__":
    main()
