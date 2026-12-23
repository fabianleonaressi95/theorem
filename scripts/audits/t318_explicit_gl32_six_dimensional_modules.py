#!/usr/bin/env python3
"""Explicit rational 6D GL(3,2) modules for the T316 Q6 H2 extension.

Two inequivalent rational modules are constructed:
  (i) the absolutely irreducible degree-6 augmentation module of the natural
      action on the seven nonzero vectors of F_2^3;
  (ii) the 6D rational form of the Galois pair chi_3 + conjugate(chi_3),
       extracted from the 56-point coset action of a subgroup C3.

All arithmetic is exact (integers and fractions); standard library only.
"""
from fractions import Fraction as F
from itertools import product

IDENTITY = (1, 2, 4)
CLASS_SIZES = (1, 21, 56, 42, 24, 24)
CLASS_ORDERS = (1, 2, 3, 4, 7, 7)
CHI6 = (6, 2, 0, 0, -1, -1)
CHI3_PAIR = (6, -2, 0, 2, -1, -1)


def apply_linear(matrix, vector):
    out = 0
    for bit, column in enumerate(matrix):
        if vector & (1 << bit):
            out ^= column
    return out


def compose(a, b):
    return tuple(apply_linear(a, column) for column in b)


def all_gl32():
    return tuple(
        (a, b, c)
        for a, b, c in product(range(1, 8), repeat=3)
        if len({0, a, b, c, a ^ b, a ^ c, b ^ c, a ^ b ^ c}) == 8
    )


def inverse_table(group):
    inverses = {}
    for g in group:
        for h in group:
            if compose(g, h) == IDENTITY and compose(h, g) == IDENTITY:
                inverses[g] = h
                break
        assert g in inverses
    return inverses


def element_order(g):
    x = IDENTITY
    for n in range(1, 169):
        x = compose(x, g)
        if x == IDENTITY:
            return n
    raise AssertionError("element order exceeds group order")


def conjugacy_classes(group, inverses):
    unseen = set(group)
    classes = []
    while unseen:
        x = min(unseen)
        cls = {compose(compose(g, x), inverses[g]) for g in group}
        assert cls <= unseen
        classes.append((element_order(x), cls))
        unseen.difference_update(cls)
    classes.sort(key=lambda item: (item[0], min(item[1])))
    return classes


def matmul(a, b):
    rows, inner, cols = len(a), len(b), len(b[0])
    out = [[F(0) for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for k in range(inner):
            if a[i][k]:
                aik = a[i][k]
                for j in range(cols):
                    if b[k][j]:
                        out[i][j] += aik * b[k][j]
    return out


def rank_vectors(vectors):
    """Exact rank of a list of row vectors over Q."""
    if not vectors:
        return 0
    a = [[F(x) for x in row] for row in vectors]
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        p = a[rank][col]
        a[rank] = [x / p for x in a[rank]]
        for r in range(m):
            if r != rank and a[r][col]:
                q = a[r][col]
                a[r] = [x - q * y for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == m:
            break
    return rank


def inverse_matrix(a):
    n = len(a)
    aug = [[F(x) for x in row] + [F(int(i == j)) for j in range(n)]
           for i, row in enumerate(a)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col]), None)
        assert pivot is not None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        p = aug[col][col]
        aug[col] = [x / p for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col]:
                q = aug[r][col]
                aug[r] = [x - q * y for x, y in zip(aug[r], aug[col])]
    return [row[n:] for row in aug]


def matrix_equal(a, b):
    return len(a) == len(b) and all(
        len(x) == len(y) and all(u == v for u, v in zip(x, y))
        for x, y in zip(a, b)
    )


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def natural_seven_permutation(g):
    return [apply_linear(g, v) for v in range(1, 8)]


def natural_six_matrix(g):
    """Augmentation action in basis e_2-e_1,...,e_7-e_1."""
    p = natural_seven_permutation(g)
    out = [[0] * 6 for _ in range(6)]
    for j in range(1, 7):
        image_plus = p[j]
        image_minus = p[0]
        if image_plus != 1:
            out[image_plus - 2][j - 1] += 1
        if image_minus != 1:
            out[image_minus - 2][j - 1] -= 1
    return out


def coset_pair_module(group, classes, class_of):
    """Extract chi_3+bar(chi_3) from Q[G/C3], whose dimension is 56."""
    g3 = next(g for g in group if element_order(g) == 3)
    g3sq = compose(g3, g3)
    subgroup = {IDENTITY, g3, g3sq}
    assert len(subgroup) == 3

    def left_coset(g):
        return frozenset(compose(g, h) for h in subgroup)

    cosets = []
    seen = set()
    for g in group:
        c = left_coset(g)
        if c not in seen:
            seen.add(c)
            cosets.append(c)
    assert len(cosets) == 56
    coset_index = {c: i for i, c in enumerate(cosets)}

    permutations = {}
    for g in group:
        p = []
        for c in cosets:
            representative = min(c)
            p.append(coset_index[left_coset(compose(g, representative))])
        assert len(set(p)) == 56
        permutations[g] = p

    # M = sum_g (chi_3(g)+bar(chi_3)(g)) P_g.
    # The rational central idempotent is M/56.
    m = [[0] * 56 for _ in range(56)]
    for g in group:
        weight = CHI3_PAIR[class_of[g]]
        if weight:
            for source, target in enumerate(permutations[g]):
                m[target][source] += weight

    m2 = [[sum(m[i][k] * m[k][j] for k in range(56))
           for j in range(56)] for i in range(56)]
    assert matrix_equal(m2, [[56 * x for x in row] for row in m])
    columns = [[m[i][j] for i in range(56)] for j in range(56)]
    selected = []
    current_rank = 0
    for j, column in enumerate(columns):
        trial = selected + [j]
        trial_rows = [[columns[k][i] for k in trial] for i in range(56)]
        new_rank = rank_vectors(trial_rows)
        if new_rank > current_rank:
            selected.append(j)
            current_rank = new_rank
        if current_rank == 6:
            break
    assert current_rank == 6
    basis = [[m[i][j] for j in selected] for i in range(56)]

    # Select six independent rows of the 56x6 basis matrix.
    pivot_rows = []
    row_rank = 0
    for i, row in enumerate(basis):
        trial = pivot_rows + [i]
        new_rank = rank_vectors([basis[k] for k in trial])
        if new_rank > row_rank:
            pivot_rows.append(i)
            row_rank = new_rank
        if row_rank == 6:
            break
    assert row_rank == 6
    basis_square = [basis[i] for i in pivot_rows]
    basis_square_inv = inverse_matrix(basis_square)

    representation = {}
    for g in group:
        p = permutations[g]
        transformed = [[F(0) for _ in range(6)] for _ in range(56)]
        for source, target in enumerate(p):
            for j in range(6):
                transformed[target][j] = F(basis[source][j])
        transformed_pivots = [transformed[i] for i in pivot_rows]
        coordinates = matmul(basis_square_inv, transformed_pivots)
        reconstructed = matmul(basis, coordinates)
        assert matrix_equal(reconstructed, transformed)
        representation[g] = coordinates

    return representation, {
        "coset_degree": 56,
        "central_projector_denominator": 56,
        "projector_rank": 6,
        "selected_basis_columns": selected,
        "selected_basis_rows": pivot_rows,
    }


def audit():
    group = all_gl32()
    assert len(group) == 168
    inverses = inverse_table(group)
    classes = conjugacy_classes(group, inverses)
    assert tuple(len(c) for _, c in classes) == CLASS_SIZES
    assert tuple(o for o, _ in classes) == CLASS_ORDERS
    class_of = {g: i for i, (_, cls) in enumerate(classes) for g in cls}

    # First rational 6D module: augmentation of the natural 7-point action.
    natural = {g: natural_six_matrix(g) for g in group}
    for g in group:
        for h in group:
            assert matrix_equal(natural[compose(g, h)],
                                matmul(natural[g], natural[h]))
    natural_character = tuple(trace(natural[min(cls)]) for _, cls in classes)
    assert natural_character == CHI6

    # Second rational 6D module: rational form of the Galois-conjugate
    # pair of complex 3D irreducibles.
    pair, extraction = coset_pair_module(group, classes, class_of)
    for g in group:
        for h in group:
            assert matrix_equal(pair[compose(g, h)],
                                matmul(pair[g], pair[h]))
    pair_character = tuple(trace(pair[min(cls)]) for _, cls in classes)
    assert pair_character == CHI3_PAIR

    # The two modules are inequivalent: their characters differ.
    assert natural_character != pair_character

    return {
        "status": "PASS",
        "group_order": 168,
        "class_sizes": list(CLASS_SIZES),
        "class_orders": list(CLASS_ORDERS),
        "natural_6D_character": list(natural_character),
        "natural_6D_model": "augmentation of the seven nonzero F_2^3 points",
        "galois_pair_6D_character": list(pair_character),
        "galois_pair_model": "rational central-isotypic image in Q[G/C3]",
        "galois_pair_extraction": extraction,
        "representation_law_checks_per_module": 168 * 168,
        "modules_inequivalent": True,
        "arithmetic": "EXACT_RATIONAL",
        "cubical_H2_intertwiner": "OPEN",
        "chain_level_GL32_action": "OPEN",
    }


if __name__ == "__main__":
    print(audit())
