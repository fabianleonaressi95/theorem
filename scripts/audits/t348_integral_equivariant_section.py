#!/usr/bin/env python3
"""T348: exact integer feasibility for a D12-equivariant section.

Parameterize every integral right inverse using the Smith decomposition of
the surjective integral pairing P. This reduces 135 matrix entries to the
54 integral coordinates of the rank-six kernel, without weakening the
integer-feasibility decision. Column-HNF tests exact lattice membership.
"""
from __future__ import annotations

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

from t347_integral_d12_module_actions import audit as t347_audit, integral_action
from adiprasito_torus_c4_degree3_pairing import D1, D2, D3
from t345_equivariant_lsop_d12 import audit as lsop_audit, simplicial_automorphisms, dihedral_parameters
from t346_equivariant_artin_pairing import (
    quotient_relations, quotient_map, integral_image,
    multiplication_pairing, action_on_quotient,
)


def domain_matrix(P):
    return DomainMatrix(
        [[ZZ(int(P[i, j])) for j in range(P.cols)] for i in range(P.rows)],
        (P.rows, P.cols), ZZ,
    )


def build_reduced_integral_system(generator_only=False, generator_parameters=None):
    _, C, orbit = lsop_audit()
    _, R1, R2, R3 = quotient_relations(C)
    Q1, free1 = quotient_map(R1)
    Q2, free2 = quotient_map(R2)
    Q3, free3 = quotient_map(R3)
    d1, H1 = integral_image(Q1)
    d2, H2 = integral_image(Q2)
    d3, H3 = integral_image(Q3)
    L1, L2, L3 = H1 / d1, H2 / d2, H3 / d3

    Bq, top, _ = multiplication_pairing(C, Q3, free1, free2)
    top_coordinate = (Q3 * Matrix([1 if m == top else 0 for m in D3]))[0]
    top_generator = L3[0, 0]
    Pq = (L1.T * Bq * L2) * (top_coordinate / top_generator)
    assert all(x.q == 1 for x in Pq)
    P = Pq.applyfunc(int)
    assert P.shape == (9, 15) and P.rank() == 9

    # T347 certifies this integral pairing is surjective (Smith invariants 1).
    smith, left, right = smith_normal_decomp(domain_matrix(P))
    S = Matrix(left.to_list())
    T = Matrix(right.to_list())
    A_smith = Matrix(smith.to_list())
    assert A_smith.shape == (9, 15)
    assert A_smith == S * P * T
    assert all(abs(int(A_smith[i, i])) == 1 for i in range(9))
    assert S.det() in (1, -1) and T.det() in (1, -1)

    # P*T*[S;0] = I_9; the final six columns of T form ker_Z(P).
    lift = Matrix.vstack(S, Matrix.zeros(6, 9))
    R0 = T * lift
    K = T[:, 9:15]
    assert R0.shape == (15, 9) and K.shape == (15, 6)
    assert P * R0 == Matrix.eye(9)
    assert P * K == Matrix.zeros(9, 6)
    assert all(x.q == 1 for x in R0) and all(x.q == 1 for x in K)

    _, autos = simplicial_automorphisms()
    actions = []
    actions_by_parameter = {}
    for p in autos:
        T1 = integral_action(Q1, free1, D1, p, L1)
        T2 = integral_action(Q2, free2, D2, p, L2)
        T3q = action_on_quotient(Q3, free3, D3, p)
        T3 = (L3.inv() * T3q * L3)[0, 0]
        assert T3.q == 1 and abs(int(T3)) == 1
        chi = int(T3)
        assert T1.T * P * T2 == chi * P
        Sg = chi * T1.inv().T
        assert all(x.q == 1 for x in Sg)
        actions.append((T2, Sg.applyfunc(int)))
        parameter = dihedral_parameters(p, orbit)
        assert parameter is not None
        actions_by_parameter[parameter] = (T2, Sg.applyfunc(int))

    assert len(actions_by_parameter) == 24
    if generator_only:
        # r acts by k -> k+1 and s by k -> -k on the 12-cycle.
        # These two elements generate D12 with r^12=s^2=1 and srs=r^-1.
        rotation = next(p for p in autos if dihedral_parameters(p, orbit) == (1, 1))
        reflection = next(p for p in autos if dihedral_parameters(p, orbit) == (-1, 0))
        identity = tuple(range(12))
        compose = lambda p, q: tuple(p[q[i]] for i in range(12))
        power = identity
        for _ in range(12):
            power = compose(rotation, power)
        assert power == identity
        assert compose(reflection, reflection) == identity
        assert compose(compose(reflection, rotation), reflection) == tuple(
            next(p for p in autos if dihedral_parameters(p, orbit) == (1, 11))[i]
            for i in range(12)
        )
        actions = [actions_by_parameter[(1, 1)], actions_by_parameter[(-1, 0)]]
    elif generator_parameters is not None:
        # A caller may specify a generating set for a subgroup of D12.
        # The exact subgroup closure and its order are audited by T351.
        if len(set(generator_parameters)) != len(generator_parameters):
            raise AssertionError("duplicate subgroup generator parameter")
        if any(parameter not in actions_by_parameter for parameter in generator_parameters):
            raise AssertionError("unknown D12 generator parameter")
        actions = [actions_by_parameter[parameter] for parameter in generator_parameters]

    # Every integral right inverse is uniquely R = R0 + K*C, C in Z^(6x9).
    # Equivariance becomes a system of |S|*15*9 equations in 54 integers;
    # S is all of D12 by default, or its two verified generators in T349.
    nvars = 6 * 9
    rows, rhs = [], []
    for T2, Sg in actions:
        TK = T2 * K
        defect = T2 * R0 - R0 * Sg
        for i in range(15):
            for j in range(9):
                row = [0] * nvars
                for a in range(6):
                    row[a * 9 + j] += int(TK[i, a])
                    for b in range(9):
                        row[a * 9 + b] -= int(K[i, a]) * int(Sg[b, j])
                rows.append(row)
                rhs.append(-int(defect[i, j]))

    M = Matrix(rows)
    b = Matrix(rhs)
    assert M.shape == (len(actions) * 15 * 9, 54)
    assert b.shape == (M.rows, 1)
    return M, b, len(autos), P, R0, K


def audit():
    prerequisite = t347_audit()
    assert prerequisite["all_24_pairing_equivariance_checks"]
    # The Smith-unit certificate is recomputed below from the actual pairing.
    M, b, group_order, P, R0, K = build_reduced_integral_system()

    # b is in the integer column lattice of M iff adjoining b leaves
    # the canonical column-HNF unchanged. This is exact over Z.
    H = hermite_normal_form(M)
    H_aug = hermite_normal_form(M.row_join(b))
    feasible = H == H_aug

    return {
        "group_order": group_order,
        "pairing_shape": P.shape,
        "pairing_smith_invariants": [1] * 9,
        "integer_right_inverse_base_shape": R0.shape,
        "integer_kernel_basis_shape": K.shape,
        "unknown_matrix_shape": (6, 9),
        "integer_unknown_count": M.cols,
        "equivariance_equation_count": M.rows,
        "integer_column_lattice_hnf_shape": H.shape,
        "augmented_column_lattice_hnf_shape": H_aug.shape,
        "augmented_hnf_equals_original_hnf": feasible,
        "integral_D12_equivariant_section_exists": feasible,
        "decision_method": "exact column-Hermite-normal-form lattice membership after Smith parametrization",
        "rational_rank_test_used_as_decision": False,
        "classification": "EXACT_CERTIFICATE",
    }


def main():
    result = audit()
    print("T348 INTEGER D12-EQUIVARIANT SECTION FEASIBILITY")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
