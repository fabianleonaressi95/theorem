"""First-order discrete Palatini/Cartan action audit on Q6 four-cells.

A Q6 four-cell is a 4-dimensional subcube obtained by choosing four free
coordinates and fixing the other two. There are C(6,4)*2**2 = 60 such cells.
The coframe e_i^a and Lorentz connection A_i are independent variables.
This is a finite constant-field truncation, not a convergent lattice gravity
model and not a solution of the field equations.
"""
from __future__ import annotations
import itertools
import math
import unittest

ETA = (-1.0, 1.0, 1.0, 1.0)  # internal Lorentz metric, signature -+++
N = 6
TOL = 1.0e-9


def epsilon(indices):
    if len(set(indices)) != len(indices):
        return 0
    inversions = sum(indices[i] > indices[j]
                     for i in range(len(indices))
                     for j in range(i + 1, len(indices)))
    return -1 if inversions % 2 else 1


def zeros(n, m=None):
    m = n if m is None else m
    return [[0.0 for _ in range(m)] for _ in range(n)]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def commutator(A, B):
    return mat_sub(matmul(A, B), matmul(B, A))


def so13_basis():
    """Six mixed-index generators M_ab satisfying A^T eta + eta A = 0."""
    out = []
    for a in range(4):
        for b in range(a + 1, 4):
            G = zeros(4)
            G[a][b] = ETA[b]
            G[b][a] = -ETA[a]
            out.append(G)
    return tuple(out)


LORENTZ_BASIS = so13_basis()


def connection_from_coefficients(coefficients):
    if len(coefficients) != 6:
        raise ValueError("each directional connection needs six coefficients")
    A = zeros(4)
    for c, G in zip(coefficients, LORENTZ_BASIS):
        for i in range(4):
            for j in range(4):
                A[i][j] += c * G[i][j]
    return A


def q6_four_cells():
    """Return (free-directions, fixed-coordinate assignment) for all 4-cubes."""
    cells = []
    for free in itertools.combinations(range(6), 4):
        fixed = tuple(i for i in range(6) if i not in free)
        for bits in itertools.product((0, 1), repeat=2):
            cells.append((free, tuple(zip(fixed, bits))))
    return tuple(cells)


def curvature(A, i, j):
    """Constant-connection truncation: F_ij = [A_i,A_j]."""
    return commutator(A[i], A[j])


def curvature_upper(F):
    """Convert F^a_b to F^{ab} by raising its second index with eta."""
    return [[F[a][b] / ETA[b] for b in range(4)] for a in range(4)]


def palatini_cell(e, A, directions):
    """Discrete e wedge e wedge F on one oriented 4-cell.

    S_cell = (1/4) eps^{ijkl} eps_abcd e_i^a e_j^b F_kl^{cd}.
    The 1/4 is the conventional component normalization for antisymmetric
    two-forms. e is a 4x6 array with e[a][i]; A is six so(1,3) matrices.
    """
    total = 0.0
    for perm in itertools.permutations(directions):
        i, j, k, l = perm
        eps_space = epsilon(perm)
        Fup = curvature_upper(curvature(A, k, l))
        internal = 0.0
        for a, b, c, d in itertools.permutations(range(4)):
            eps_int = epsilon((a, b, c, d))
            internal += eps_int * e[a][i] * e[b][j] * Fup[c][d]
        total += eps_space * internal
    return 0.25 * total


def palatini_action(e, A):
    """Sum the cell action over all 60 oriented Q6 four-subcubes."""
    if len(e) != 4 or any(len(row) != 6 for row in e) or len(A) != 6:
        raise ValueError("expected coframe 4x6 and six Lorentz connections")
    return sum(palatini_cell(e, A, free) for free, _fixed in q6_four_cells())


def sheet_locking_potential(e_plus, e_minus, mu):
    """Exchange-even, diagonal-Lorentz-invariant tetrad locking term."""
    total = 0.0
    for a in range(4):
        for i in range(6):
            delta = e_plus[a][i] - e_minus[a][i]
            total += ETA[a] * delta * delta
    return 0.5 * mu * total


def two_sheet_action(e_plus, A_plus, e_minus, A_minus, mu=0.0):
    return (palatini_action(e_plus, A_plus)
            + palatini_action(e_minus, A_minus)
            + sheet_locking_potential(e_plus, e_minus, mu))


def sample_fields():
    # A nondegenerate, deterministic test point with noncommuting generators.
    e = [[0.13 * (1 + a + 2*i) + (0.017 if a == i % 4 else 0.0)
          for i in range(6)] for a in range(4)]
    coeffs = (
        (0.11, 0.00, 0.00, 0.00, 0.00, 0.00),
        (0.00, 0.07, 0.03, 0.00, 0.00, 0.00),
        (0.00, 0.00, 0.00, 0.09, 0.02, 0.00),
        (0.04, 0.00, 0.00, 0.00, 0.00, 0.08),
        (0.00, 0.05, 0.00, 0.00, 0.06, 0.00),
        (0.00, 0.00, 0.03, 0.02, 0.00, 0.00),
    )
    A = [connection_from_coefficients(row) for row in coeffs]
    return e, A


def perturb_e(e, a, i, amount):
    out = [row[:] for row in e]
    out[a][i] += amount
    return out


def perturb_connection(A, direction, generator, amount):
    out = [[row[:] for row in M] for M in A]
    G = LORENTZ_BASIS[generator]
    for a in range(4):
        for b in range(4):
            out[direction][a][b] += amount * G[a][b]
    return out


def central_difference(function, h=1.0e-5):
    return (function(h) - function(-h)) / (2.0*h)


class Q6PalatiniCellAudit(unittest.TestCase):
    def test_q6_has_sixty_four_cells_of_dimension_four(self):
        cells = q6_four_cells()
        self.assertEqual(len(cells), 60)
        self.assertTrue(all(len(free) == 4 and len(fixed) == 2
                            for free, fixed in cells))
        self.assertEqual(len({(free, fixed) for free, fixed in cells}), 60)

    def test_connection_generators_are_lorentz_algebra_elements(self):
        for G in LORENTZ_BASIS:
            for a in range(4):
                for b in range(4):
                    self.assertAlmostEqual(
                        ETA[a] * G[a][b] + ETA[b] * G[b][a], 0.0, places=12)

    def test_curvature_is_lorentz_algebra_valued(self):
        _e, A = sample_fields()
        for i in range(6):
            for j in range(6):
                F = curvature(A, i, j)
                for a in range(4):
                    for b in range(4):
                        self.assertAlmostEqual(
                            ETA[a] * F[a][b] + ETA[b] * F[b][a],
                            0.0, places=10)

    def test_palatiniaction_is_finite_and_nonzero(self):
        e, A = sample_fields()
        value = palatini_action(e, A)
        self.assertTrue(math.isfinite(value))
        self.assertGreater(abs(value), 1.0e-12)

    def test_independent_coframe_variation_changes_action(self):
        e, A = sample_fields()
        derivative = central_difference(
            lambda h: palatini_action(perturb_e(e, 0, 0, h), A))
        self.assertTrue(math.isfinite(derivative))
        self.assertGreater(abs(derivative), 1.0e-10)

    def test_independent_connection_variation_changes_action(self):
        e, A = sample_fields()
        derivative = central_difference(
            lambda h: palatini_action(
                e, perturb_connection(A, 1, 3, h)))
        self.assertTrue(math.isfinite(derivative))
        self.assertGreater(abs(derivative), 1.0e-10)

    def test_directional_variations_converge(self):
        e, A = sample_fields()
        f = lambda h: palatini_action(perturb_e(e, 2, 4, h), A)
        d1 = central_difference(f, 1.0e-4)
        d2 = central_difference(f, 5.0e-5)
        self.assertLess(abs(d1-d2), 1.0e-7 * max(1.0, abs(d2)))


class TwoSheetActionAudit(unittest.TestCase):
    def test_two_sheet_action_is_exchange_symmetric(self):
        ep, Ap = sample_fields()
        em, Am = sample_fields()
        em = perturb_e(em, 1, 2, 0.23)
        v1 = two_sheet_action(ep, Ap, em, Am, mu=0.37)
        v2 = two_sheet_action(em, Am, ep, Ap, mu=0.37)
        self.assertAlmostEqual(v1, v2, places=10)

    def test_zero_locking_decouples_the_sheet_actions(self):
        ep, Ap = sample_fields()
        em, Am = sample_fields()
        em = perturb_e(em, 3, 5, 0.19)
        self.assertAlmostEqual(
            two_sheet_action(ep, Ap, em, Am, mu=0.0),
            palatini_action(ep, Ap) + palatini_action(em, Am),
            places=10)

    def test_locking_term_has_nonzero_relative_sheet_variation(self):
        ep, _Ap = sample_fields()
        em, _Am = sample_fields()
        em = perturb_e(em, 0, 1, 0.31)
        derivative = central_difference(
            lambda h: sheet_locking_potential(
                perturb_e(ep, 0, 1, h), em, 0.4))
        self.assertGreater(abs(derivative), 1.0e-10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
