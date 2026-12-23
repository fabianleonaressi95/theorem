#!/usr/bin/env python3
"""Exact rational S4-character multiplicity of sign in H2(Q6^(2); Q).

S4 acts on the six Q6 coordinate axes labelled by 2-subsets of {0,1,2,3}.
For the cubical chain modules C_k, traces include the orientation sign
induced on each fixed k-cell. Since the Q6 2-skeleton is connected and
simply connected, its only nonzero reduced homology is H2, and in the
rational representation ring:
    [H2] = [C2] - [C1] + [C0] - [trivial].
The script computes all 24 traces exactly and takes the inner product with
the sign character. No external dependencies.
"""
from itertools import combinations, permutations
from collections import defaultdict

PAIRS = tuple(combinations(range(4), 2))
PAIR_INDEX = {pair: i for i, pair in enumerate(PAIRS)}
ELEMENTS = tuple(permutations(range(4)))


def permutation_sign(p):
    inversions = sum(
        p[i] > p[j]
        for i in range(len(p))
        for j in range(i + 1, len(p))
    )
    return -1 if inversions % 2 else 1


def cycle_type(p):
    seen = set()
    lengths = []
    for start in range(len(p)):
        if start in seen:
            continue
        current = start
        length = 0
        while current not in seen:
            seen.add(current)
            length += 1
            current = p[current]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def induced_axis_permutation(g):
    return tuple(
        PAIR_INDEX[tuple(sorted((g[a], g[b])))]
        for a, b in PAIRS
    )


def sign_of_reordering(sequence):
    inversions = sum(
        sequence[i] > sequence[j]
        for i in range(len(sequence))
        for j in range(i + 1, len(sequence))
    )
    return -1 if inversions % 2 else 1


def fixed_cell_trace(g, degree):
    """Trace of g on oriented cubical degree-k chains over Q."""
    axis_perm = induced_axis_permutation(g)
    total = 0

    for free in combinations(range(6), degree):
        free_set = set(free)
        if {axis_perm[i] for i in free} != free_set:
            continue

        # The orientation of the cell is the ordered wedge of its free axes.
        mapped_order = [axis_perm[i] for i in free]
        sorted_order = sorted(mapped_order)
        reordering = [sorted_order.index(x) for x in mapped_order]
        orientation = sign_of_reordering(reordering)

        # A fixed cell also requires its 0/1 labels on fixed axes to be
        # constant on cycles of the induced permutation of those axes.
        fixed_axes = set(range(6)) - free_set
        unseen = set(fixed_axes)
        number_of_cycles = 0
        while unseen:
            start = next(iter(unseen))
            current = start
            orbit = set()
            while current not in orbit:
                orbit.add(current)
                current = axis_perm[current]
            # Invariance of free_set guarantees this orbit stays in fixed_axes.
            assert orbit <= fixed_axes
            unseen.difference_update(orbit)
            number_of_cycles += 1

        total += orientation * (2 ** number_of_cycles)

    return total


def character_data():
    rows = []
    for g in ELEMENTS:
        t0 = fixed_cell_trace(g, 0)
        t1 = fixed_cell_trace(g, 1)
        t2 = fixed_cell_trace(g, 2)
        chi_h2 = t2 - t1 + t0 - 1
        rows.append({
            "cycle_type": cycle_type(g),
            "sign": permutation_sign(g),
            "trace_C0": t0,
            "trace_C1": t1,
            "trace_C2": t2,
            "trace_H2": chi_h2,
        })
    return rows


def build_audit():
    rows = character_data()
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["cycle_type"]].append(row)

    expected = {
        (1, 1, 1, 1): (1, 1, 64, 192, 240, 111),
        (2, 1, 1): (6, -1, 16, 16, -12, -13),
        (3, 1): (8, 1, 4, 0, 0, 3),
        (2, 2): (3, 1, 16, 16, -12, -13),
        (4,): (6, -1, 4, 0, -2, 1),
    }

    class_table = {}
    for typ, (size, eps, t0, t1, t2, th2) in expected.items():
        actual = grouped[typ]
        assert len(actual) == size
        assert all(
            (r["sign"], r["trace_C0"], r["trace_C1"],
             r["trace_C2"], r["trace_H2"]) == (eps, t0, t1, t2, th2)
            for r in actual
        )
        class_table["".join(map(str, typ))] = {
            "class_size": size,
            "sign_character": eps,
            "trace_C0": t0,
            "trace_C1": t1,
            "trace_C2": t2,
            "trace_H2": th2,
        }

    weighted_sum = sum(row["sign"] * row["trace_H2"] for row in rows)
    assert len(rows) == 24
    assert weighted_sum == 168
    multiplicity = weighted_sum // 24
    assert weighted_sum % 24 == 0
    assert multiplicity == 7
    assert class_table["1111"]["trace_H2"] == 111

    return {
        "group": "S4",
        "group_order": 24,
        "Q6_coordinate_axes": [list(pair) for pair in PAIRS],
        "cubical_chain_dimensions_C0_C1_C2": [64, 192, 240],
        "rank_d1": 63,
        "rank_d2": 129,
        "dim_H2_Q6_two_skeleton": 111,
        "H2_virtual_character": "chi_C2 - chi_C1 + chi_C0 - 1",
        "conjugacy_class_character_table": class_table,
        "sign_inner_product_numerator": weighted_sum,
        "sign_isotypic_multiplicity_over_Q": multiplicity,
        "sign_isotypic_dimension": multiplicity,
        "status": "EXACT_CERTIFICATE: multiplicity of sign in H2(Q6^(2); Q) is 7",
    }


def main():
    result = build_audit()
    print("T316 Q6 H2 sign-isotypic multiplicity: PASS")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
