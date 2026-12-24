"""Exact automorphism-group audit for the cyclic Fano pair / Csaszar torus."""
from __future__ import annotations

from collections import Counter
from itertools import permutations

from jessen_fano_csaszar import A_FACES, B_FACES, VERTICES

A = frozenset(A_FACES)
B = frozenset(B_FACES)
C = A | B


def image_family(family, permutation):
    return frozenset(
        tuple(sorted(permutation[v] for v in face))
        for face in family
    )


def compose(p, q):
    """Return p after q, with permutations represented as image tuples."""
    return tuple(p[q[i]] for i in VERTICES)


def inverse(p):
    result = [0] * len(VERTICES)
    for i, image in enumerate(p):
        result[image] = i
    return tuple(result)


def permutation_order(p):
    identity = tuple(VERTICES)
    power = identity
    for n in range(1, 43):
        power = compose(p, power)
        if power == identity:
            return n
    raise AssertionError("order exceeds the group-size bound")


def affine_permutation(multiplier, translation):
    return tuple((multiplier * x + translation) % 7 for x in VERTICES)


def audit_automorphism_group():
    aut_a = set()
    aut_b = set()
    aut_union = set()
    preserve_pair = set()
    exchange_pair = set()

    for p in permutations(VERTICES):
        image_a = image_family(A, p)
        image_b = image_family(B, p)
        if image_a == A:
            aut_a.add(p)
        if image_b == B:
            aut_b.add(p)
        if image_a | image_b == C:
            aut_union.add(p)
        if image_a == A and image_b == B:
            preserve_pair.add(p)
        if image_a == B and image_b == A:
            exchange_pair.add(p)

    affine = {
        affine_permutation(a, b)
        for a in range(1, 7)
        for b in range(7)
    }
    square_multipliers = {1, 2, 4}
    affine_preserve = {
        affine_permutation(a, b)
        for a in square_multipliers
        for b in range(7)
    }
    affine_exchange = affine - affine_preserve

    order_distribution = Counter(permutation_order(p) for p in aut_union)
    rotation = affine_permutation(1, 1)
    multiplier_three = affine_permutation(3, 0)
    multiplier_two = affine_permutation(2, 0)

    return {
        "aut_A_order": len(aut_a),
        "aut_B_order": len(aut_b),
        "aut_union_order": len(aut_union),
        "preserve_pair_order": len(preserve_pair),
        "exchange_pair_order": len(exchange_pair),
        "affine_group_matches": aut_union == affine,
        "preserving_subgroup_matches_square_multipliers":
            preserve_pair == affine_preserve,
        "exchange_coset_matches_nonsquare_multipliers":
            exchange_pair == affine_exchange,
        "every_union_automorphism_preserves_or_exchanges_pair":
            aut_union == preserve_pair | exchange_pair,
        "rotation_order": permutation_order(rotation),
        "multiplier_two_order": permutation_order(multiplier_two),
        "multiplier_three_order": permutation_order(multiplier_three),
        "multiplier_three_exchanges_A_B":
            image_family(A, multiplier_three) == B
            and image_family(B, multiplier_three) == A,
        "semidirect_relation_h_r_h_inverse_equals_r_cubed":
            compose(
                compose(multiplier_three, rotation),
                inverse(multiplier_three),
            ) == affine_permutation(1, 3),
        "element_order_distribution": tuple(sorted(order_distribution.items())),
    }


if __name__ == "__main__":
    for key, value in audit_automorphism_group().items():
        print(f"{key}: {value}")
