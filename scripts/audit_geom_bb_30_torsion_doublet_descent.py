#!/usr/bin/env python3
"""GEOM-BB-30 exact audit: central obstruction and minimal real compensator."""
import sympy as sp

I2 = sp.eye(2)
A = sp.Matrix([[0, 1], [-1, 0]])
B = sp.Matrix([[0, 1], [-1, 0]])
G = sp.kronecker_product(A, B)
I4 = sp.eye(4)
v_plus = sp.Matrix([1, 0, 0, 1])
v_minus = sp.Matrix([1, 0, 0, -1])


def audit():
    assert A * A == -I2
    assert B * B == -I2

    # An ordinary equivariant section must obey h = A^2 h = -h.
    obstruction = I2 - A * A
    assert obstruction == 2 * I2
    assert obstruction.det() == 4
    assert obstruction.inv() * sp.zeros(2, 1) == sp.zeros(2, 1)

    # The tensor product carries the product central character.
    assert G == sp.kronecker_product(A, B)
    assert G * G == I4
    assert G * v_plus == v_plus
    assert G * v_minus == -v_minus
    assert v_plus != sp.zeros(4, 1)
    assert v_minus != sp.zeros(4, 1)

    plus_dim = (I4 + G).rank()
    minus_dim = (I4 - G).rank()
    assert plus_dim == 2 and minus_dim == 2

    # Degree-three central action: (-I_6) acts by (-1)^3.
    degree_three_central_sign = (-1) ** 3
    assert degree_three_central_sign == -1
    assert A * A == degree_three_central_sign * I2

    return {
        "status": "PASS",
        "torsion_exchange_matrix_A": A.tolist(),
        "A_square": "-I2",
        "auxiliary_exchange_matrix_B": B.tolist(),
        "B_square": "-I2",
        "ordinary_section_obstruction": {
            "equation": "(I-A^2)h=2h=0",
            "kernel_dimension": 0,
            "nonzero_section_possible": False,
        },
        "combined_tensor_action": {
            "G_square": "I4",
            "plus_eigenspace_dimension": plus_dim,
            "minus_eigenspace_dimension": minus_dim,
            "v_plus_fixed": True,
            "v_minus_anti_fixed": True,
        },
        "degree_three_central_sign": degree_three_central_sign,
        "exact_arithmetic": "SymPy integers/rationals",
    }


if __name__ == "__main__":
    print(audit())
