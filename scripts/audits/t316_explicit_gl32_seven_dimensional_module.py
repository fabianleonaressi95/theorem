#!/usr/bin/env python3
"""Explicit integral 7D GL(3,2)-module and its S4-sign line.

The model is the augmentation submodule of the permutation action on the
8 left cosets of a subgroup 7:3. All matrices are integral in the basis
e_i-e_0 (i=1,...,7). No external dependencies.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd

IDENTITY = (1, 2, 4)
PAIRS = tuple(combinations(range(4), 2))
PAIR_INDEX = {pair: i for i, pair in enumerate(PAIRS)}
PAIR_TO_VECTOR = (2, 4, 6, 7, 5, 3)

# A has order 7, B has order 3 and B A B^{-1}=A^2.
A7 = (2, 4, 3)
B3 = (1, 4, 6)
# T has order 2; <A7,B3,T> is all GL(3,2).
T2 = (1, 2, 5)


def apply_linear(matrix, vector):
    out = 0
    for bit, column in enumerate(matrix):
        if vector & (1 << bit):
            out ^= column
    return out


def compose(a, b):
    """Matrix product a*b, represented by images of basis vectors."""
    return tuple(apply_linear(a, column) for column in b)


def independent(columns):
    a, b, c = columns
    return len({0, a, b, c, a ^ b, a ^ c, b ^ c, a ^ b ^ c}) == 8


def all_gl32():
    return tuple(
        columns for columns in product(range(1, 8), repeat=3)
        if independent(columns)
    )


def closure(generators):
    subgroup = {IDENTITY}
    frontier = [IDENTITY]
    while frontier:
        x = frontier.pop()
        for g in generators:
            for y in (compose(x, g), compose(g, x)):
                if y not in subgroup:
                    subgroup.add(y)
                    frontier.append(y)
    return subgroup


def inverse_table(group):
    result = {}
    for g in group:
        for h in group:
            if compose(g, h) == IDENTITY and compose(h, g) == IDENTITY:
                result[g] = h
                break
        assert g in result
    return result


def element_order(g):
    x = IDENTITY
    for n in range(1, 169):
        x = compose(x, g)
        if x == IDENTITY:
            return n
    raise AssertionError("order exceeds 168")


def conjugacy_classes(group, inverses):
    unseen = set(group)
    classes = []
    while unseen:
        x = min(unseen)
        cls = {compose(compose(g, x), inverses[g]) for g in group}
        assert cls <= unseen
        classes.append((element_order(x), cls))
        unseen.difference_update(cls)
    return sorted(classes, key=lambda item: (item[0], min(item[1])))


def left_cosets(subgroup):
    unseen = set(all_gl32())
    cosets = []
    while unseen:
        representative = min(unseen)
        coset = {compose(representative, h) for h in subgroup}
        cosets.append(coset)
        unseen.difference_update(coset)
    return tuple(cosets)


def coset_permutation(g, cosets, index):
    image = []
    for coset in cosets:
        translated = frozenset(compose(g, x) for x in coset)
        image.append(index[translated])
    return tuple(image)


def representation_matrix(g, cosets, index):
    """Matrix on b_j=e_j-e_0, j=1,...,7, in column convention."""
    perm = coset_permutation(g, cosets, index)
    matrix = [[0] * 7 for _ in range(7)]
    for j in range(1, 8):
        if perm[j] != 0:
            matrix[perm[j] - 1][j - 1] += 1
        if perm[0] != 0:
            matrix[perm[0] - 1][j - 1] -= 1
    return tuple(tuple(row) for row in matrix)


def matmul(a, b):
    n, m, p = len(a), len(b), len(b[0])
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(m)) for j in range(p))
        for i in range(n)
    )


def matadd_inplace(a, b):
    for i in range(len(a)):
        for j in range(len(a[0])):
            a[i][j] += b[i][j]


def mat_equal_scaled(a, b, scale):
    return all(a[i][j] == scale * b[i][j]
               for i in range(len(a)) for j in range(len(a[0])))


def rank_over_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                factor = a[r][col]
                a[r] = [x - factor * y
                        for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def permutation_sign(p):
    inversions = sum(p[i] > p[j]
                     for i in range(len(p)) for j in range(i + 1, len(p)))
    return -1 if inversions % 2 else 1


def s4_matrix(p):
    images = [None] * 8
    images[1] = 1
    for i, pair in enumerate(PAIRS):
        image_pair = tuple(sorted((p[pair[0]], p[pair[1]])))
        images[PAIR_TO_VECTOR[i]] = PAIR_TO_VECTOR[PAIR_INDEX[image_pair]]
    matrix = tuple(images[1 << bit] for bit in range(3))
    assert all(apply_linear(matrix, x) == images[x] for x in range(1, 8))
    return matrix


def vector_image(matrix, vector):
    return tuple(sum(matrix[i][j] * vector[j] for j in range(7))
                 for i in range(7))


def build_audit():
    group = all_gl32()
    assert len(group) == 168 and len(set(group)) == 168
    inverses = inverse_table(group)

    assert element_order(A7) == 7
    assert element_order(B3) == 3
    assert element_order(T2) == 2
    assert compose(compose(B3, A7), inverses[B3]) == compose(A7, A7)
    subgroup_21 = closure((A7, B3))
    assert len(subgroup_21) == 21
    assert len(closure((A7, B3, T2))) == 168

    cosets = left_cosets(subgroup_21)
    assert len(cosets) == 8 and all(len(c) == 21 for c in cosets)
    coset_index = {frozenset(c): i for i, c in enumerate(cosets)}
    perms = {g: coset_permutation(g, cosets, coset_index) for g in group}
    assert len(set(perms.values())) == 168  # faithful 8-point action

    reps = {g: representation_matrix(g, cosets, coset_index) for g in group}
    # Exact representation law on all 168^2 pairs.
    for g in group:
        for h in group:
            assert matmul(reps[g], reps[h]) == reps[compose(g, h)]

    classes = conjugacy_classes(group, inverses)
    class_sizes = tuple(len(c) for _, c in classes)
    class_orders = tuple(order for order, _ in classes)
    assert class_sizes == (1, 21, 56, 42, 24, 24)
    assert class_orders == (1, 2, 3, 4, 7, 7)
    character = tuple(sum(reps[next(iter(c))][i][i] for i in range(7))
                      for _, c in classes)
    assert character == (7, -1, 1, -1, 0, 0)
    assert sum(size * value * value
               for size, value in zip(class_sizes, character)) == 168

    # Embed S4 as the stabilizer of the nonzero vector 001.
    s4 = {p: s4_matrix(p) for p in permutations(range(4))}
    s4_image = set(s4.values())
    point_stabilizer = {g for g in group if apply_linear(g, 1) == 1}
    assert len(s4_image) == len(point_stabilizer) == 24
    assert s4_image == point_stabilizer

    # S = sum_{g in S4} sign(g) rho(g); P_sign=S/24.
    sign_sum = [[0] * 7 for _ in range(7)]
    for p, g in s4.items():
        matadd_inplace(sign_sum, reps[g] if permutation_sign(p) == 1
                       else tuple(tuple(-x for x in row) for row in reps[g]))
    assert matmul(sign_sum, sign_sum) == tuple(
        tuple(24 * sign_sum[i][j] for j in range(7)) for i in range(7)
    )
    assert rank_over_q(sign_sum) == 1

    column = next(j for j in range(7)
                  if any(sign_sum[i][j] for i in range(7)))
    v = [sign_sum[i][column] for i in range(7)]
    divisor = 0
    for x in v:
        divisor = gcd(divisor, abs(x))
    v = tuple(x // divisor for x in v)
    assert v == (-1, 1, 1, -1, -1, 1, 1)
    for p, g in s4.items():
        expected = tuple(permutation_sign(p) * x for x in v)
        assert vector_image(reps[g], v) == expected

    return {
        "GL(3,2)_order": len(group),
        "generators_as_column_images": {
            "A_order_7": list(A7),
            "B_order_3": list(B3),
            "T_order_2": list(T2),
        },
        "explicit_7x7_generator_matrices": {
            "A_order_7": [list(row) for row in reps[A7]],
            "B_order_3": [list(row) for row in reps[B3]],
            "T_order_2": [list(row) for row in reps[T2]],
        },
        "relations_checked": [
            "B A B^{-1}=A^2",
            "<A,B> has order 21",
            "<A,B,T>=GL(3,2)",
        ],
        "subgroup_7_3_order": len(subgroup_21),
        "coset_action": "faithful action on 8 left cosets of 7:3",
        "augmentation_dimension": 7,
        "representation_law": "PASS for all 168^2 pairs",
        "character_class_sizes": list(class_sizes),
        "character_class_orders": list(class_orders),
        "augmentation_character": list(character),
        "irreducibility_inner_product": "1",
        "S4_point_stabilizer_order": len(point_stabilizer),
        "S4_sign_projector_rank": 1,
        "S4_sign_line_basis_vector": list(v),
        "status": "EXACT_INTEGRAL_7D_MODULE_AND_SIGN_LINE",
    }


if __name__ == "__main__":
    for key, value in build_audit().items():
        print(f"{key}: {value}")
