#!/usr/bin/env python3
"""Explicit rational 8D irreducible representation of GL(3,2).

It is extracted as the image of the exact central character projector in
the degree-28 permutation module on cosets of an S3 subgroup.
"""
from fractions import Fraction
from itertools import combinations, permutations, product

IDENTITY = (1, 2, 4)
PAIRS = tuple(combinations(range(4), 2))
PAIR_INDEX = {pair: i for i, pair in enumerate(PAIRS)}
PAIR_TO_VECTOR = (2, 4, 6, 7, 5, 3)
S3_INVOLUTION = (1, 2, 5)
S3_THREE_CYCLE = (4, 2, 5)
CHI8 = (8, 0, -1, 0, 1, 1)


def apply_linear(matrix, vector):
    out = 0
    for bit, column in enumerate(matrix):
        if vector & (1 << bit):
            out ^= column
    return out


def compose(a, b):
    return tuple(apply_linear(a, column) for column in b)


def independent(columns):
    a, b, c = columns
    return len({0, a, b, c, a ^ b, a ^ c, b ^ c, a ^ b ^ c}) == 8


def all_gl32():
    return tuple(columns for columns in product(range(1, 8), repeat=3)
                 if independent(columns))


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


def left_cosets(subgroup, group):
    unseen = set(group)
    cosets = []
    while unseen:
        representative = min(unseen)
        coset = {compose(representative, h) for h in subgroup}
        cosets.append(coset)
        unseen.difference_update(coset)
    return tuple(cosets)


def coset_permutation(g, cosets, index):
    return tuple(index[frozenset(compose(g, x) for x in coset)]
                 for coset in cosets)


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


def independent_column_indices(matrix, target_rank):
    selected = []
    current = [[] for _ in matrix]
    current_rank = 0
    for j in range(len(matrix[0])):
        candidate = [row + [matrix[i][j]] for i, row in enumerate(current)]
        new_rank = rank_over_q(candidate)
        if new_rank > current_rank:
            selected.append(j)
            current = candidate
            current_rank = new_rank
            if current_rank == target_rank:
                break
    assert current_rank == target_rank
    return selected


def inverse_matrix(matrix):
    n = len(matrix)
    a = [[Fraction(x) for x in row] +
         [Fraction(int(i == j)) for j in range(n)]
         for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        assert pivot is not None
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [x / scale for x in a[col]]
        for r in range(n):
            if r != col and a[r][col]:
                factor = a[r][col]
                a[r] = [x - factor * y for x, y in zip(a[r], a[col])]
    return tuple(tuple(row[n:]) for row in a)


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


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


def build_audit():
    group = all_gl32()
    assert len(group) == 168
    inverses = inverse_table(group)
    classes = conjugacy_classes(group, inverses)
    class_sizes = tuple(len(c) for _, c in classes)
    class_orders = tuple(order for order, _ in classes)
    assert class_sizes == (1, 21, 56, 42, 24, 24)
    assert class_orders == (1, 2, 3, 4, 7, 7)

    subgroup = closure((S3_INVOLUTION, S3_THREE_CYCLE))
    assert len(subgroup) == 6
    assert element_order(S3_INVOLUTION) == 2
    assert element_order(S3_THREE_CYCLE) == 3
    cosets = left_cosets(subgroup, group)
    assert len(cosets) == 28
    coset_index = {frozenset(c): i for i, c in enumerate(cosets)}
    perms = {g: coset_permutation(g, cosets, coset_index) for g in group}
    assert len(set(perms.values())) == 168

    # Character of the 28-point coset permutation module.
    perm_character = tuple(
        sum(perms[next(iter(c))][i] == i for i in range(28))
        for _, c in classes
    )
    assert perm_character == (28, 4, 1, 0, 0, 0)

    chi8_by_element = {}
    for class_index, (_, cls) in enumerate(classes):
        for g in cls:
            chi8_by_element[g] = CHI8[class_index]

    # M = sum_g chi_8(g) P(g), with central idempotent P_8=M/21.
    projector_numerator = [[0] * 28 for _ in range(28)]
    for g in group:
        weight = chi8_by_element[g]
        if weight:
            for j, i in enumerate(perms[g]):
                projector_numerator[i][j] += weight
    assert rank_over_q(projector_numerator) == 8
    assert matmul(projector_numerator, projector_numerator) == tuple(
        tuple(21 * projector_numerator[i][j] for j in range(28))
        for i in range(28)
    )

    columns = independent_column_indices(projector_numerator, 8)
    basis = tuple(tuple(projector_numerator[i][j] for j in columns)
                  for i in range(28))
    pivot_rows = independent_column_indices(
        tuple(tuple(basis[i][j] for i in range(28)) for j in range(8)), 8
    )
    basis_pivot = tuple(basis[i] for i in pivot_rows)
    basis_pivot_inverse = inverse_matrix(basis_pivot)

    reps = {}
    for g in group:
        perm = perms[g]
        moved_basis = [[Fraction(0)] * 8 for _ in range(28)]
        for old_row in range(28):
            moved_basis[perm[old_row]] = list(basis[old_row])
        moved_pivot = tuple(tuple(moved_basis[i]) for i in pivot_rows)
        matrix = matmul(basis_pivot_inverse, moved_pivot)
        # Verify the full 28-coordinate equation, not just pivot rows.
        assert matmul(basis, matrix) == tuple(tuple(row) for row in moved_basis)
        reps[g] = matrix

    # Verify all representation products exactly.
    for g in group:
        for h in group:
            assert matmul(reps[g], reps[h]) == reps[compose(g, h)]

    character = tuple(
        sum(reps[next(iter(c))][i][i] for i in range(8))
        for _, c in classes
    )
    assert character == CHI8
    norm = sum(size * value * value
               for size, value in zip(class_sizes, character))
    assert norm == 168

    # The Q6 S4 point stabilizer contains no sign constituent in this 8D module.
    s4 = {p: s4_matrix(p) for p in permutations(range(4))}
    point_stabilizer = {g for g in group if apply_linear(g, 1) == 1}
    assert set(s4.values()) == point_stabilizer and len(point_stabilizer) == 24
    sign_projector_numerator = [[Fraction(0)] * 8 for _ in range(8)]
    for p, g in s4.items():
        sign = permutation_sign(p)
        for i in range(8):
            for j in range(8):
                sign_projector_numerator[i][j] += sign * reps[g][i][j]
    assert all(x == 0 for row in sign_projector_numerator for x in row)

    return {
        "GL(3,2)_order": len(group),
        "S3_subgroup_order": len(subgroup),
        "coset_permutation_degree": len(cosets),
        "coset_permutation_character": list(perm_character),
        "central_projector_rank": 8,
        "central_projector_identity": "M^2=21M; P_8=M/21",
        "explicit_8x8_generator_matrices": {
            "A_order_7": [[str(x) for x in row] for row in reps[(2, 4, 3)]],
            "B_order_3": [[str(x) for x in row] for row in reps[(1, 4, 6)]],
            "T_order_2": [[str(x) for x in row] for row in reps[(1, 2, 5)]],
        },
        "representation_law": "PASS for all 168^2 pairs",
        "irreducible_character": list(character),
        "irreducibility_inner_product": norm // 168,
        "S4_sign_projector_rank": 0,
        "status": "EXACT_RATIONAL_8D_MODULE",
    }


if __name__ == "__main__":
    for key, value in build_audit().items():
        print(f"{key}: {value}")
