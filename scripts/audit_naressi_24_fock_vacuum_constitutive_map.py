#!/usr/bin/env python3
"""Exact Fock-vacuum readout of the Q6 coframe conductance channels."""
from fractions import Fraction

M = (
    (Fraction(-1, 9), Fraction(-4, 9), Fraction(8, 9)),
    (Fraction(-4, 9), Fraction(-7, 9), Fraction(-4, 9)),
    (Fraction(8, 9), Fraction(-4, 9), Fraction(-1, 9)),
)

def mat_vec(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(3)) for i in range(3))

def wedge_volume_vector(base, vector, offset):
    """Return coefficients of e_base wedge vector in sorted exterior basis."""
    out = {}
    for j, coeff in enumerate(vector):
        k = j + offset
        if coeff == 0 or k in base:
            continue
        indices = tuple(sorted(base + (k,)))
        inversions = sum(1 for q in base if q > k)
        out[indices] = out.get(indices, Fraction(0)) + ((-1) ** inversions) * coeff
    return {key: value for key, value in out.items() if value}

def xi_hat_for_a(a):
    chi = tuple(Fraction(2 * ((a >> i) & 1) - 1) for i in range(3))
    # sqrt(3) times the two unit frame vectors.
    q1 = chi
    q2 = tuple(-x for x in mat_vec(M, chi))
    xi = {}
    for part in (wedge_volume_vector((0, 1, 2), q2, 3),
                 wedge_volume_vector((3, 4, 5), q1, 0)):
        for key, value in part.items():
            xi[key] = xi.get(key, Fraction(0)) + value
    return chi, q2, xi

def creation_matrix_sparse(xi):
    """Sparse matrix of wedge multiplication by xi on Lambda*(R^6)."""
    C = {}
    for source in range(64):
        S = tuple(i for i in range(6) if (source >> i) & 1)
        for I, coeff in xi.items():
            if set(I).intersection(S):
                continue
            inversions = sum(1 for i in I for s in S if i > s)
            target_indices = tuple(sorted(I + S))
            target = sum(1 << i for i in target_indices)
            key = (target, source)
            C[key] = C.get(key, Fraction(0)) + ((-1) ** inversions) * coeff
    return {key: value for key, value in C.items() if value}

def audit():
    # The soldering M is orthogonal and involutive.
    for i in range(3):
        for j in range(3):
            assert sum(M[k][i] * M[k][j] for k in range(3)) == (1 if i == j else 0)
    for i in range(3):
        assert sum(M[i][k] * M[k][j] for k in range(3)) == (1 if i == j else 0)

    for a in range(8):
        chi, q2, xi = xi_hat_for_a(a)

        # The two blocks of sqrt(3) Xi have the expected ordered coefficients.
        assert tuple(xi[(0, 1, 2, j)] for j in range(3, 6)) == q2
        assert tuple(-xi[(i, 3, 4, 5)] for i in range(3)) == chi

        # Build the full 64-dimensional exterior creation matrix.
        C = creation_matrix_sparse(xi)
        # Its transpose is the adjoint annihilation matrix; K=C+C^T is self-adjoint.
        K = dict(C)
        for (row, col), value in C.items():
            K[(col, row)] = K.get((col, row), Fraction(0)) + value
        assert all(K.get((col, row), Fraction(0)) == value
                   for (row, col), value in K.items())

        # On the unit vacuum (column 0), the annihilation term vanishes.
        vacuum_column = {row: value for (row, col), value in K.items() if col == 0}
        expected = {
            sum(1 << i for i in I): coeff
            for I, coeff in xi.items()
        }
        assert vacuum_column == expected

        # The readout -coefficient(e_i345) recovers chi_i exactly.
        recovered = tuple(-xi[(i, 3, 4, 5)] for i in range(3))
        assert recovered == chi

        # The complementary channel recovers -M chi.
        recovered_right = tuple(xi[(0, 1, 2, j)] for j in range(3, 6))
        assert recovered_right == q2

        # Unit baseline: ||chi/sqrt(3)||^2 = 1.
        assert sum(x * x for x in chi) == 3
        assert sum(x * x for x in q2) == 3

    print("PASS: M is exactly orthogonal and involutive.")
    print("PASS: all eight Q3^A fibres recover chi=(2a_i-1) from the Fock vacuum.")
    print("PASS: complementary channel recovers -M chi with exact wedge signs.")
    print("PASS: all 64x64 Fock endomorphisms K=C+C^T are self-adjoint.")
    print("PASS: unit-baseline normalization fixes the sqrt(3) readout.")
    print("RESULT: canonical normalized static map K_x -> (D_0,D_1,D_2) is exact.")
    print("OPEN: coupled vertex/Fock time generator and its dynamical Kubo derivation.")

if __name__ == "__main__":
    audit()
