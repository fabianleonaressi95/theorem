#!/usr/bin/env python3
"""Exact C2-extension action on the 64-state Q6 permutation quotient.

The audit is deliberately about the finite-state permutation module, not
about a cubical chain action of GL(3,2) x GL(3,2).
"""

import json
from itertools import product


def independent(a, b, c):
    return len({0, a, b, c, a ^ b, a ^ c, b ^ c, a ^ b ^ c}) == 8


def all_gl32():
    return tuple(
        (a, b, c)
        for a in range(1, 8)
        for b in range(1, 8)
        for c in range(1, 8)
        if independent(a, b, c)
    )


def apply_linear(matrix, vector):
    out = 0
    for bit, column in enumerate(matrix):
        if vector & (1 << bit):
            out ^= column
    return out


def rank_f2_bits(vectors):
    pivots = {}
    for value in vectors:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot in pivots:
                x ^= pivots[pivot]
            else:
                pivots[pivot] = x
                break
    return len(pivots)


def point_index(x, y):
    return 8 * x + y


def swap_point(index):
    x, y = divmod(index, 8)
    return point_index(y, x)


def orbit_masks():
    masks = [0, 0, 0, 0]
    for x, y in product(range(8), repeat=2):
        if x == 0 and y == 0:
            orbit = 0
        elif x != 0 and y == 0:
            orbit = 1
        elif x == 0 and y != 0:
            orbit = 2
        else:
            orbit = 3
        masks[orbit] |= 1 << point_index(x, y)
    return masks


def n_image_of_basis_point(index):
    return (1 << index) ^ (1 << swap_point(index))


def run_audit():
    gl = all_gl32()
    assert len(gl) == 168

    # Check the normalizing relation S(g,h)S = (h,g) on all states.
    relation_checks = 0
    for g, h in product(gl, repeat=2):
        for x, y in product(range(8), repeat=2):
            gh_image = point_index(apply_linear(g, x), apply_linear(h, y))
            lhs = swap_point(gh_image)
            swapped_input = swap_point(point_index(x, y))
            sx, sy = divmod(swapped_input, 8)
            rhs = point_index(apply_linear(h, sx), apply_linear(g, sy))
            assert lhs == rhs
            relation_checks += 1

    # The direct product is faithful on F_2^3 x F_2^3; S is outside it
    # because it exchanges the two 7-point coordinate orbits.
    direct_product_order = 168 * 168
    extended_group_order = 2 * direct_product_order
    assert direct_product_order == 28224
    assert extended_group_order == 56448

    # R = F_2[X], dim 64. N=S-I=S+I in characteristic two.
    n_images = [n_image_of_basis_point(i) for i in range(64)]
    rank_n_on_R = rank_f2_bits(n_images)
    assert rank_n_on_R == 28
    assert all(n_image_of_mask(value) == 0 for value in n_images)

    # The four G-orbit indicators span Inv, dim 4. S exchanges the
    # middle two indicators and fixes the first and fourth.
    inv = orbit_masks()
    assert [m.bit_count() for m in inv] == [1, 7, 7, 49]
    assert rank_f2_bits(inv) == 4
    n_inv = [n_image_of_mask(mask) for mask in inv]
    assert rank_f2_bits(n_inv) == 1
    assert n_inv == [0, inv[1] ^ inv[2], inv[1] ^ inv[2], 0]

    # The induced image on Q=R/Inv has dimension
    # dim((N R + Inv)/Inv) = rank(NR + Inv) - dim(Inv).
    rank_nr_plus_inv = rank_f2_bits(n_images + inv)
    rank_n_on_q = rank_nr_plus_inv - 4
    assert rank_nr_plus_inv == 31
    assert rank_n_on_q == 27

    # Since S^2=1, N^2=0. Over F2 every module is a sum of
    # Jordan blocks of sizes 1 and 2. Rank N counts size-2 blocks.
    q_dimension = 64 - 4
    jordan_size_2 = rank_n_on_q
    jordan_size_1 = q_dimension - 2 * jordan_size_2
    fixed_dimension_q = q_dimension - rank_n_on_q
    assert jordan_size_1 == 6
    assert fixed_dimension_q == 33

    # T316's H3 and H5 each carry the integral permutation lattice Z[C2].
    # Reduction mod 2 is one Jordan block of size 2, occurring among
    # the 27 regular C2 summands of this 60-dimensional quotient.
    t316_reduced_module = {
        "dimension": 2,
        "jordan_blocks": [2],
        "isomorphic_to_regular_F2_C2": True,
    }

    return {
        "status": "EXACT_COMBINATORIAL",
        "state_set": "F_2^3 x F_2^3",
        "direct_product": {
            "group": "GL(3,2) x GL(3,2)",
            "order": direct_product_order,
            "orbit_sizes": [1, 7, 7, 49],
        },
        "factor_exchange_extension": {
            "group": "(GL(3,2) x GL(3,2)) semidirect C2",
            "order": extended_group_order,
            "relation": "S(g,h)S = (h,g)",
            "relation_checks": relation_checks,
            "faithful_on_64_states": True,
        },
        "permutation_quotient": {
            "R_dimension": 64,
            "Inv_dimension": 4,
            "Q_dimension": q_dimension,
            "N_equals_S_minus_I_over_F2": "S+I",
            "rank_N_on_R": rank_n_on_R,
            "rank_N_on_Inv": 1,
            "rank_N_on_Q": rank_n_on_q,
            "fixed_dimension_on_Q": fixed_dimension_q,
            "jordan_blocks_on_Q": {
                "size_2": jordan_size_2,
                "size_1": jordan_size_1,
            },
            "module_decomposition_as_F2[C2]": (
                "F2^6 (trivial) direct_sum F2[C2]^27 (regular)"
            ),
        },
        "T316_comparison": {
            "H3_reduction_mod_2": t316_reduced_module,
            "H5_reduction_mod_2": t316_reduced_module,
            "conclusion": (
                "Each T316 relative homology module reduces to one regular "
                "F2[C2] block; this is an abstract C2-module direct summand "
                "type occurring 27 times in Q."
            ),
            "not_claimed": (
                "No canonical embedding of the relative homology groups into Q, "
                "and no GL(3,2) x GL(3,2) action on the relative cubical chain "
                "complex is asserted."
            ),
        },
        "scope": (
            "Finite-state permutation action and its 60-dimensional orbit-constant "
            "quotient over F2; independent of any proposed cubical chain action."
        ),
    }


def n_image_of_mask(mask):
    out = 0
    while mask:
        bit = mask & -mask
        index = bit.bit_length() - 1
        out ^= n_image_of_basis_point(index)
        mask ^= bit
    return out


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
