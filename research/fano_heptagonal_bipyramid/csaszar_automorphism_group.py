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


# Singer-cycle realizations of the two cyclic Fano systems.
# Coordinates are in the basis (1, theta, theta^2) over F_2.
SINGER_A = (
    (0, 0, 1),
    (1, 0, 1),
    (0, 1, 0),
)  # alpha^3 = alpha + 1; minimal polynomial t^3+t+1.
SINGER_B = (
    (0, 0, 1),
    (1, 0, 0),
    (0, 1, 1),
)  # beta^3 = beta^2 + 1; minimal polynomial t^3+t^2+1.


def matrix_vector_gf2(matrix, vector):
    return tuple(
        sum(matrix[i][j] * vector[j] for j in range(3)) % 2
        for i in range(3)
    )


def singer_orbit(matrix):
    """Orbit of 1=(1,0,0) under a 3x3 GF(2) matrix."""
    orbit = []
    current = (1, 0, 0)
    for _ in range(7):
        orbit.append(current)
        current = matrix_vector_gf2(matrix, current)
    return tuple(orbit), current


def audit_singer_cycles():
    orbit_a, return_a = singer_orbit(SINGER_A)
    orbit_b, return_b = singer_orbit(SINGER_B)

    def line_sum_checks(orbit, offsets):
        return all(
            tuple(
                orbit[i][j] ^ orbit[(i + offsets[0]) % 7][j]
                ^ orbit[(i + offsets[1]) % 7][j]
                for j in range(3)
            ) == (0, 0, 0)
            for i in range(7)
        )

    a_lines = {
        tuple(sorted((i, (i + 1) % 7, (i + 3) % 7)))
        for i in range(7)
    }
    b_lines = {
        tuple(sorted((i, (i + 2) % 7, (i + 3) % 7)))
        for i in range(7)
    }
    return {
        "A_matrix_order_7": return_a == (1, 0, 0)
            and len(set(orbit_a)) == 7,
        "B_matrix_order_7": return_b == (1, 0, 0)
            and len(set(orbit_b)) == 7,
        "A_orbit_is_all_nonzero_vectors":
            set(orbit_a) == {
                (a, b, c)
                for a in range(2) for b in range(2) for c in range(2)
                if (a, b, c) != (0, 0, 0)
            },
        "B_orbit_is_all_nonzero_vectors":
            set(orbit_b) == {
                (a, b, c)
                for a in range(2) for b in range(2) for c in range(2)
                if (a, b, c) != (0, 0, 0)
            },
        "A_power_triples_are_Fano_lines": line_sum_checks(orbit_a, (1, 3)),
        "B_power_triples_are_Fano_lines": line_sum_checks(orbit_b, (2, 3)),
        "A_difference_set_matches_T360": a_lines == {
            tuple(sorted(face)) for face in A
        },
        "B_difference_set_matches_T360": b_lines == {
            tuple(sorted(face)) for face in B
        },
    }


if __name__ == "__main__":
    for key, value in audit_singer_cycles().items():
        print(f"{key}: {value}")
