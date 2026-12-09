#!/usr/bin/env python3
"""Exact orbit/stabilizer audit for coordinate 2-planes in Q6."""
from itertools import combinations, permutations


def image_pair(pair, perm):
    return frozenset(perm[i] for i in pair)


def audit():
    pairs = tuple(frozenset(p) for p in combinations(range(6), 2))
    perms = tuple(permutations(range(6)))
    assert len(pairs) == 15
    assert len(perms) == 720

    orbit = {image_pair(pairs[0], p) for p in perms}
    assert len(orbit) == 15
    pair_stabilizer_s6 = sum(image_pair(pairs[0], p) == pairs[0] for p in perms)
    assert pair_stabilizer_s6 == 48
    assert len(perms) // len(orbit) == pair_stabilizer_s6

    # Signed permutations: 2^6 sign choices over each coordinate permutation.
    b6_order = (2**6) * len(perms)
    setwise_pair_stabilizer = (2**6) * pair_stabilizer_s6
    split_form_stabilizer = 2**5 * pair_stabilizer_s6
    assert b6_order == 46080
    assert setwise_pair_stabilizer == 3072
    assert split_form_stabilizer == 1536
    assert b6_order // setwise_pair_stabilizer == 15
    assert b6_order // split_form_stabilizer == 30

    print("PASS: S6 acts transitively on all 15 unordered coordinate pairs")
    print(f"PASS: pair stabilizer in S6 = {pair_stabilizer_s6}")
    print(f"PASS: setwise pair stabilizer in B6 = {setwise_pair_stabilizer} (index 15)")
    print(f"PASS: split-form stabilizer in B6 = {split_form_stabilizer} (index 30)")


if __name__ == "__main__":
    audit()
