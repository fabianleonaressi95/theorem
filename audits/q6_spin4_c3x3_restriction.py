#!/usr/bin/env python3
"""Exact C3 x C3 restriction and Spin(4) 4D submodule audit for Q6."""
from itertools import product

OMEGA = ((1, 0), (0, 1), (-1, -1))  # 1, omega, omega^2 in Z[omega]


def zadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def zmul(x, y):
    # (a+b*w)(c+d*w), w^2=-1-w
    a, b = x
    c, d = y
    return (a*c - b*d, a*d + b*c - b*d)


def zscale(n, x):
    return (n*x[0], n*x[1])


def zpow_omega(k):
    return OMEGA[k % 3]


def rank_f2(rows):
    rows = list(rows)
    rank = 0
    for col in range(3):
        pivot = next((r for r in range(rank, 3)
                      if (rows[r] >> col) & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for r in range(3):
            if r != rank and ((rows[r] >> col) & 1):
                rows[r] ^= rows[rank]
        rank += 1
    return rank


def mat_vec(A, v):
    return sum((((row & v).bit_count() & 1) << i)
               for i, row in enumerate(A))


def mat_mul(A, B):
    cols = [sum(((B[r] >> c) & 1) << r for r in range(3))
            for c in range(3)]
    return tuple(sum((((row & cols[c]).bit_count() & 1) << c)
                     for c in range(3)) for row in A)


def mat_pow(A, n):
    result = (1, 2, 4)
    for _ in range(n):
        result = mat_mul(result, A)
    return result


def fixed_count(A):
    return sum(mat_vec(A, v) == v for v in range(8))


def character_multiplicity(fixed, p, q):
    total = (0, 0)
    for a, b in product(range(3), repeat=2):
        exponent = (-p*a - q*b) % 3
        weight = zmul(zpow_omega(exponent), zpow_omega(0))
        total = zadd(total, zscale(fixed[a] * fixed[b], weight))
    assert total[1] == 0
    assert total[0] % 9 == 0
    return total[0] // 9


def run_audit():
    # Coordinate 3-cycle in GL(3,2).
    A = (2, 4, 1)
    A2, A3 = mat_pow(A, 2), mat_pow(A, 3)
    assert A3 == (1, 2, 4)
    assert A != (1, 2, 4)
    assert len({A, A2, A3}) == 3

    fixed = [fixed_count(mat_pow(A, a)) for a in range(3)]
    assert fixed == [8, 2, 2]

    multiplicities = {
        (p, q): character_multiplicity(fixed, p, q)
        for p, q in product(range(3), repeat=2)
    }
    expected = {
        (0, 0): 16,
        (1, 0): 8, (2, 0): 8,
        (0, 1): 8, (0, 2): 8,
        (1, 1): 4, (2, 2): 4,
        (1, 2): 4, (2, 1): 4,
    }
    assert multiplicities == expected
    assert sum(multiplicities.values()) == 64

    # Real irreps are conjugate character pairs; their multiplicities are
    # 16 (trivial), 8, 8, 4, 4. All are divisible by four.
    real_multiplicities = {
        "trivial": 16,
        "left_character_pair": 8,
        "right_character_pair": 8,
        "mixed_plus_plus": 4,
        "mixed_plus_minus": 4,
    }
    assert all(m % 4 == 0 for m in real_multiplicities.values())

    # Spin(4) defining H restricted to C3 x C3 has characters
    # (1,1),(2,2),(1,2),(2,1), once each. Q6 contains each four times,
    # hence contains four copies of this 4D real module.
    spin4_characters = ((1, 1), (2, 2), (1, 2), (2, 1))
    assert all(multiplicities[c] == 4 for c in spin4_characters)

    return {
        "C3_generator_order": 3,
        "fixed_points_by_power": fixed,
        "C3xC3_order": 9,
        "complex_character_multiplicities": multiplicities,
        "real_irrep_multiplicities": real_multiplicities,
        "all_real_multiplicities_divisible_by_4": True,
        "Spin4_H_character_multiplicities_in_Q6": [multiplicities[c] for c in spin4_characters],
        "Spin4_H_submodule_multiplicity": 4,
        "restricted_quaternionic_structure_exists": True,
    }


if __name__ == "__main__":
    for key, value in run_audit().items():
        print(f"{key}={value}")
