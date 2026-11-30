"""Tests for stochastic log-scale combinations of metallic/supergolden sections."""
import unittest

import numpy as np

from scripts.q6_logscale_stochastic_ensemble import (
    sample_logscale_ensemble, verify_log_product_identity,
    connection_from_log_scale, coframe_from_log_scale,
)


class TestStochasticLogScaleEnsemble(unittest.TestCase):
    def setUp(self):
        # Explicit section data are inputs, not inferred or hard-coded constants
        # for any particular metallic or supergolden family.
        self.sections = {
            "metallic_1": np.array([0.31, 0.37, 0.43]),
            "metallic_2": np.array([0.22, 0.29, 0.34]),
            "supergolden_A": np.array([0.18, 0.27, 0.39]),
            "supergolden_B": np.array([0.14, 0.21, 0.33]),
        }

    def test_seed_reproducibility(self):
        a = sample_logscale_ensemble(self.sections, n_samples=40, seed=19)
        b = sample_logscale_ensemble(self.sections, n_samples=40, seed=19)
        np.testing.assert_array_equal(a.coefficients, b.coefficients)
        np.testing.assert_allclose(a.log_scales, b.log_scales)
        np.testing.assert_allclose(a.scales, b.scales)

    def test_log_product_identity(self):
        ensemble = sample_logscale_ensemble(self.sections, n_samples=30, seed=7)
        self.assertTrue(verify_log_product_identity(self.sections, ensemble))

    def test_positive_scales_are_preserved(self):
        ensemble = sample_logscale_ensemble(self.sections, n_samples=30, seed=8)
        self.assertTrue(np.all(ensemble.scales > 0.0))
        self.assertTrue(np.all(np.isfinite(ensemble.scales)))

    def test_contraction_constraint_is_rejection_not_clipping(self):
        ensemble = sample_logscale_ensemble(
            self.sections, n_samples=30, seed=9, contractions_only=True
        )
        self.assertTrue(np.all(ensemble.log_scales < 0.0))
        self.assertTrue(np.all(ensemble.scales < 1.0))
        np.testing.assert_allclose(ensemble.scales, np.exp(ensemble.log_scales))

    def test_signed_coefficients_encode_products_and_quotients(self):
        ensemble = sample_logscale_ensemble(
            self.sections, n_samples=100, seed=12,
            coefficient_min=-2, coefficient_max=2,
            contractions_only=False,
        )
        self.assertTrue(np.any(ensemble.coefficients > 0))
        self.assertTrue(np.any(ensemble.coefficients < 0))
        self.assertTrue(np.any(np.sum(ensemble.coefficients != 0, axis=1) > 1))

    def test_section_anisotropy_is_not_averaged(self):
        ensemble = sample_logscale_ensemble(
            self.sections, n_samples=60, seed=21,
            contractions_only=False,
        )
        self.assertGreater(np.unique(np.round(ensemble.log_scales, 12), axis=0).shape[0], 1)
        self.assertGreater(np.unique(ensemble.coefficients, axis=0).shape[0], 1)

    def test_max_active_controls_sparse_combinations(self):
        ensemble = sample_logscale_ensemble(
            self.sections, n_samples=40, seed=5,
            max_active=2, contractions_only=False,
        )
        self.assertTrue(np.all(np.count_nonzero(ensemble.coefficients, axis=1) <= 2))

    def test_generated_log_scale_builds_so3_connection(self):
        axis = np.array([1.0, 0.0, 0.0])
        omega = connection_from_log_scale(-0.73, axis, orientation=1, kappa=1.2)
        reverse = connection_from_log_scale(-0.73, axis, orientation=-1, kappa=1.2)
        np.testing.assert_allclose(omega.T @ omega, np.eye(3), atol=1e-12)
        np.testing.assert_allclose(np.linalg.det(omega), 1.0, atol=1e-12)
        np.testing.assert_allclose(reverse, omega.T, atol=1e-12)

    def test_generated_log_scale_preserves_oriented_coframe(self):
        axis = np.array([0.0, 1.0, 0.0])
        delta = coframe_from_log_scale(-0.5, 4.0, axis, orientation=-1)
        self.assertAlmostEqual(np.linalg.norm(delta), 4.0 * np.exp(-0.5))
        np.testing.assert_allclose(delta, -4.0 * np.exp(-0.5) * axis)

    def test_invalid_nonpositive_source_rejected(self):
        bad = dict(self.sections)
        bad["bad"] = np.array([0.2, 0.0, 0.3])
        with self.assertRaises(ValueError):
            sample_logscale_ensemble(bad, n_samples=2)

    def test_incompatible_direction_counts_rejected(self):
        bad = dict(self.sections)
        bad["short"] = np.array([0.2, 0.3])
        with self.assertRaises(ValueError):
            sample_logscale_ensemble(bad, n_samples=2)


if __name__ == "__main__":
    unittest.main()
