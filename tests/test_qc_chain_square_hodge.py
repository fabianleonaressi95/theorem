import unittest
import numpy as np
from audits.qc_chain_square_hodge import (
    filled_square, hodge_decomposition, hodge_energy, hodge_quadratic_form,
    filled_square, hodge_decomposition, hodge_energy,
    hodge_energy_components, spectral_summary,
    reverse_edge_orientation, coherence_from_rayleigh,
)


class QCSquareHodgeTests(unittest.TestCase):
    def setUp(self):
        self.K = filled_square()

    def test_chain_identity_and_laplacian(self):
        np.testing.assert_array_equal(self.K.B1 @ self.K.B2, np.zeros((4, 1)))
        expected = np.array([[3, 0, 1, 0], [0, 3, 0, 1],
                             [1, 0, 3, 0], [0, 1, 0, 3]], dtype=float)
        np.testing.assert_array_equal(self.K.delta1, expected)

    def test_spectrum_and_topology(self):
        summary = spectral_summary(self.K)
        np.testing.assert_allclose(summary["eigenvalues"], [2, 2, 4, 4])
        self.assertEqual(summary["trace"], 12.0)
        self.assertAlmostEqual(summary["determinant"], 64.0)
        self.assertEqual(summary["betti_numbers"], [1, 0, 0])
        self.assertEqual(summary["nullity"], 0)

    def test_uniform_flow_is_coexact(self):
        f = np.ones(4)
        exact, coexact, harmonic = hodge_decomposition(f, self.K)
        np.testing.assert_allclose(exact, np.zeros(4))
        np.testing.assert_allclose(coexact, f)
        np.testing.assert_allclose(harmonic, np.zeros(4))
        self.assertAlmostEqual(hodge_quadratic_form(f, self.K), 16.0)
        self.assertAlmostEqual(hodge_energy(f, self.K), 8.0)
        self.assertAlmostEqual(hodge_energy(f, self.K), 16.0)

    def test_imbalanced_flow_energy_two_ways(self):
        f = np.array([2.5, 0.2, 1.5, 0.1])
        components = hodge_energy_components(f, self.K)
        self.assertAlmostEqual(hodge_quadratic_form(f, self.K), 33.19)
        self.assertAlmostEqual(hodge_energy(f, self.K), 16.595)
        self.assertAlmostEqual(components["down_gradient_energy"], 7.35)
        self.assertAlmostEqual(components["up_curl_energy"], 9.245)
        self.assertAlmostEqual(components["total"], 16.595)
        self.assertAlmostEqual(hodge_energy(f, self.K), 33.19)
        self.assertAlmostEqual(components["down_gradient_energy"], 14.70)
        self.assertAlmostEqual(components["up_curl_energy"], 18.49)
        self.assertAlmostEqual(components["total"], 33.19)

    def test_orientation_reversal_invariance(self):
        f = np.array([2.5, 0.2, 1.5, 0.1])
        K2, f2 = reverse_edge_orientation(1, f, self.K)
        np.testing.assert_allclose(K2.B1 @ K2.B2, 0.0, atol=1e-14)
        self.assertAlmostEqual(hodge_energy(f, self.K), hodge_energy(f2, K2))

    def test_rayleigh_coherence_is_scale_invariant(self):
        f = np.array([2.5, 0.2, 1.5, 0.1])
        self.assertAlmostEqual(coherence_from_rayleigh(f),
                               coherence_from_rayleigh(7.0*f))

    def test_zero_flow_rayleigh_is_undefined(self):
        with self.assertRaises(ValueError):
            coherence_from_rayleigh(np.zeros(4))


if __name__ == "__main__":
    unittest.main()
