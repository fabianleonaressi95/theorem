import math
import unittest

import numpy as np

from scripts.q6_ahk_degree5_bergman_gram import (
    compute_gram,
    distinct_degree_ten_moments,
    gap_exponent_basis,
    gap_precision_matrix,
    gaussian_gap_density_constant,
    radial_tenth_moment,
)


class Q6AHKBergmanGramTests(unittest.TestCase):
    def test_exact_gap_basis_is_all_degree_five_monomials(self):
        records, exponents = gap_exponent_basis()
        self.assertEqual(len(records), 126)
        self.assertEqual(exponents.shape, (126, 5))
        self.assertEqual(len({tuple(row) for row in exponents.tolist()}), 126)
        self.assertTrue(np.all(exponents.sum(axis=1) == 5))
        self.assertEqual(math.comb(9, 4), 126)
        self.assertEqual(len(distinct_degree_ten_moments()), 1001)

    def test_exact_gaussian_gap_geometry(self):
        precision = gap_precision_matrix()
        cartan_a5 = 2 * np.eye(5) - np.eye(5, k=1) - np.eye(5, k=-1)
        np.testing.assert_allclose(precision @ cartan_a5, np.eye(5), atol=1e-14)
        self.assertAlmostEqual(float(np.linalg.det(precision)), 1.0 / 6.0, places=13)
        self.assertEqual(radial_tenth_moment(), 45045)
        self.assertAlmostEqual(
            gaussian_gap_density_constant(),
            30.0 * math.sqrt(3.0) / math.pi ** 2.5,
            places=14,
        )

    def test_small_scrambled_sobol_gram_is_symmetric_psd(self):
        gram, error, diagnostics = compute_gram(m=9, scrambles=2, seed=1729)
        self.assertEqual(gram.shape, (126, 126))
        self.assertEqual(error.shape, (126, 126))
        np.testing.assert_allclose(gram, gram.T, rtol=0.0, atol=1e-20)
        self.assertTrue(np.all(np.isfinite(gram)))
        self.assertTrue(np.all(np.diag(gram) > 0.0))
        self.assertGreaterEqual(float(np.linalg.eigvalsh(gram)[0]), -1e-18)
        self.assertEqual(diagnostics["basis_dimension"], 126)
        self.assertEqual(diagnostics["distinct_degree_ten_gap_moments"], 1001)
        self.assertEqual(diagnostics["degree_ten_metric_scale"], 1e-5)
        self.assertFalse(diagnostics["riesz_coefficients_computed"])


if __name__ == "__main__":
    unittest.main()
