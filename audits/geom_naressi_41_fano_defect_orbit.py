#!/usr/bin/env python3
"""Exact audit for GEOM-NARESSI-41.

All Fano arithmetic is performed in F_2 or Z/7Z, without floating point.
"""
from itertools import combinations

MOD7 = 7
D = (0, 1, 3)
M = (
    (0, 0, 1),
    (1, 0, 1),
    (0, 1, 0),
)
V0 = (1, 0, 0)


def add2(a, b):
    return tuple((x + y) % 2 for x, y in zip(a, b))


def mat_vec2(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(3)) % 2 for i in range(3))


def mat_mul2(A, B):
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(3)) % 2 for j in range(3))
        for i in range(3)
    )


def identity3():
    return ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def power2(A, n):
    result = identity3()
    for _ in range(n):
        result = mat_mul2(result, A)
    return result


def fano_orbit():
    out = []
    v = V0
    for _ in range(7):
        out.append(v)
        v = mat_vec2(M, v)
    return tuple(out)


def translate_blocks():
    return tuple(tuple(sorted((s + d) % MOD7 for d in D)) for s in range(7))


def audit():
    # The seven nonzero vectors of F_2^3 are exactly the Singer orbit.
    vectors = fano_orbit()
    assert len(set(vectors)) == 7
    assert set(vectors) == set(
        (a, b, c)
        for a in range(2)
        for b in range(2)
        for c in range(2)
        if (a, b, c) != (0, 0, 0)
    )
    assert power2(M, 7) == identity3()
    assert add2(add2(vectors[0], vectors[1]), vectors[3]) == (0, 0, 0)

    # Every Fano block is a translate of the (7,3,1) difference set.
    blocks = translate_blocks()
    assert len(set(blocks)) == 7
    pair_counts = {}
    for block in blocks:
        assert len(block) == 3
        for pair in combinations(block, 2):
            pair = tuple(sorted(pair))
            pair_counts[pair] = pair_counts.get(pair, 0) + 1
    assert len(pair_counts) == 21
    assert set(pair_counts.values()) == {1}

    # The binary Singer matrix carries each block to the next translate.
    for s in range(7):
        label_block = {(s + d) % 7 for d in D}
        vector_block = {vectors[r] for r in label_block}
        carried = {mat_vec2(M, v) for v in vector_block}
        next_block = {vectors[(s + 1 + d) % 7] for d in D}
        assert carried == next_block

    return {
        "status": "EXACT_CERTIFICATE",
        "matrix_order_mod_2": 7,
        "orbit_size": len(vectors),
        "nonzero_vectors_f2_3": len(vectors),
        "fano_blocks": len(blocks),
        "point_pairs": len(pair_counts),
        "pair_multiplicity": 1,
        "difference_set": list(D),
        "all_checks": "PASS",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), sort_keys=True))
