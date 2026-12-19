#!/usr/bin/env python3
"""Exact E8-parabolic H3 -> invariant Minkowski (3,1) audit inside E10.

The H3-in-W(E8) inclusion is the rank-three Coxeter parabolic subgroup of
the H4 subgroup of W(E8) constructed by Koca, Koc & Al-Barwani (2001),
J. Phys. A 34, 11201-11213, DOI 10.1088/0305-4470/34/50/303.
The script independently checks the E10 E8-parabolic Lorentz complement,
the timelike vector, and the exact H3/A5 Lorentz representation.
"""
from __future__ import annotations

from collections import deque
from fractions import Fraction
import json

import sympy as sp


# Exact Q(tau), tau^2=tau+1, represented as a+b*tau.
Q = tuple[Fraction, Fraction]
ZERO: Q = (Fraction(0), Fraction(0))
ONE: Q = (Fraction(1), Fraction(0))


def q(a=0, b=0) -> Q:
    return Fraction(a), Fraction(b)


def qadd(x: Q, y: Q) -> Q:
    return x[0] + y[0], x[1] + y[1]


def qneg(x: Q) -> Q:
    return -x[0], -x[1]


def qsub(x: Q, y: Q) -> Q:
    return qadd(x, qneg(y))


def qmul(x: Q, y: Q) -> Q:
    a, b = x
    c, d = y
    # tau^2=tau+1
    return a*c + b*d, a*d + b*c + b*d


def eye(n: int):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def mm(a, b):
    return [[
        qsum([qmul(a[i][k], b[k][j]) for k in range(len(b))])
        for j in range(len(b[0]))
    ] for i in range(len(a))]


def qsum(items):
    out = ZERO
    for item in items:
        out = qadd(out, item)
    return out


def mkey(a):
    return tuple(tuple(x for x in row) for row in a)


def mpow(a, n: int):
    out = eye(len(a))
    for _ in range(n):
        out = mm(out, a)
    return out


def transpose(a):
    return [list(row) for row in zip(*a)]


def det3(m: list[list[Q]]) -> Q:
    return qadd(
        qsub(
            qmul(m[0][0], qsub(qmul(m[1][1], m[2][2]), qmul(m[1][2], m[2][1]))),
            qmul(m[0][1], qsub(qmul(m[1][0], m[2][2]), qmul(m[1][2], m[2][0]))),
        ),
        qmul(m[0][2], qsub(qmul(m[1][0], m[2][1]), qmul(m[1][1], m[2][0]))),
    )


def reflection(root: list[Q]):
    out = eye(3)
    for i in range(3):
        for j in range(3):
            # Compute 2 * (a+b*tau) * (c+d*tau) in Q[tau]/(tau^2-tau-1).
            product = qmul(root[i], root[j])
            out[i][j] = qsub(out[i][j], (2*product[0], 2*product[1]))
    return out


def h3_generators():
    # Dechant's H3 simple roots in orthonormal R^3 coordinates:
    # alpha1=e2, alpha2=-((tau-1)e1+e2+tau*e3)/2, alpha3=e3.
    alpha1 = [q(0), q(1), q(0)]
    alpha2 = [q(Fraction(1, 2), Fraction(-1, 2)), q(Fraction(-1, 2)), q(0, Fraction(-1, 2))]
    alpha3 = [q(0), q(0), q(1)]
    return [reflection(a) for a in (alpha1, alpha2, alpha3)]


def h3_closure(generators):
    identity = eye(3)
    found = {mkey(identity): identity}
    queue = deque([identity])
    while queue:
        current = queue.popleft()
        for generator in generators:
            nxt = mm(current, generator)
            key = mkey(nxt)
            if key not in found:
                found[key] = nxt
                queue.append(nxt)
    return found


def e10_gram():
    s = 2 * sp.eye(10)
    for i in range(7):
        s[i, i+1] = s[i+1, i] = -1
    s[1, 8] = s[8, 1] = -1
    s[8, 9] = s[9, 8] = -1
    return s


def run_audit():
    s = e10_gram()

    # E8 parabolic nodes in the established E10 numbering.
    e8_nodes = [0, 1, 2, 3, 4, 5, 8, 9]
    a = sp.eye(10)[:, e8_nodes]
    g8 = a.T * s * a
    leading_minors = [g8[:i, :i].det() for i in range(1, 9)]

    # Integral basis of the orthogonal complement E8^perp in II_{9,1}.
    b = sp.Matrix.hstack(
        sp.eye(10)[:, 7],
        sp.Matrix([3, 6, 5, 4, 3, 2, 1, 0, 4, 2]),
    )
    complement_gram = b.T * s * b
    timelike = b[:, 0] + 2*b[:, 1]

    h3 = h3_generators()
    identity = eye(3)
    relations = (
        all(mpow(g, 2) == identity for g in h3)
        and mpow(mm(h3[0], h3[1]), 3) == identity
        and mpow(mm(h3[1], h3[2]), 5) == identity
        and mpow(mm(h3[0], h3[2]), 2) == identity
    )
    group = h3_closure(h3)
    dets = [det3(g) for g in group.values()]
    orientation_preserving = sum(d == ONE for d in dets)
    orientation_reversing = sum(d == q(-1) for d in dets)
    all_group_elements_orthogonal = all(
        mm(transpose(g), g) == identity for g in group.values()
    )

    # The invariant Lorentzian subspace is U_H3 (positive 3-space)
    # plus the E8-orthogonal timelike vector. In orthonormal coordinates
    # its generators are diag(S_i,1) and eta=diag(1,1,1,-1).
    eta = [[ONE, ZERO, ZERO, ZERO],
           [ZERO, ONE, ZERO, ZERO],
           [ZERO, ZERO, ONE, ZERO],
           [ZERO, ZERO, ZERO, q(-1)]]
    lorentz_extensions = []
    lorentz_checks = []
    for g in h3:
        lift = [row + [ZERO] for row in g]
        lift.append([ZERO, ZERO, ZERO, ONE])
        lorentz_extensions.append(lift)
        lorentz_checks.append(
            mm(transpose(lift), mm(eta, lift)) == eta
            and all(lift[3][j] == (ONE if j == 3 else ZERO) for j in range(4))
        )

    checks = {
        "E8_parabolic_gram_is_positive_definite": all(x > 0 for x in leading_minors),
        "E8_parabolic_gram_determinant_one": g8.det() == 1,
        "E8_complement_is_orthogonal": a.T*s*b == sp.zeros(8, 2),
        "E8_complement_gram_is_II_1_1": complement_gram == sp.Matrix([[2, -1], [-1, 0]]),
        "chosen_timelike_vector_has_norm_minus_two": (timelike.T*s*timelike)[0] == -2,
        "chosen_timelike_vector_is_orthogonal_to_E8": (a.T*s*timelike) == sp.zeros(8, 1),
        "H3_Coxeter_relations_exact_over_Q_sqrt5": relations,
        "H3_matrix_group_has_order_120": len(group) == 120,
        "all_120_H3_matrices_are_exactly_orthogonal": all_group_elements_orthogonal,
        "orientation_preserving_subgroup_has_order_60": orientation_preserving == 60,
        "orientation_reversing_coset_has_order_60": orientation_reversing == 60,
        "H3_Lorentz_extensions_preserve_eta_and_fix_time_axis": all(lorentz_checks),
    }
    return {
        "checks": checks,
        "all_exact_checks_pass": all(checks.values()),
        "E8_parabolic_nodes": e8_nodes,
        "E8_gram_leading_principal_minors": [int(x) for x in leading_minors],
        "E8_gram_determinant": int(g8.det()),
        "E8_orthogonal_complement_gram": [[int(x) for x in row] for row in complement_gram.tolist()],
        "timelike_vector_E10_simple_root_coordinates": [int(x) for x in timelike],
        "timelike_norm": int((timelike.T*s*timelike)[0]),
        "H3_order": len(group),
        "A5_order": orientation_preserving,
        "H3_relations": ["s_i^2=1", "(s1*s2)^3=1", "(s2*s3)^5=1", "(s1*s3)^2=1"],
        "Lorentz_generator_matrices_exact_Qsqrt5": [
            [[[str(x[0]), str(x[1])] for x in row] for row in lift]
            for lift in lorentz_extensions
        ],
        "Lorentzian_sector": "U_H3^(3,0) direct-sum R*t, metric signature (3,1)",
        "Lorentzian_action": "H3 acts by its standard reflection representation on U_H3 and fixes t; its even subgroup A5 lies in SO^+(3,1).",
        "literature_embedding": "H3 is the rank-three Coxeter parabolic subgroup of the H4 subgroup of W(E8), constructed in Koca-Koc-Al-Barwani (2001); W(E8) embeds as the E8 parabolic subgroup of W(E10).",
        "scope": "This is a nontrivial E10-Weyl-induced Lorentzian action on an invariant 3+1 subspace. It is not the action on the orthogonal complement of the earlier D6 parabolic; that earlier complement remains pointwise fixed.",
    }


def main():
    result = run_audit()
    print(json.dumps(result, indent=2))
    if not result["all_exact_checks_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
