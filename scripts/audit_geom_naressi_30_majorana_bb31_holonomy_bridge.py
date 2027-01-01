#!/usr/bin/env python3
"""GEOM-NARESSI-30: exact Majorana lift and BB-31 compatibility audit."""
import json
import sympy as sp

I2 = sp.eye(2)
X = sp.Matrix([[0, 1], [1, 0]])
Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
Z = sp.diag(1, -1)
I8 = sp.eye(8)


def kron3(a, b, c):
    return sp.kronecker_product(sp.kronecker_product(a, b), c)


def build_majoranas():
    out = []
    for mode in range(3):
        for middle in (X, Y):
            factors = [I2, I2, I2]
            for j in range(mode):
                factors[j] = Z
            factors[mode] = middle
            out.append(kron3(*factors))
    return out


def audit():
    gamma = build_majoranas()
    for i in range(6):
        for j in range(6):
            target = 2 * I8 if i == j else sp.zeros(8)
            assert gamma[i] * gamma[j] + gamma[j] * gamma[i] == target

    # PR #2013 convention: active occupations (x4,x5,x0).
    Pf = -kron3(Z, Z, Z)
    Pplus = (I8 + Pf) / 2
    P_x4_zero = (I8 + kron3(Z, I2, I2)) / 2
    P_log = sp.simplify(Pplus * P_x4_zero)
    assert P_log.rank() == 2

    # PR #2013 logical Pauli operators, using gamma_1,...,gamma_6.
    X_M = sp.I * gamma[3] * gamma[4]  # i gamma_4 gamma_5
    Z_M = sp.I * gamma[4] * gamma[5]  # i gamma_5 gamma_6
    U = gamma[2] * gamma[3]            # gamma_3 gamma_4

    e010 = sp.zeros(8, 1)
    e010[2] = 1
    e001 = sp.zeros(8, 1)
    e001[1] = 1
    basis = sp.Matrix.hstack(e010, e001)

    Xm = sp.simplify(basis.T * X_M * basis)
    Zm = sp.simplify(basis.T * Z_M * basis)
    Um = sp.simplify(basis.T * U * basis)
    assert Xm == sp.Matrix([[0, -1], [-1, 0]])
    assert Zm == sp.diag(-1, 1)
    assert Um == sp.I * Zm
    assert U * U == -I8
    assert U * Pf == Pf * U
    assert U * P_x4_zero == P_x4_zero * U
    assert X_M * X_M == I8
    assert X_M * U * X_M.inv() == -U
    assert Um * Xm * Um.inv() == -Xm

    # Induced SO(6) action of the logical reflection X_M on Majorana vectors.
    R_X = sp.zeros(6)
    for j in range(6):
        transformed = X_M * gamma[j] * X_M.inv()
        for i in range(6):
            R_X[i, j] = sp.simplify(sp.trace(gamma[i] * transformed) / 8)
    expected_R = sp.diag(1, 1, 1, -1, -1, 1)
    assert R_X == expected_R
    assert R_X * R_X == sp.eye(6)
    assert R_X.det() == 1

    # The bivector generator for the gamma_3 gamma_4 plane.
    J34 = sp.zeros(6)
    J34[2, 3] = 1
    J34[3, 2] = -1
    assert R_X * J34 * R_X.T == -J34

    # GEOM-BB-31 exchange E is a different order-four map.
    M = sp.Matrix([
        [-1, -4, 8],
        [-4, -7, -4],
        [8, -4, -1],
    ]) / 9
    O = sp.zeros(6)
    O[:3, 3:] = M
    O[3:, :3] = -M
    assert O.T * O == sp.eye(6)
    assert O.det() == 1
    assert O * O == -sp.eye(6)
    OJ34 = sp.simplify(O * J34 * O.T)
    assert OJ34 != J34 and OJ34 != -J34
    assert (OJ34 - J34).rank() == 4
    assert (OJ34 + J34).rank() == 4

    # GEOM-BB-31 invariant 4-form, represented by Clifford multiplication
    # on the 8-dimensional irreducible spinor. This is NOT K(Xi) on the
    # 64-dimensional regular exterior module.
    C_Xi = (
        sp.Rational(1, 9) * gamma[0] * gamma[1] * gamma[2] * gamma[3]
        + sp.Rational(4, 9) * gamma[0] * gamma[1] * gamma[2] * gamma[4]
        - sp.Rational(8, 9) * gamma[0] * gamma[1] * gamma[2] * gamma[5]
        - gamma[0] * gamma[3] * gamma[4] * gamma[5]
    )
    assert C_Xi * Pf == Pf * C_Xi\n    compressed_Xi = sp.simplify(basis.T * C_Xi * basis)
    expected_compressed = sp.Matrix([
        [sp.Rational(1, 9), -sp.Rational(8, 9) + 4 * sp.I / 9],
        [-sp.Rational(8, 9) - 4 * sp.I / 9, -sp.Rational(1, 9)],
    ])
    assert compressed_Xi == expected_compressed
    assert compressed_Xi.H == compressed_Xi
    assert sp.simplify(compressed_Xi * compressed_Xi - sp.eye(2)) == sp.zeros(2)
    leakage = sp.simplify((I8 - P_log) * C_Xi * P_log)
    assert leakage.rank() == 2
    assert leakage != sp.zeros(8)

    return {
        "logical_basis": ["|010>", "|001>"],
        "PR2013_logical_X_matrix": str(Xm),
        "PR2013_logical_Z_matrix": str(Zm),
        "candidate_spin_holonomy": {
            "operator": "gamma_3 gamma_4",
            "logical_restriction": "i Z_M",
            "square": "-I2",
            "commutes_with_total_parity": True,
            "preserves_x4_zero_fiber": True,
            "reflection_relation": "X_M U X_M^{-1} = U^{-1}",
        },
        "logical_reflection_vector_action": {
            "matrix": str(R_X),
            "square": "I6",
            "bivector_action": "J34 -> -J34",
        },
        "BB31_exchange_comparison": {
            "E_square": "-I6",
            "E_conjugates_J34_to_plus_or_minus_itself": False,
            "rank_EJ34ET_minus_J34": 4,
            "rank_EJ34ET_plus_J34": 4,
            "conclusion": "BB31 channel exchange is not the logical reflection inducing the dihedral relation",
        },
        "BB31_four_form_spinor_test": {
            "compressed_matrix": str(compressed_Xi),
            "compressed_square": "I2",
            "leakage_rank_out_of_logical_fiber": leakage.rank(),
            "preserves_total_parity": True,\n            "preserves_logical_fiber": False,
            "conclusion": "Clifford action of Xi_bino is not a logical-fiber endomorphism; compression alone is not a gate",
        },
        "epistemic_status": {
            "EXACT_CERTIFICATE": [
                "gamma_3 gamma_4 restricts exactly to i Z_M on the PR2013 logical doublet",
                "the candidate preserves total parity and the x4=0 logical fiber",
                "the PR2013 logical reflection conjugates the candidate to its inverse",
                "the BB31 exchange E does not normalize the candidate bivector plane",
                "Clifford multiplication by Xi_bino leaks out of the logical fiber with exact rank two",
            ],
            "CONDITIONAL": [
                "the puncture-loop parallel transport is generated by the spin connection with integrated generator pi/2 gamma_3 gamma_4",
            ],
            "OPEN": [
                "derive that local connection and its edge transports from BB31 baseline/compensator data",
                "derive the logical reflection from the binocular geometry rather than insert the PR2013 X_M action",
                "establish a physical defect Hamiltonian, gap, parity protection, and braid protocol",
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
