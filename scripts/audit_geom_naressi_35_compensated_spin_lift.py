#!/usr/bin/env python3
"""Exact audit of the compensated binocular exchange E and its Spin lift.

The 8-dimensional matrices are the three-mode Jordan-Wigner spinor
representation (six Hermitian Clifford generators).  The separate 64-
dimensional matrices act on Lambda^*(R^6), the Q6 exterior Fock space.
These two representations are intentionally not identified.
"""
import itertools
import json
import sympy as sp

I = sp.I
I2 = sp.eye(2)
Z = sp.diag(1, -1)
ANN = sp.Matrix([[0, 1], [0, 0]])


def kron_all(items):
    out = sp.Matrix([[1]])
    for item in items:
        out = sp.kronecker_product(out, item)
    return out


def build_majoranas():
    annihilators = []
    for a in range(3):
        factors = [Z if j < a else (ANN if j == a else I2)
                   for j in range(3)]
        annihilators.append(kron_all(factors))
    creators = [c.conjugate().T for c in annihilators]
    gamma = []
    for a in range(3):
        gamma.extend([
            annihilators[a] + creators[a],
            -I * (annihilators[a] - creators[a]),
        ])
    return gamma


def is_zero(matrix):
    return matrix.applyfunc(sp.simplify) == sp.zeros(matrix.rows, matrix.cols)


def wedge_product_masks(mask_a, mask_b):
    """Return (sign, output mask), or None when the wedge is zero."""
    a = [i for i in range(6) if (mask_a >> i) & 1]
    b = [i for i in range(6) if (mask_b >> i) & 1]
    if set(a).intersection(b):
        return None
    sequence = a + b
    inversions = sum(sequence[i] > sequence[j]
                     for i in range(len(sequence))
                     for j in range(i + 1, len(sequence)))
    out_mask = sum(1 << i for i in sequence)
    return (-1) ** inversions, out_mask


def exterior_representation(matrix):
    """Second-quantized action on Lambda^*(R^6), in bit-mask basis."""
    out = sp.zeros(64)
    for degree in range(7):
        subsets = list(itertools.combinations(range(6), degree))
        for source in subsets:
            source_mask = sum(1 << i for i in source)
            for target in subsets:
                target_mask = sum(1 << i for i in target)
                out[target_mask, source_mask] = matrix.extract(target, source).det()
    return out


def build_xi_creation_operator():
    # Xi_bino = 1/9 e0123 + 4/9 e0124 - 8/9 e0125 - e0345.
    terms = {
        (0, 1, 2, 3): sp.Rational(1, 9),
        (0, 1, 2, 4): sp.Rational(4, 9),
        (0, 1, 2, 5): sp.Rational(-8, 9),
        (0, 3, 4, 5): sp.Integer(-1),
    }
    epsilon = sp.zeros(64)
    for indices, coefficient in terms.items():
        form_mask = sum(1 << i for i in indices)
        for source_mask in range(64):
            wedge = wedge_product_masks(form_mask, source_mask)
            if wedge is not None:
                sign, target_mask = wedge
                epsilon[target_mask, source_mask] += coefficient * sign
    return epsilon + epsilon.T


def audit():
    gamma = build_majoranas()
    identity8 = sp.eye(8)

    # Exact geometric compensator.
    M = sp.Matrix([
        [-1, -4, 8],
        [-4, -7, -4],
        [8, -4, -1],
    ]) / 9
    E = sp.zeros(6)
    E[:3, 3:] = M
    E[3:, :3] = -M

    assert M.T == M
    assert M * M == sp.eye(3)
    assert M.det() == 1
    assert E.T * E == sp.eye(6)
    assert E * E == -sp.eye(6)
    assert E.det() == 1

    # An oriented orthonormal eigenframe: Q^T M Q = diag(1,-1,-1).
    a = sp.Matrix([2, -1, 2]) / 3
    b = sp.Matrix([1, 2, 0]) / sp.sqrt(5)
    c = a.cross(b)
    Q = a.row_join(b).row_join(c)
    assert is_zero(Q.T * Q - sp.eye(3))
    assert sp.simplify(Q.det()) == 1
    D = sp.diag(1, -1, -1)
    assert is_zero(Q.T * M * Q - D)

    # Rotate the two triples of Majoranas into the same M-eigenframe.
    delta = []
    for j in range(3):
        delta.append(sum((Q[k, j] * gamma[k] for k in range(3)),
                         sp.zeros(8)))
    for j in range(3):
        delta.append(sum((Q[k, j] * gamma[k + 3] for k in range(3)),
                         sp.zeros(8)))

    # Lift E by three commuting plane rotations:
    # U = product_j exp((m_j*pi/4) delta_j delta_(j+3)).
    # Since (delta_j delta_(j+3))^2=-I, each exponential is exact.
    eigenvalues = (1, -1, -1)
    U = identity8
    for j, m in enumerate(eigenvalues):
        K_j = sp.simplify(delta[j] * delta[j + 3])
        U = sp.simplify(U * (identity8 + m * K_j) / sp.sqrt(2))

    Udag = U.conjugate().T
    assert is_zero(U * Udag - identity8)

    # The induced vector action is exactly E, column by column.
    for column in range(6):
        target = sum((E[row, column] * gamma[row] for row in range(6)),
                     sp.zeros(8))
        assert is_zero(U * gamma[column] * Udag - target)

    # Three-mode fermion parity and the exact square of the Spin lift.
    parity = sp.kronecker_product(Z, sp.kronecker_product(Z, Z))
    assert is_zero(parity * parity - identity8)
    assert is_zero(U * parity - parity * U)
    assert is_zero(U * U - I * parity)

    # Möbius plane spin element is gamma_3 gamma_4 (indices 2,3).
    # Its square is -I.  Multiplying it by i would instead give square +I.
    mobius = gamma[2] * gamma[3]
    assert is_zero(mobius * mobius + identity8)
    assert is_zero(mobius * parity - parity * mobius)
    mobius_commutes_with_U = is_zero(U * mobius - mobius * U)
    same_as_mobius = is_zero(U - mobius)

    # Independent 64-dimensional exterior-Fock representation.
    Gamma_E = exterior_representation(E)
    K_xi = build_xi_creation_operator()
    parity64 = sp.diag(*[
        (-1) ** mask.bit_count() for mask in range(64)
    ])
    assert is_zero(Gamma_E.T * Gamma_E - sp.eye(64))
    assert is_zero(Gamma_E * K_xi - K_xi * Gamma_E)
    assert is_zero(K_xi.T - K_xi)
    assert is_zero(parity64 * K_xi - K_xi * parity64)
    assert is_zero(parity64 * Gamma_E - Gamma_E * parity64)

    return {
        "status": "EXACT_CERTIFICATE",
        "M_symmetric_involution": True,
        "M_determinant": 1,
        "E_orthogonal": True,
        "E_square": "-I6",
        "E_determinant": 1,
        "E_in_SO6": True,
        "spinor_dimension": 8,
        "spin_lift": "product_j exp((m_j*pi/4) delta_j delta_(j+3)), m=(1,-1,-1)",
        "spin_lift_unitary": True,
        "all_six_generator_conjugation_identities": True,
        "fermion_parity_preserved": True,
        "spin_lift_square": "i*P_f",
        "spin_lift_order": 8,
        "mobius_spin_element": "gamma_3 gamma_4",
        "mobius_spin_element_square": "-I8",
        "mobius_spin_element_commutes_with_compensated_lift": mobius_commutes_with_U,
        "compensated_lift_equals_mobius_element": same_as_mobius,
        "exterior_fock_dimension": 64,
        "exterior_action_orthogonal": True,
        "Xi_bino_invariant_under_E": True,
        "K_Xi_self_adjoint": True,
        "K_Xi_commutes_with_exterior_action": True,
        "K_Xi_even": True,
        "representations_kept_distinct": True,
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
