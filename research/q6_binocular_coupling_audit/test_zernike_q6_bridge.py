import unittest
import numpy as np

from zernike_q6_bridge import (
    diagonal_projector, induced_q6_coupling, mode_list, radial_terms,
    rotation_matrix, q6_state_features,
)


class ZernikeQ6BridgeTests(unittest.TestCase):
    def test_radial_polynomials(self):
        self.assertEqual(radial_terms(0, 0), {0: 1})
        self.assertEqual(radial_terms(2, 0), {2: 2, 0: -1})
        self.assertEqual(radial_terms(3, 1), {3: 3, 1: -2})

    def test_mode_count_through_order(self):
        for n in range(6):
            self.assertEqual(len(mode_list(n)), (n + 1) * (n + 2) // 2)

    def test_rotation_is_orthogonal(self):
        modes = mode_list(6)
        R = rotation_matrix(modes, 0.371)
        self.assertTrue(np.allclose(R.T @ R, np.eye(len(modes)), atol=1e-12))

    def test_rotation_composition(self):
        modes = mode_list(5)
        A = rotation_matrix(modes, 0.2)
        B = rotation_matrix(modes, 0.3)
        C = rotation_matrix(modes, 0.5)
        self.assertTrue(np.allclose(A @ B, C, atol=1e-12))

    def test_q6_gram_is_psd(self):
        rng = np.random.default_rng(7)
        A = rng.normal(size=(8, 6))
        B = rng.normal(size=(8, 6))
        T = rotation_matrix(mode_list(2), 0.4)
        E = q6_state_features(A, B, T)
        K = induced_q6_coupling(E)
        self.assertEqual(K.shape, (64, 64))
        self.assertTrue(np.allclose(K, K.T, atol=1e-12))
        self.assertGreaterEqual(np.linalg.eigvalsh(K)[0], -1e-10)

    def test_diagonal_selector_rank(self):
        P = diagonal_projector()
        self.assertEqual(np.linalg.matrix_rank(P), 8)
        self.assertEqual(np.trace(P), 8)


if __name__ == "__main__":
    unittest.main()
