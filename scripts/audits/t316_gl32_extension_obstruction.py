#!/usr/bin/env python3
"""Exact obstruction to extending the Q6 sign multiplicity action to GL(3,2)."""
from itertools import combinations, permutations

PAIRS = tuple(combinations(range(4), 2))
PAIR_INDEX = {p: i for i, p in enumerate(PAIRS)}
PAIR_TO_VECTOR = (2, 4, 6, 7, 5, 3)
IDENTITY = (1, 2, 4)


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


def generated_subgroup(generators):
    seen = {IDENTITY}
    frontier = [IDENTITY]
    while frontier:
        x = frontier.pop()
        for g in generators:
            y = compose(x, g)
            if y not in seen:
                seen.add(y)
                frontier.append(y)
    return seen


def build_audit():
    gl = all_gl32()
    assert len(gl) == 168
    inverses = inverse_table(gl)
    perms = tuple(permutations(range(4)))
    s4_matrices = {p: pair_action_matrix(p) for p in perms}
    s4_image = set(s4_matrices.values())
    assert len(s4_image) == 24
    assert all(apply_linear(g, 1) == 1 for g in s4_image)
    point_stabilizer = {g for g in gl if apply_linear(g, 1) == 1}
    assert len(point_stabilizer) == 24
    assert point_stabilizer == s4_image

    even_matrices = {s4_matrices[p] for p in perms if perm_sign(p) == 1}
    assert len(even_matrices) == 12
    normal_closure_generators = {
        compose(compose(g, a), inverses[g]) for g in gl for a in even_matrices
    }
    normal_closure = generated_subgroup(normal_closure_generators)
    assert len(normal_closure) == 168
    assert normal_closure == set(gl)

    odd_matrix = s4_matrices[(1, 0, 2, 3)]
    assert odd_matrix != IDENTITY
    return {
        "GL(3,2)_order": len(gl),
        "S4_point_stabilizer_order": len(point_stabilizer),
        "Q6_axis_labels": [list(p) for p in PAIRS],
        "axis_to_Fano_vector_masks": list(PAIR_TO_VECTOR),
        "S4_action_match": "PASS",
        "A4_order": len(even_matrices),
        "normal_closure_of_A4_in_GL32": len(normal_closure),
        "extension_obstruction": (
            "If rho|S4=sgn(.)*I_7, A4 lies in ker(rho); "
            "normal closure(A4)=GL(3,2), so rho is trivial, "
            "contradicting rho(transposition)=-I_7."
        ),
        "scope": (
            "Rules out extending scalar-sign action on the 7D sign-isotypic space; "
            "the multiplicity space itself has trivial S4 action, so any "
            "GL(3,2) extension there is forced trivial. It does not rule out "
            "an action on all H2 "
            "that moves the S4-sign isotypic subspace."
        ),
        "status": "EXACT_FINITE_GROUP_OBSTRUCTION",
    }


if __name__ == "__main__":
    result = build_audit()
    print("T316 GL(3,2) extension obstruction: PASS")
    for key, value in result.items():
        print(f"{key}: {value}")
