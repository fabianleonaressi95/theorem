import unittest
import numpy as np

from audits.phonon_phason.q6_green_kubo_64 import (
    product_walsh_basis, q6_laplacians, q6_stiffness,
    sector_projectors, ou_green_kubo, self_check,
)


class TestQ6GreenKubo64(unittest.TestCase):
    def test_product_walsh_is_orthonormal(self):
        W, _ = product_walsh_basis()
        np.testing.assert_allclose(W.T @ W, np.eye(64), atol=1e-13)

    def test_two_factor_laplacian_eigenvalues(self):
        Lm, Lp = q6_laplacians()
        W, labels = product_walsh_basis()
        for j, (a, b) in enumerate(labels):
            np.testing.assert_allclose(Lm @ W[:, j], 2*a.bit_count()*W[:, j])
            np.testing.assert_allclose(Lp @ W[:, j], 2*b.bit_count()*W[:, j])

    def test_sector_dimensions(self):
        W, labels = product_walsh_basis()
        Ps = sector_projectors(W, labels)
        self.assertEqual([round(np.trace(p)) for p in Ps], [1, 7, 7, 49])
        np.testing.assert_allclose(sum(Ps), np.eye(64), atol=1e-13)

    def test_green_kubo_is_reciprocal_and_psd(self):
        result = self_check()
        self.assertLess(result["green_kubo_reciprocity_residual"], 1e-10)
        self.assertGreater(result["minimum_stiffness_eigenvalue"], 0)
        self.assertGreater(result["response_min_eigenvalue"], -1e-10)

    def test_unstable_stiffness_is_rejected(self):
        K = q6_stiffness()
        K[0, 0] = -100.0
        with self.assertRaises(ValueError):
            ou_green_kubo(K, [np.eye(64)])


if __name__ == "__main__":
    unittest.main()
