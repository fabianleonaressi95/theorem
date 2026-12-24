import unittest
import numpy as np

from zernike_q6_bridge import (
    diagonal_projector, induced_q6_coupling, mode_list, radial_terms,
    rotation_matrix, q6_state_features,
    decode_zeckendorf, zeckendorf_indices, zernike_mode_from_rank,
    q6_zeckendorf_zernike_label, q6_forward_difference, q6_leibniz_residual,
    q6_leibniz_defect,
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


    def test_zeckendorf_roundtrip_and_nonconsecutivity(self):
        for value in range(65):
            code = zeckendorf_indices(value)
            self.assertEqual(decode_zeckendorf(code), value)
            self.assertTrue(all(b - a > 1 for a, b in zip(code, code[1:])))
        self.assertEqual(decode_zeckendorf(zeckendorf_indices(63)), 63)

    def test_first_64_q6_states_map_bijectively_to_modes(self):
        labels = [q6_zeckendorf_zernike_label(l, r)
                  for r in range(8) for l in range(8)]
        indices = [item[0] for item in labels]
        modes = [item[2] for item in labels]
        self.assertEqual(indices, list(range(64)))
        self.assertEqual(len(set(modes)), 64)
        self.assertEqual(decode_zeckendorf(labels[63][1]), 64)
        self.assertEqual(zernike_mode_from_rank(1).n, 0)

    def test_q6_forward_difference_twisted_leibniz(self):
        rng = np.random.default_rng(20261219)
        f = rng.normal(size=64)
        g = rng.normal(size=64)
        for factor in ("L", "R"):
            for bit in range(3):
                self.assertLess(q6_leibniz_residual(f, g, factor, bit), 1e-12)
                df = q6_forward_difference(f, factor, bit)
                dg = q6_forward_difference(g, factor, bit)
                self.assertTrue(np.allclose(
                    q6_leibniz_defect(f, g, factor, bit), df * dg
                ))


if __name__ == "__main__":
    unittest.main()
