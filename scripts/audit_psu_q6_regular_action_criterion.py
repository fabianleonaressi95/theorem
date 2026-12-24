"""Exact finite group audit for the PSU/Q6 regular six-involution criterion."""

from __future__ import annotations

from collections import deque
from itertools import product

N = 64
LABELS = tuple((lo, up) for lo in range(8) for up in range(8))


def complement(label):
    lo, up = label
    return lo ^ 7, up ^ 7


def exchange_trigrams(label):
    lo, up = label
    return up, lo


def apply_word(state, generators, exponents):
    out = state
    for generator, exponent in zip(generators, exponents):
        if exponent:
            out = generator(out)
    return out


def orbit_partition(states, generators):
    unseen = set(states)
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {seed}
        queue = deque([seed])
        while queue:
            current = queue.popleft()
            for generator in generators:
                nxt = generator(current)
                if nxt not in orbit:
                    orbit.add(nxt)
                    queue.append(nxt)
        unseen -= orbit
        orbits.append(frozenset(orbit))
    return tuple(sorted((len(o) for o in orbits)))


def generated_maps(generators, states):
    """Enumerate the generated permutation group by its action on all states."""
    identity = tuple(range(len(states)))
    index = {state: i for i, state in enumerate(states)}
    perms = [tuple(index[g(state)] for state in states) for g in generators]
    seen = {identity: (i for i in range(len(states)))}
    queue = deque([identity])
    while queue:
        p = queue.popleft()
        for g in perms:
            composed = tuple(g[p[i]] for i in range(len(states)))
            if composed not in seen:
                seen[composed] = None
                queue.append(composed)
    return len(seen)


def regular_word_images(base, generators):
    return tuple(apply_word(base, generators, eps)
                 for eps in product((0, 1), repeat=len(generators)))


def audit():
    c = complement
    t = exchange_trigrams
    label_orbits = orbit_partition(LABELS, (c, t))

    doubled = tuple((sheet, label) for sheet in (0, 1) for label in LABELS)

    def j(state):
        sheet, label = state
        return 1 - sheet, label

    def c2(state):
        sheet, label = state
        return sheet, c(label)

    def t2(state):
        sheet, label = state
        return sheet, t(label)

    doubled_orbits = orbit_partition(doubled, (j, c2, t2))
    canonical_generators = tuple(
        (lambda x, i=i: tuple(bit ^ (1 if j == i else 0)
                              for j, bit in enumerate(x)))
        for i in range(6)
    )
    cube = tuple(product((0, 1), repeat=6))
    canonical_group_order = generated_maps(canonical_generators, cube)
    canonical_orbit = orbit_partition(cube, canonical_generators)
    canonical_images = regular_word_images((0, 0, 0, 0, 0, 0),
                                           canonical_generators)

    return {
        "q6_label_count": len(LABELS),
        "label_group_order_CT": generated_maps((c, t), LABELS),
        "label_orbit_count_CT": len(label_orbits),
        "label_orbit_sizes_CT": {k: label_orbits.count(k)
                                 for k in sorted(set(label_orbits))},
        "doubled_state_count": len(doubled),
        "doubled_group_order_JCT": generated_maps((j, c2, t2), doubled),
        "doubled_orbit_count_JCT": len(doubled_orbits),
        "doubled_orbit_sizes_JCT": {k: doubled_orbits.count(k)
                                    for k in sorted(set(doubled_orbits))},
        "canonical_reference_group_order": canonical_group_order,
        "canonical_reference_orbit_count": len(canonical_orbit),
        "canonical_reference_distinct_word_images": len(set(canonical_images)),
        "status": "EXACT_CERTIFICATE",
    }


if __name__ == "__main__":
    result = audit()
    for key, value in result.items():
        print(f"{key}: {value}")
    assert result["q6_label_count"] == 64
    assert result["label_group_order_CT"] == 4
    assert result["label_orbit_count_CT"] == 20
    assert result["label_orbit_sizes_CT"] == {2: 8, 4: 12}
    assert result["doubled_state_count"] == 128
    assert result["doubled_group_order_JCT"] == 8
    assert result["doubled_orbit_count_JCT"] == 20
    assert result["canonical_reference_group_order"] == 64
    assert result["canonical_reference_orbit_count"] == 1
    assert result["canonical_reference_distinct_word_images"] == 64
