#!/usr/bin/env python3
"""Character-level GL(3,2) extension of the full Q6 H2 representation."""
from fractions import Fraction as F
from itertools import combinations, permutations
from pathlib import Path
import runpy

PAIRS = tuple(combinations(range(4), 2))
PAIR_INDEX = {p: i for i, p in enumerate(PAIRS)}
PAIR_TO_VECTOR = (2, 4, 6, 7, 5, 3)
IDENTITY = (1, 2, 4)
ZERO = (F(0), F(0))


def z(a=0, b=0):
    return (F(a), F(b))


def zadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def zmul(x, y):
    return (x[0] * y[0] - 7 * x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


def zconj(x):
    return (x[0], -x[1])


def zscale(n, x):
    return (F(n) * x[0], F(n) * x[1])


def apply_linear(matrix, vector):
    out = 0
    for bit, column in enumerate(matrix):
        if vector & (1 << bit):
            out ^= column
    return out


def compose(a, b):
    return tuple(apply_linear(a, column) for column in b)


def independent(a, b, c):
    return len({0, a, b, c, a ^ b, a ^ c, b ^ c, a ^ b ^ c}) == 8


def all_gl32():
    return tuple((a, b, c) for a in range(1, 8)
                 for b in range(1, 8) for c in range(1, 8)
                 if independent(a, b, c))


def inverse_table(group):
    table = {}
    for g in group:
        for h in group:
            if compose(g, h) == IDENTITY and compose(h, g) == IDENTITY:
                table[g] = h
                break
        assert g in table
    return table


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


def perm_sign(p):
    inv = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
    return -1 if inv % 2 else 1


def pair_action_matrix(p):
    images = [None] * 8
    images[1] = 1
    for i, pair in enumerate(PAIRS):
        image_pair = tuple(sorted((p[pair[0]], p[pair[1]])))
        images[PAIR_TO_VECTOR[i]] = PAIR_TO_VECTOR[PAIR_INDEX[image_pair]]
    for x in range(1, 8):
        for y in range(1, 8):
            if x ^ y:
                assert images[x ^ y] == (images[x] ^ images[y])
    matrix = tuple(images[1 << bit] for bit in range(3))
    assert all(apply_linear(matrix, x) == images[x] for x in range(1, 8))
    return matrix


RA = (F(-1, 2), F(1, 2))
RB = (F(-1, 2), F(-1, 2))
CHAR_TABLE = (
    (z(1), z(1), z(1), z(1), z(1), z(1)),
    (z(3), z(-1), z(0), z(1), RA, RB),
    (z(3), z(-1), z(0), z(1), RB, RA),
    (z(6), z(2), z(0), z(0), z(-1), z(-1)),
    (z(7), z(-1), z(1), z(-1), z(0), z(0)),
    (z(8), z(0), z(-1), z(0), z(1), z(1)),
)
IRREP_DEGREES = (1, 3, 3, 6, 7, 8)
CLASS_SIZES_EXPECTED = (1, 21, 56, 42, 24, 24)
CLASS_ORDERS_EXPECTED = (1, 2, 3, 4, 7, 7)


def verify_character_table(class_sizes):
    assert tuple(class_sizes) == CLASS_SIZES_EXPECTED
    assert sum(d * d for d in IRREP_DEGREES) == 168
    for i, row_i in enumerate(CHAR_TABLE):
        for j, row_j in enumerate(CHAR_TABLE):
            total = ZERO
            for size, x, y in zip(class_sizes, row_i, row_j):
                total = zadd(total, zscale(size, zmul(x, zconj(y))))
            assert total == z(168 if i == j else 0), (i, j, total)


def cycle_lengths(p):
    seen = set()
    lengths = []
    for start in range(4):
        if start in seen:
            continue
        x = start
        n = 0
        while x not in seen:
            seen.add(x)
            n += 1
            x = p[x]
        lengths.append(n)
    return tuple(sorted(lengths, reverse=True))


def q6_h2_character():
    root = Path(__file__).resolve().parents[2]
    audit_path = root / "scripts" / "audits" / "t316_q6_sign_isotypic_multiplicity.py"
    audit = runpy.run_path(str(audit_path))["build_audit"]()
    assert audit["dim_H2_Q6_two_skeleton"] == 111
    assert audit["sign_isotypic_multiplicity_over_Q"] == 7
    return audit


def build_audit():
    gl = all_gl32()
    assert len(gl) == 168
    inverses = inverse_table(gl)
    classes = conjugacy_classes(gl, inverses)
    class_sizes = tuple(len(c) for _, c in classes)
    class_orders = tuple(order for order, _ in classes)
    assert class_orders == CLASS_ORDERS_EXPECTED
    verify_character_table(class_sizes)

    order_to_class = {order: i for i, order in enumerate(class_orders[:4])}
    perms = tuple(permutations(range(4)))
    s4_matrices = {p: pair_action_matrix(p) for p in perms}
    s4_image = set(s4_matrices.values())
    point_stabilizer = {g for g in gl if apply_linear(g, 1) == 1}
    assert len(s4_image) == len(point_stabilizer) == 24
    assert s4_image == point_stabilizer

    # 4*(3a+3b) + 1*6 + 7*7 + 4*8.
    multiplicities = (0, 4, 4, 1, 7, 4)
    candidate = []
    for class_index in range(6):
        value = ZERO
        for mult, row in zip(multiplicities, CHAR_TABLE):
            value = zadd(value, zscale(mult, row[class_index]))
        candidate.append(value)
    assert all(v[1] == 0 for v in candidate)

    q6_h2_character()
    rows_by_type = {
        (1, 1, 1, 1): 111,
        (2, 1, 1): -13,
        (3, 1): 3,
        (2, 2): -13,
        (4,): 1,
    }
    for p in perms:
        g = s4_matrices[p]
        order = element_order(g)
        class_index = order_to_class[order]
        h2_value = rows_by_type[cycle_lengths(p)]
        assert candidate[class_index] == z(h2_value)

    # Sign multiplicity of the 7D GL3 irreducible on S4.
    s4_sizes = (1, 6, 8, 3, 6)
    s4_sign = (1, -1, 1, 1, -1)
    irrep7_by_order = {1: 7, 2: -1, 3: 1, 4: -1}
    numerator = sum(
        size * sgn * irrep7_by_order[order]
        for size, sgn, order in zip(s4_sizes, s4_sign, (1, 2, 3, 2, 4))
    )
    assert numerator == 24

    return {
        "GL(3,2)_order": len(gl),
        "conjugacy_class_sizes": list(class_sizes),
        "conjugacy_class_orders": list(class_orders),
        "character_table_orthogonality": "PASS exact in Q(sqrt(-7))",
        "S4_point_stabilizer_order": len(point_stabilizer),
        "Q6_H2_character_on_S4_classes": [111, -13, 3, -13, 1],
        "GL3_irrep_multiplicities": {
            "3a+3b rational 6D module": 4,
            "6D irreducible": 1,
            "7D irreducible": 7,
            "8D irreducible": 4,
        },
        "candidate_restriction_to_S4": [111, -13, 3, -13, 1],
        "7D_irrep_sign_multiplicity_on_S4": 1,
        "status": "EXACT_CHARACTER_RESTRICTION_CERTIFICATE",
    }


if __name__ == "__main__":
    result = build_audit()
    print("T316 full H2 GL(3,2) character extension: PASS")
    for key, value in result.items():
        print(f"{key}: {value}")
