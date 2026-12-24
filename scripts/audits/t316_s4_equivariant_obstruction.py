#!/usr/bin/env python3
"""T316: exact S4 orbit obstruction for an injective Jessen -> Q6 label map.

Standard-library only. The source is the 24 signed permutations of (2,1,0)
under proper signed coordinate permutations. The target is the T314
natural/contragredient action on F_2^3 x F_2^3.
"""
from itertools import permutations, product

IDENTITY = (1, 2, 4)
STATES = [(x, y) for x in range(8) for y in range(8)]


def parity(p):
    return sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3)) % 2


def det_sign_matrix(p, signs):
    return (-1 if parity(p) else 1) * signs[0] * signs[1] * signs[2]


def signed_permutation_matrices():
    mats = []
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            if det_sign_matrix(p, signs) == 1:
                mats.append((p, signs))
    assert len(mats) == 24
    return mats


def act_spatial(g, v):
    p, signs = g
    out = [0, 0, 0]
    for i in range(3):
        out[i] = signs[i] * v[p[i]]
    return tuple(out)


def source_vertices():
    out = set()
    for p in permutations((2, 1, 0)):
        for signs in product((-1, 1), repeat=3):
            out.add(tuple(signs[i] * p[i] for i in range(3)))
    assert len(out) == 24
    return out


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


def build_s4_subgroup():
    gl = [g for g in product(range(1, 8), repeat=3) if invertible(g)]
    subgroup = [g for g in gl if apply_matrix(g, 1) == 1]
    assert len(gl) == 168 and len(subgroup) == 24
    hset = set(subgroup)
    assert IDENTITY in hset
    assert all(compose(g, k) in hset for g in subgroup for k in subgroup)
    duals = {g: dual_matrix(g) for g in subgroup}
    assert len(set(duals.values())) == 24
    assert all(duals[compose(g, k)] == compose(duals[g], duals[k])
               for g in subgroup for k in subgroup)
    return subgroup, duals


def target_action(g, state, duals):
    x, y = state
    return apply_matrix(g, x), apply_matrix(duals[g], y)


def orbit_decomposition(group, duals):
    unseen = set(STATES)
    orbits = []
    while unseen:
        seed = min(unseen)
        orb = {target_action(g, seed, duals) for g in group}
        assert orb <= unseen
        orbits.append((seed, orb))
        unseen -= orb
    return orbits


def main():
    spatial_group = signed_permutation_matrices()
    source = source_vertices()
    base = (2, 1, 0)
    source_orbit = {act_spatial(g, base) for g in spatial_group}
    assert source_orbit == source
    assert len({g for g in spatial_group if act_spatial(g, base) == base}) == 1

    group, duals = build_s4_subgroup()
    orbits = orbit_decomposition(group, duals)
    sizes = sorted(len(orb) for _, orb in orbits)
    assert sizes == [1, 1, 3, 3, 4, 4, 6, 6, 12, 12, 12]
    assert sum(sizes) == 64
    assert max(sizes) == 12
    assert 24 not in sizes

    # An equivariant map from a regular G-set exists for every target point:
    # choose y0 and define f(g)=g.y0. Its image is the orbit of y0.
    # It is injective iff that target orbit has size |G|=24.
    assert all(len({target_action(g, y, duals) for g in group}) < 24
               for y in STATES)

    print("T316 S4 equivariant injection obstruction: PASS")
    print("source Jessen/Jitterbug vertex orbit: 24 (regular S4-set)")
    print("target Q6 orbit sizes:", ",".join(map(str, sizes)))
    print("target labels covered exactly once: 64")
    print("equivariant maps exist (e.g. constant map to (0,0));")
    print("no equivariant map from the regular 24-set is injective.")


if __name__ == "__main__":
    main()
