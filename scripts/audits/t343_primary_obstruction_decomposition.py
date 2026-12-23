#!/usr/bin/env python3
"""T343: exact primary decomposition of the T342 integral pairing cokernel.

This derives the elementary-divisor decomposition from the Smith invariant
factors certified in T341/T342. It checks each CRT reconstruction, every
prime-primary order, the global cokernel order, and the group exponent.
It does not construct a different lattice or a unimodular repair.
"""

INVARIANTS = [1, 21, 273, 6825, 81900, 81900, 163800, 163800, 163800]
EXPECTED_PRIMARY_EXPONENTS = {
    2: [2, 2, 3, 3, 3],
    3: [1, 1, 1, 2, 2, 2, 2, 2],
    5: [2, 2, 2, 2, 2, 2],
    7: [1, 1, 1, 1, 1, 1, 1, 1],
    13: [1, 1, 1, 1, 1, 1, 1],
}
EXPECTED_ORDERS = {2: 13, 3: 13, 5: 12, 7: 8, 13: 7}


def factor_integer(n):
    if n < 1:
        raise ValueError("factorization input must be positive")
    factors = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def audit():
    assert all(a > 0 and b % a == 0 for a, b in zip(INVARIANTS, INVARIANTS[1:]))

    primary = {}
    for p in EXPECTED_PRIMARY_EXPONENTS:
        primary[p] = []
    for invariant in INVARIANTS:
        for p, exponent in factor_integer(invariant).items():
            primary.setdefault(p, []).append(exponent)

    for p in primary:
        primary[p].sort()
    assert primary == EXPECTED_PRIMARY_EXPONENTS

    # CRT reconstruction: every invariant is the product of its p-parts.
    reconstructed = []
    for invariant in INVARIANTS:
        factors = factor_integer(invariant)
        value = 1
        for p, exponent in factors.items():
            value *= p ** exponent
        reconstructed.append(value)
    assert reconstructed == INVARIANTS

    primary_orders = {
        p: sum(exponents) for p, exponents in primary.items()
    }
    assert primary_orders == EXPECTED_ORDERS

    global_order = 1
    for invariant in INVARIANTS:
        global_order *= invariant
    assert global_order == 2**13 * 3**13 * 5**12 * 7**8 * 13**7

    primary_exponents = {
        p: max(exponents) for p, exponents in primary.items()
    }
    group_exponent = 1
    for p, exponent in primary_exponents.items():
        group_exponent *= p ** exponent
    assert group_exponent == max(INVARIANTS) == 163800

    return {
        "primary_cyclic_exponents": primary,
        "primary_orders": primary_orders,
        "primary_ranks": {p: len(exponents) for p, exponents in primary.items()},
        "primary_exponents": primary_exponents,
        "cokernel_order": global_order,
        "group_exponent": group_exponent,
        "smith_invariant_factors": INVARIANTS,
        "classification": "EXACT_CERTIFICATE: CRT elementary-divisor decomposition",
        "boundary": "No canonical lattice repair or integral hyperbolic splitting is claimed",
    }


def main():
    result = audit()
    print("T343 PRIMARY OBSTRUCTION DECOMPOSITION")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
