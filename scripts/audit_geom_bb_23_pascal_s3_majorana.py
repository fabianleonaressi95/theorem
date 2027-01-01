#!/usr/bin/env python3
"""Exact finite audit: Pascal S3 -> SO(3) on two Majorana channels."""
from itertools import permutations, product


def parity(p):
    inv = sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
    return -1 if inv % 2 else 1


def perm_matrix(p):
    # Column convention: P e_j = e_{p(j)}.
    return tuple(tuple(int(i == p[j]) for j in range(3)) for i in range(3))


def scale(a, k):
    return tuple(tuple(k * x for x in row) for row in a)


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a[0])))


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def det3(a):
    return (a[0][0] * (a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1] * (a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2] * (a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def compose(a, b):
    return tuple(a[b[i]] for i in range(3))


def block_diag(a, b):
    z = ((0,0,0),(0,0,0),(0,0,0))
    return tuple(tuple((a if i < 3 and j < 3 else
                        b if i >= 3 and j >= 3 else z)[i if i < 3 else i-3][j if j < 3 else j-3]
                       for j in range(6)) for i in range(6))


def j_matrix(q):
    qt = transpose(q)
    return tuple(tuple(0 if i < 3 and j < 3 else
                       -qt[i][j-3] if i < 3 else
                       q[i-3][j] if j < 3 else 0
                       for j in range(6)) for i in range(6))


def audit():
    perms = tuple(permutations(range(3)))
    pmat = {p: perm_matrix(p) for p in perms}
    rot = {p: scale(pmat[p], parity(p)) for p in perms}
    assert len(set(rot.values())) == 6
    I3, I6 = eye(3), eye(6)

    for p, r in rot.items():
        assert mm(transpose(r), r) == I3
        assert det3(r) == 1

    rep_checks = 0
    for p, q in product(perms, repeat=2):
        assert mm(rot[p], rot[q]) == rot[compose(p, q)]
        rep_checks += 1

    # Test every relative frame Q in this exact S3 rotation subgroup.
    covariance_checks = 0
    group_action_checks = 0
    for qframe in rot.values():
        for sl, sr in product(perms, repeat=2):
            rl, rr = rot[sl], rot[sr]
            d = block_diag(rl, rr)
            qnew = mm(mm(rr, qframe), transpose(rl))
            lhs = mm(mm(d, j_matrix(qframe)), transpose(d))
            assert lhs == j_matrix(qnew)
            covariance_checks += 1

        # Action composition on relative frames.
        for gl1, gr1, gl2, gr2 in product(perms, repeat=4):
            q1 = mm(mm(rot[gr2], qframe), transpose(rot[gl2]))
            q2 = mm(mm(rot[gr1], q1), transpose(rot[gl1]))
            gleft, gright = compose(gl1, gl2), compose(gr1, gr2)
            qdirect = mm(mm(rot[gright], qframe), transpose(rot[gleft]))
            assert q2 == qdirect
            group_action_checks += 1

    # Diagonal action fixes the reference relative frame Q=I.
    diagonal_checks = 0
    for p in perms:
        assert mm(mm(rot[p], I3), transpose(rot[p])) == I3
        diagonal_checks += 1

    # Independent actions move Q=I for at least one pair.
    independent_nontrivial = 0
    for sl, sr in product(perms, repeat=2):
        qnew = mm(rot[sr], transpose(rot[sl]))
        if qnew != I3:
            independent_nontrivial += 1
    assert independent_nontrivial > 0

    return {
        "status": "PASS",
        "S3_elements": len(perms),
        "distinct_SO3_matrices": len(set(rot.values())),
        "determinant_checks": 6,
        "orthogonality_checks": 6,
        "representation_law_checks": rep_checks,
        "two_channel_covariance_checks": covariance_checks,
        "relative_frame_action_composition_checks": group_action_checks,
        "diagonal_Q_equals_I_fixed_checks": diagonal_checks,
        "independent_pairs_moving_Q_equals_I": independent_nontrivial,
        "all_arithmetic_exact": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
