import unittest
import numpy as np

from audits.pellis_gsr_kubo_nested_shells import (
    PHI, form_factor, form_factor_quad, memory_kernel,
    shell_geometry, spectral_density,
)


class GoldenShellKuboTests(unittest.TestCase):
    def test_golden_scale_and_radial_spectrum(self):
        outer, inner, thickness, p = shell_geometry(2.0, 10)
        self.assertEqual(len(outer), 10)
        self.assertTrue(np.allclose(outer[1:] / outer[:-1], 1.0 / PHI))
        self.assertTrue(np.allclose(p[1:] / p[:-1], PHI))
        self.assertTrue(np.allclose(inner, outer / PHI))
        self.assertTrue(np.all(thickness > 0))

    def test_form_factor_matches_independent_quadrature(self):
        for k in (0.0, 0.17, 1.3, 4.0):
            exact = form_factor(k, R0=1.0, n_shells=4)
            direct = form_factor_quad(k, R0=1.0, n_shells=4)
            self.assertTrue(np.allclose(exact, direct, rtol=2e-8, atol=2e-10))

    def test_form_factor_removable_resonance_limit(self):
        _, _, _, p = shell_geometry(1.0, 3)
        exact = form_factor(float(p[0]), 1.0, 3)
        direct = form_factor_quad(float(p[0]), 1.0, 3)
        self.assertTrue(np.allclose(exact, direct, rtol=2e-8, atol=2e-10))

    def test_spectral_density_is_positive_semidefinite(self):
        J = spectral_density(0.7, 1.0, 1.0, 0.3, 2.0, 10)
        self.assertTrue(np.allclose(J, J.T, atol=1e-13))
        self.assertGreaterEqual(np.linalg.eigvalsh(J).min(), -1e-10)

    def test_memory_kernel_is_symmetric_and_finite(self):
        G = memory_kernel(0.2, 1.0, 1.0, 0.2, 2.0, 4)
        self.assertEqual(G.shape, (4, 4))
        self.assertTrue(np.all(np.isfinite(G)))
        self.assertTrue(np.allclose(G, G.T, atol=1e-10))

    def test_zero_coupling_gives_zero_kernel(self):
        G = memory_kernel(0.0, 1.0, 1.0, 0.0, 2.0, 3)
        self.assertTrue(np.allclose(G, 0.0))


if __name__ == "__main__":
    unittest.main()
