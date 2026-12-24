#!/usr/bin/env python3
"""Exact rank-two B6 representation and equivariant-cochain obstruction.

Wilson's double-partition classification gives
dim V_(lambda+,lambda-) = binom(6,m) f(lambda+) f(lambda-),
where m=|lambda+| and f is the Specht dimension from the hook-length formula.
This script enumerates the dimensions, the four one-dimensional characters,
the edge stabilizer constraints, and the resulting alternating face defect.
All computations are exact integers.
"""
from math import comb, factorial, prod


def partitions(n: int, maximum: int | None = None):
    if n == 0:
        yield ()
        return
    if maximum is None:
        maximum = n
    for first in range(min(n, maximum), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def specht_dimension(shape: tuple[int, ...]) -> int:
    n = sum(shape)
    if n == 0:
        return 1
    hooks = []
    for row, row_length in enumerate(shape):
        for col in range(row_length):
            below = sum(1 for later in shape[row + 1:] if later > col)
            right = row_length - col - 1
            hooks.append(right + below + 1)
    result, remainder = divmod(factorial(n), prod(hooks))
    assert remainder == 0
    return result


def weight(x: int) -> int:
    return x.bit_count()


def alternating_sign(x: int) -> int:
    return -1 if weight(x) % 2 else 1


def main() -> None:
    irreducible_dimensions = {}
    for m in range(7):
        dimensions = sorted({
            comb(6, m) * specht_dimension(lp) * specht_dimension(lm)
            for lp in partitions(m)
            for lm in partitions(6 - m)
        })
        irreducible_dimensions[m] = dimensions

    assert irreducible_dimensions == {
        0: [1, 5, 9, 10, 16],
        1: [6, 24, 30, 36],
        2: [15, 30, 45],
        3: [20, 40, 80],
        4: [15, 30, 45],
        5: [6, 24, 30, 36],
        6: [1, 5, 9, 10, 16],
    }
    assert all(d != 2 for ds in irreducible_dimensions.values() for d in ds)

    # The four 1D characters are chi_(alpha,beta):
    # (-1)^(alpha * sign-flip parity + beta * permutation parity).
    # The unoriented edge stabilizer contains S5 on transverse axes
    # (orientation +1) and the flip of the edge axis (orientation -1).
    characters = []
    allowed = []
    for alpha in (0, 1):
        for beta in (0, 1):
            characters.append((alpha, beta))
            transverse_transposition = -1 if beta else 1
            axial_flip = -1 if alpha else 1
            if transverse_transposition == 1 and axial_flip == -1:
                allowed.append((alpha, beta))
    assert characters == [(0, 0), (0, 1), (1, 0), (1, 1)]
    assert allowed == [(1, 0)]  # sign of total coordinate flips, epsilon

    # An epsilon-equivariant edge cochain is forced to have
    # theta_i(x) = (-1)^wt(x) v. Check its square defect on every Q6 face.
    faces = 0
    for i in range(6):
        for j in range(i + 1, 6):
            for x in range(64):
                if (x >> i) & 1 or (x >> j) & 1:
                    continue
                s = alternating_sign(x)
                defect = (
                    s
                    + alternating_sign(x | (1 << i))
                    - alternating_sign(x | (1 << j))
                    - s
                )
                assert defect == 0
                faces += 1
    assert faces == 240

    print({
        "group": "B6 = (C2)^6 semidirect S6",
        "irreducible_dimensions_by_m": irreducible_dimensions,
        "two_dimensional_irreducibles": 0,
        "all_rank_two_rational_representations_split_over_Q_into_1D_characters": True,
        "one_dimensional_characters": characters,
        "characters_surviving_edge_stabilizer": allowed,
        "forced_equivariant_edge_cochain": "theta_i(x)=(-1)^wt(x)*v",
        "square_faces_checked": faces,
        "equivariant_square_defect_always_zero": True,
    })


if __name__ == "__main__":
    main()
