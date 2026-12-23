#!/usr/bin/env python3
"""T344: exact local-prime profile of the T343 noncanonical overlattice.

Inputs are the exact T343 CI certificate: the rational section has common
 denominator 10,810,800, the overlattice index is 267205347496484071240686120000000000000,
and the original pairing cokernel order is 1153437570130726371582000000000000.
This audit factors these integers independently and compares their local
valuations. It does not construct a preferred geometric lattice.
"""

SECTION_DENOMINATOR = 10810800
OVERLATTICE_INDEX = 267205347496484071240686120000000000000
ORIGINAL_COKERNEL_ORDER = 1153437570130726371582000000000000
EXPECTED_SECTION_FACTORS = {2: 4, 3: 3, 5: 2, 7: 1, 11: 1, 13: 1}
EXPECTED_INDEX_FACTORS = {2: 15, 3: 17, 5: 13, 7: 8, 11: 1, 13: 8}
EXPECTED_COKERNEL_FACTORS = {2: 13, 3: 13, 5: 12, 7: 8, 13: 7}


def factor_integer(n):
    if n < 1:
        raise ValueError("factorization input must be positive")
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def reconstruct(factors):
    value = 1
    for p, exponent in factors.items():
        value *= p ** exponent
    return value


def audit():
    section = factor_integer(SECTION_DENOMINATOR)
    index = factor_integer(OVERLATTICE_INDEX)
    cokernel = factor_integer(ORIGINAL_COKERNEL_ORDER)
    assert section == EXPECTED_SECTION_FACTORS
    assert index == EXPECTED_INDEX_FACTORS
    assert cokernel == EXPECTED_COKERNEL_FACTORS
    assert reconstruct(section) == SECTION_DENOMINATOR
    assert reconstruct(index) == OVERLATTICE_INDEX
    assert reconstruct(cokernel) == ORIGINAL_COKERNEL_ORDER

    assert OVERLATTICE_INDEX % ORIGINAL_COKERNEL_ORDER == 0
    quotient = OVERLATTICE_INDEX // ORIGINAL_COKERNEL_ORDER
    quotient_factors = {p: index[p] - cokernel.get(p, 0)
                        for p in index
                        if index[p] - cokernel.get(p, 0) > 0}
    assert quotient == 231660
    assert quotient_factors == {2: 2, 3: 4, 5: 1, 11: 1, 13: 1}
    assert reconstruct(quotient_factors) == quotient

    return {
        "section_common_denominator": SECTION_DENOMINATOR,
        "section_denominator_prime_factors": section,
        "overlattice_index": OVERLATTICE_INDEX,
        "overlattice_index_prime_factors": index,
        "original_cokernel_order": ORIGINAL_COKERNEL_ORDER,
        "original_cokernel_prime_factors": cokernel,
        "overlattice_index_over_cokernel_order": quotient,
        "index_to_cokernel_valuation_difference": quotient_factors,
        "new_prime_in_overlattice_index": 11,
        "classification": "EXACT_CERTIFICATE: arithmetic factorization of T343 index",
        "geometric_canonicity": "OPEN",
    }


def main():
    result = audit()
    print("T344 OVERLATTICE LOCAL INDEX AUDIT")
    for key, value in result.items():
        print(f"{key}={value}")
    print("BOUNDARY: no geometric or functorial canonicity inferred")
    print("PASS")


if __name__ == "__main__":
    main()
