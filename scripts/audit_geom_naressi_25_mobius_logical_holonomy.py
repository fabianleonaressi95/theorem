"""Exact 2x2 Z2 logical-holonomy classification for GEOM-NARESSI-25.

This checks the representation-theoretic alternatives only. It does not construct
or claim the missing Q6-defect-to-logical-fibre intertwiner.
"""
from fractions import Fraction


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(2)) for i in range(2))


def inverse_involution(a):
    # For A^2=I, A^{-1}=A exactly.
    assert matmul(a, a) == I2
    return a


def conjugate(a, x):
    return matmul(matmul(a, x), inverse_involution(a))


def trace(a):
    return a[0][0] + a[1][1]


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


I2 = ((1, 0), (0, 1))
MINUS_I2 = ((-1, 0), (0, -1))
Z = ((1, 0), (0, -1))
X = ((0, 1), (1, 0))
Y = ((0, -1), (1, 0))  # real antisymmetric representative; phase irrelevant here


def classify_involution(a):
    assert matmul(a, a) == I2
    tr, determinant = trace(a), det(a)
    if tr == 2 and determinant == 1:
        return "plus_identity"
    if tr == -2 and determinant == 1:
        return "minus_identity"
    if tr == 0 and determinant == -1:
        return "mixed_eigenspaces"
    raise AssertionError("A 2x2 involution must have eigenvalues in {+1,-1}")


def run():
    assert classify_involution(I2) == "plus_identity"
    assert classify_involution(MINUS_I2) == "minus_identity"
    assert classify_involution(Z) == "mixed_eigenspaces"

    # Scalar line-character coupling: nontrivial Wilson character acts as -I.
    assert conjugate(MINUS_I2, X) == X
    assert conjugate(MINUS_I2, Z) == Z

    # A non-scalar involution can induce a different logical action.
    assert conjugate(Z, X) == tuple(tuple(-v for v in row) for row in X)
    assert conjugate(Z, Z) == Z

    # Schur-compatible alternatives are exactly the two scalar classes.
    assert trace(I2) == 2 and trace(MINUS_I2) == -2
    print("GEOM-NARESSI-25 EXACT_CLASSIFICATION PASS")
    print("2x2 Z2 classes: +I, -I, diag(1,-1)")
    print("scalar -I conjugation: X_M -> X_M, Z_M -> Z_M")
    print("mixed class representative Z: X_M -> -X_M, Z_M -> Z_M")
    print("Q6-to-logical intertwiner: OPEN (not tested or assumed)")


if __name__ == "__main__":
    run()
