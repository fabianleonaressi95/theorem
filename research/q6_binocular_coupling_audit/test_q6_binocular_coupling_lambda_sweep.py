import unittest
import numpy as np
from q6_binocular_coupling_lambda_sweep import build_operators, orbit_basis


class LambdaSweepTests(unittest.TestCase):
    def test_swap_even_odd_dimensions(self):
        _, _, S = build_operators()
        Qe, Qo = orbit_basis(S)
        self.assertEqual(Qe.shape, (64, 36))
        self.assertEqual(Qo.shape, (64, 28))
        self.assertTrue(np.allclose(Qe.T @ Qo, 0.0, atol=1e-12))

    def test_diagonal_projector_vanishes_on_odd_sector(self):
        _, P, S = build_operators()
        _, Qo = orbit_basis(S)
        self.assertTrue(np.allclose(Qo.T @ P @ Qo, 0.0, atol=1e-12))

    def test_odd_spectrum_independent_of_lambda(self):
        L, P, S = build_operators()
        _, Qo = orbit_basis(S)
        a = np.linalg.eigvalsh(Qo.T @ (L + 0.25 * P) @ Qo)
        b = np.linalg.eigvalsh(Qo.T @ (L + 8.0 * P) @ Qo)
        self.assertTrue(np.allclose(a, b, atol=1e-10))

    def test_ordered_eigenvalues_monotone(self):
        L, P, _ = build_operators()
        a = np.linalg.eigvalsh(L + 0.5 * P)
        b = np.linalg.eigvalsh(L + 2.0 * P)
        self.assertTrue(np.all(b >= a - 1e-10))


if __name__ == "__main__":
    unittest.main()
