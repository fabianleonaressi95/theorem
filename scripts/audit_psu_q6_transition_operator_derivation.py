#!/usr/bin/env python3
"""Exact finite audit of currently available PSU/Q6 transition operators.

This script distinguishes the regular six-bit coordinate action from the
known trigram/complement/sheet involutions. It does not infer physical PSU
transitions from a bit encoding.
"""
from collections import Counter, deque
from itertools import product


N = 64
MASK = 0b111111
TRIGRAM_MASK = 0b111


def complement(v: int) -> int:
    return v ^ MASK


def trigram_swap(v: int) -> int:
    lower = v & TRIGRAM_MASK
    upper = (v >> 3) & TRIGRAM_MASK
    return (lower << 3) | upper


def bit_flip(v: int, i: int) -> int:
    return v ^ (1 << i)


def orbit_partition(carrier, generators):
    unseen = set(carrier)
    sizes = []
    while unseen:
        seed = next(iter(unseen))
        orbit = {seed}
        queue = deque([seed])
        while queue:
            x = queue.popleft()
            for g in generators:
                y = g(x)
                if y not in orbit:
                    orbit.add(y)
                    queue.append(y)
        unseen -= orbit
        sizes.append(len(orbit))
    return Counter(sizes)


def audit_label_involutions():
    labels = range(N)
    assert all(complement(complement(v)) == v for v in labels)
    assert all(trigram_swap(trigram_swap(v)) == v for v in labels)
    assert all(complement(trigram_swap(v)) == trigram_swap(complement(v))
               for v in labels)

    fixed_t = sum(trigram_swap(v) == v for v in labels)
    fixed_ct = sum(complement(trigram_swap(v)) == v for v in labels)
    orbits = orbit_partition(labels, (complement, trigram_swap))
    assert fixed_t == fixed_ct == 8
    assert orbits == Counter({2: 8, 4: 12})
    return {
        "fixed_trigram_swap": fixed_t,
        "fixed_complement_after_swap": fixed_ct,
        "orbit_size_histogram": dict(sorted(orbits.items())),
        "orbit_count": sum(orbits.values()),
        "transitive": len(orbits) == 1,
    }


def audit_sheet_exchange():
    carrier = tuple(product((0, 1), range(N)))

    def sheet_swap(state):
        sheet, label = state
        return (1 - sheet, label)

    def lift_c(state):
        sheet, label = state
        return (sheet, complement(label))

    def lift_t(state):
        sheet, label = state
        return (sheet, trigram_swap(label))

    assert all(sheet_swap(sheet_swap(x)) == x for x in carrier)
    orbits = orbit_partition(carrier, (sheet_swap, lift_c, lift_t))
    assert orbits == Counter({2: 16, 4: 24})
    return {
        "carrier_size": len(carrier),
        "orbit_size_histogram": dict(sorted(orbits.items())),
        "orbit_count": sum(orbits.values()),
        "transitive": len(orbits) == 1,
    }


def audit_six_coordinate_flips():
    labels = range(N)
    flips = tuple(
        (lambda i: (lambda v: bit_flip(v, i)))(i)
        for i in range(6)
    )
    for g in flips:
        assert all(g(g(v)) == v for v in labels)
    for i in range(6):
        for j in range(i + 1, 6):
            assert all(flips[i](flips[j](v)) == flips[j](flips[i](v))
                       for v in labels)
    orbits = orbit_partition(labels, flips)
    assert orbits == Counter({64: 1})
    return {
        "generator_count": len(flips),
        "orbit_size_histogram": dict(sorted(orbits.items())),
        "free_transitive": True,
        "physical_derivation": False,
    }


def audit_spherical_spin_holonomy():
    # For a=0, I_03 = 6 J sin(theta) / r0^2 and
    # W_spin = exp[-I_03 gamma^{03}/2], (gamma^{03})^2 = +I.
    # A real boost exp(-eta gamma/2) squares to identity iff eta=0.
    samples = (
        (0.0, 1.0, 1.0, True),   # no rotation
        (1.0, 1.0, 0.0, True),   # axis
        (1.0, 1.0, 1.0, False),  # rotating, off-axis
        (2.0, 3.0, 0.5, False),
    )
    checked = []
    for J, r0, sin_theta, expected_involution in samples:
        eta = 6.0 * J * sin_theta / (r0 * r0)
        is_involution = (eta == 0.0)
        assert is_involution is expected_involution
        checked.append({
            "J": J, "r0": r0, "sin_theta": sin_theta,
            "I_03": eta, "W_squared_is_identity": is_involution,
        })
    return checked


def main():
    label = audit_label_involutions()
    sheet = audit_sheet_exchange()
    flips = audit_six_coordinate_flips()
    spin = audit_spherical_spin_holonomy()
    print("EXACT_CERTIFICATE")
    print(f"known_label_involutions={label}")
    print(f"with_sheet_exchange={sheet}")
    print(f"six_coordinate_flips={flips}")
    print(f"spherical_spin_holonomy={spin}")
    print("PHYSICAL_SIX_TRANSITIONS=OPEN")


if __name__ == "__main__":
    main()
