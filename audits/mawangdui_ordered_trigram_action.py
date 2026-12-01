#!/usr/bin/env python3
"""Exact finite audit of the Mawangdui ordered-trigram grid."""
from __future__ import annotations
from collections import Counter, defaultdict, deque

UPPER_ORDER = ("Qian", "Gen", "Kan", "Zhen", "Kun", "Dui", "Li", "Xun")
LOWER_ORDER = ("Qian", "Kun", "Gen", "Dui", "Kan", "Li", "Zhen", "Xun")
TRIGRAMS = UPPER_ORDER
N = 8
STATES = tuple((lo, hi) for lo in TRIGRAMS for hi in TRIGRAMS)
INDEX = {state: i for i, state in enumerate(STATES)}
KUN = "Kun"

# Mawangdui group order: for each upper trigram, move the matching
# (lower, upper) representative to the head, then list the other lower
# trigrams in the documented lower-order sequence.
MAWANGDUI_SEQUENCE = tuple(
    [(upper, upper)]
    + [(lower, upper) for lower in LOWER_ORDER if lower != upper]
    for upper in UPPER_ORDER
)
MAWANGDUI_SEQUENCE = tuple(state for group in MAWANGDUI_SEQUENCE for state in group)
BITS = {
    "Qian": (1, 1, 1), "Kun": (0, 0, 0), "Zhen": (1, 0, 0),
    "Xun": (0, 1, 1), "Kan": (0, 1, 0), "Li": (1, 0, 1),
    "Gen": (0, 0, 1), "Dui": (1, 1, 0),
}
FROM_BITS = {v: k for k, v in BITS.items()}
COMPLEMENT = {n: FROM_BITS[tuple(1-b for b in bits)] for n, bits in BITS.items()}
REVERSAL = {n: FROM_BITS[tuple(reversed(bits))] for n, bits in BITS.items()}


def permutation(mapping):
    return tuple(INDEX[mapping(state)] for state in STATES)


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def identity(n):
    return tuple(range(n))


def permutation_order(p):
    x = identity(len(p))
    for k in range(1, 10001):
        x = compose(p, x)
        if x == identity(len(p)):
            return k
    raise AssertionError("order exceeded safety bound")


def cycle_type(p):
    seen, lengths = set(), []
    for start in range(len(p)):
        if start in seen:
            continue
        j, length = start, 0
        while j not in seen:
            seen.add(j)
            length += 1
            j = p[j]
        lengths.append(length)
    return dict(sorted(Counter(lengths).items()))


def relative_order_permutation():
    lower_position = {name: i for i, name in enumerate(LOWER_ORDER)}
    return tuple(lower_position[name] for name in UPPER_ORDER)


def pair_index_action(a, b):
    return tuple(a[i] * N + b[j] for i in range(N) for j in range(N))


def orbit(p, start):
    out, current = [], start
    while current not in out:
        out.append(current)
        current = p[current]
    return tuple(out)


def sector(state):
    lo, hi = state
    if lo == KUN and hi == KUN:
        return "1"
    if lo != KUN and hi == KUN:
        return "7_lower"
    if lo == KUN and hi != KUN:
        return "7_upper"
    return "49"


def sector_transition(p):
    result = defaultdict(Counter)
    for state, i in INDEX.items():
        result[sector(state)][sector(STATES[p[i]])] += 1
    return {k: dict(v) for k, v in result.items()}


def generated_group(generators):
    e = identity(64)
    group, queue = {e}, deque([e])
    while queue:
        x = queue.popleft()
        for g in generators:
            y = compose(g, x)
            if y not in group:
                group.add(y)
                queue.append(y)
    return group


def main():
    p = relative_order_permutation()
    assert p == (0, 2, 4, 6, 1, 3, 5, 7)
    assert cycle_type(p) == {1: 2, 3: 2}
    assert permutation_order(p) == 3

    # The manuscript does not simply scan the matrix row-major: the matching
    # (t,t) representative is moved to the head of each upper-trigram group.
    assert len(MAWANGDUI_SEQUENCE) == 64
    assert len(set(MAWANGDUI_SEQUENCE)) == 64
    assert tuple(MAWANGDUI_SEQUENCE[8*j] for j in range(8)) == tuple(
        (t, t) for t in UPPER_ORDER
    )

    id8 = identity(8)
    p_left = pair_index_action(p, id8)
    p_right = pair_index_action(id8, p)
    p_diagonal = pair_index_action(p, p)
    swap_positions = tuple((i % N) * N + i // N for i in range(64))
    p_diagonal_then_swap = compose(p_diagonal, swap_positions)

    assert permutation_order(p_left) == permutation_order(p_right) == 3
    assert permutation_order(p_diagonal) == 3
    assert permutation_order(swap_positions) == 2
    assert permutation_order(p_diagonal_then_swap) == 6
    assert cycle_type(p_left) == {1: 16, 3: 16}
    assert cycle_type(p_diagonal) == {1: 4, 3: 20}
    assert cycle_type(p_diagonal_then_swap) == {1: 2, 2: 1, 3: 2, 6: 9}

    kun_index = INDEX[(KUN, KUN)]
    # The only order-six lift considered has nine six-cycles, but the
    # K'un reference itself lies on a 3-cycle, not on one of them.
    assert len(orbit(p_diagonal_then_swap, kun_index)) == 3
    assert p_diagonal[kun_index] != kun_index
    assert sector_transition(p_diagonal)["1"] == {"49": 1}

    swap = permutation(lambda state: (state[1], state[0]))
    complement = permutation(lambda state: (
        COMPLEMENT[state[0]], COMPLEMENT[state[1]]
    ))
    reverse_six = permutation(lambda state: (
        REVERSAL[state[1]], REVERSAL[state[0]]
    ))

    for g in (swap, complement, reverse_six):
        assert permutation_order(g) == 2
    assert compose(swap, complement) == compose(complement, swap)
    assert compose(swap, reverse_six) == compose(reverse_six, swap)
    assert compose(complement, reverse_six) == compose(reverse_six, complement)

    group = generated_group((swap, complement, reverse_six))
    assert len(group) == 8
    assert all(permutation_order(g) in (1, 2) for g in group)

    sizes = Counter(sector(s) for s in STATES)
    assert sizes == Counter({"49": 49, "7_lower": 7, "7_upper": 7, "1": 1})
    expected_swap = {
        "1": {"1": 1}, "7_lower": {"7_upper": 7},
        "7_upper": {"7_lower": 7}, "49": {"49": 49},
    }
    assert sector_transition(swap) == expected_swap
    assert sector_transition(reverse_six) == expected_swap
    assert sector_transition(complement)["1"] == {"49": 1}

    print("Mawangdui upper order:", UPPER_ORDER)
    print("Mawangdui lower order:", LOWER_ORDER)
    print("Mawangdui sequence length / unique states:",
          len(MAWANGDUI_SEQUENCE), len(set(MAWANGDUI_SEQUENCE)))
    print("eight group heads:", tuple(MAWANGDUI_SEQUENCE[8*j] for j in range(8)))
    print("relative coordinate permutation p:", p)
    print("p cycle type:", cycle_type(p), "order:", permutation_order(p))
    print("p-lift left cycle type:", cycle_type(p_left))
    print("p-lift diagonal cycle type:", cycle_type(p_diagonal))
    print("p-diagonal followed by factor swap: order 6, cycle type:",
          cycle_type(p_diagonal_then_swap))
    print("K'un reference orbit length under that order-six lift:",
          len(orbit(p_diagonal_then_swap, kun_index)))
    print("K'un sector sizes:", dict(sizes))
    print("diagonal p-lift sector transition:", sector_transition(p_diagonal))
    print("swap sector transition:", sector_transition(swap))
    print("complement sector transition:", sector_transition(complement))
    print("reverse-six sector transition:", sector_transition(reverse_six))
    print("group <swap, complement, reverse-six> order:", len(group))
    print("group element orders:", sorted({permutation_order(g) for g in group}))
    print("RESULT: exact finite-permutation checks PASS")
    print("SCOPE: coordinate orders are not by themselves a C6 dynamical action;")
    print("       no Q6 adjacency, Hodge operator, or kappa7 intertwiner is asserted.")


if __name__ == "__main__":
    main()
