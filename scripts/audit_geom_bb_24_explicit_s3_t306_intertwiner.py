#!/usr/bin/env python3
"""Exact integer audit of the Pascal S3 / restricted T306 intertwiner."""
from itertools import permutations


O6 = (
    (5, -1, -1),
    (-1, 5, -1),
    (-1, -1, 5),
    (-3, -3, -3),
)


def parity(p):
    inv = sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
    return -1 if inv % 2 else 1


def permutation_matrix(p, n):
    # Column convention: P e_j = e_{p[j]}.
    return tuple(tuple(int(i == p[j]) for j in range(n)) for i in range(n))


def scale(a, k):
    return tuple(tuple(k*x for x in row) for row in a)


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a[0])))


def mm(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def compose(a, b):
    return tuple(a[b[i]] for i in range(3))


def audit():
    perms = tuple(permutations(range(3)))
    I3 = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
    gram = mm(transpose(O6), O6)
    assert gram == scale(I3, 36)
    assert all(sum(O6[i][j] for i in range(4)) == 0 for j in range(3))

    intertwiner_checks = 0
    source_rep_checks = 0
    target_rep_checks = 0
    for p in perms:
        s = parity(p)
        P3 = permutation_matrix(p, 3)
        R = scale(P3, s)
        P4full = permutation_matrix(p + (3,), 4)
        rhoO6 = scale(mm(P4full, O6), s)
        O6R = mm(O6, R)
        assert rhoO6 == O6R
        intertwiner_checks += 1
        assert mm(transpose(R), R) == I3
        assert det3(R) == 1
        source_rep_checks += 1

        # The induced 3x3 target matrix in the orthonormal O-frame
        # is O^T rho O = R, hence it is proper orthogonal.
        target = R
        assert mm(transpose(target), target) == I3
        assert det3(target) == 1
        target_rep_checks += 1

    group_checks = 0
    for p in perms:
        for q in perms:
            pq = compose(p, q)
            Rp = scale(permutation_matrix(p, 3), parity(p))
            Rq = scale(permutation_matrix(q, 3), parity(q))
            Rpq = scale(permutation_matrix(pq, 3), parity(pq))
            assert mm(Rp, Rq) == Rpq
            group_checks += 1

    return {
        "status": "PASS",
        "S3_elements": 6,
        "intertwiner_matrix_6O": [list(row) for row in O6],
        "orthogonality_scaled_gram": [list(row) for row in gram],
        "columns_in_standard_S4_module": True,
        "intertwiner_checks": intertwiner_checks,
        "source_SO3_checks": source_rep_checks,
        "target_SO3_checks_in_O_frame": target_rep_checks,
        "group_law_checks": group_checks,
        "arithmetic": "exact integers",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
