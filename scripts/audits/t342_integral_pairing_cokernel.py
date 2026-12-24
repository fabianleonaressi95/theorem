#!/usr/bin/env python3
"""T342: exact cokernel decomposition for the T341 integral pairing.

Input: the Smith invariant factors printed by the T341 exact integer audit.
This script independently factors those positive integers using trial
division, verifies the invariant-factor divisibility chain, and checks that
their product is the reported index of the pairing image in B1^*.

It classifies the finite cokernel; it does not alter the integral lattices
or turn the non-unimodular pairing into a perfect one.
"""

INVARIANTS = [1, 21, 273, 6825, 81900, 81900, 163800, 163800, 163800]
REPORTED_INDEX = 1153437570130726371582000000000000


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
    assert all(d > 0 for d in INVARIANTS)
    assert all(b % a == 0 for a, b in zip(INVARIANTS, INVARIANTS[1:]))
    index = 1
    for d in INVARIANTS:
        index *= d
    assert index == REPORTED_INDEX

    prime_valuations = {}
    for d in INVARIANTS:
        for p, exponent in factor_integer(d).items():
            prime_valuations[p] = prime_valuations.get(p, 0) + exponent

    expected = {2: 13, 3: 13, 5: 12, 7: 8, 13: 7}
    assert prime_valuations == expected

    nontrivial = [d for d in INVARIANTS if d > 1]
    return {
        "smith_invariant_factors": INVARIANTS,
        "finite_cokernel": " + ".join(f"Z/{d}Z" for d in nontrivial),
        "cokernel_order": index,
        "prime_valuations_of_cokernel_order": prime_valuations,
        "obstruction_primes": sorted(prime_valuations),
        "perfect_pairing": index == 1,
        "classification": "EXACT_CERTIFICATE: finite nontrivial cokernel; pairing is not unimodular",
    }


def main():
    result = audit()
    print("T342 INTEGRAL PAIRING COKERNEL")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
