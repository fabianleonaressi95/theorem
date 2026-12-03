"""Unit tests for the Pellis GSR and Unity Formula audit."""
import math
import unittest

from audits.pellis_constant_audits import (
    PHI, audit_gsr, audit_unity, gsr_spectrum, normalized_expectation,
)


class GSRAuditTests(unittest.TestCase):
    def test_phi_inverse_spectrum_is_positive_and_bounded(self):
        values = gsr_spectrum(40)
        self.assertTrue(all(0.0 < x <= 1.0 for x in values))
        self.assertAlmostEqual(values[0], 1.0)
        self.assertAlmostEqual(values[1], 1.0 / PHI)

    def test_normalized_expectation_is_convex_combination(self):
        values = [1.0, 1.0 / PHI, 1.0 / PHI**2]
        probabilities = [0.2, 0.3, 0.5]
        mean = normalized_expectation(values, probabilities)
        self.assertGreaterEqual(mean, min(values))
        self.assertLessEqual(mean, max(values))

    def test_rejects_non_normalized_state(self):
        with self.assertRaises(ValueError):
            normalized_expectation([1.0, 0.5], [0.2, 0.2])

    def test_rejects_negative_weights(self):
        with self.assertRaises(ValueError):
            normalized_expectation([1.0, 0.5], [1.2, -0.2])

    def test_alpha_inverse_is_outside_unscaled_spectrum(self):
        report = audit_gsr()
        self.assertFalse(report["target_attainable_without_extra_scale"])
        self.assertGreater(report["minimum_global_spectral_scale_needed"], 100.0)


class UnityFormulaTests(unittest.TestCase):
    def test_eq43_is_identity_under_declared_definitions(self):
        report = audit_unity()
        self.assertAlmostEqual(
            report["eq43_ratio_lPl_over_alpha_sqrt_alphaG_a0"], 1.0, places=12
        )

    def test_eq44_is_identity_if_cell_count_is_defined_geometrically(self):
        report = audit_unity()
        self.assertAlmostEqual(
            report["eq44_lhs_using_geometrically_defined_Ncells"], 1.0, places=12
        )

    def test_measured_avogadro_comparison_is_reported_not_forced(self):
        report = audit_unity()
        self.assertNotEqual(report["eq44_lhs_using_measured_NA"], 1.0)
        self.assertGreater(
            abs(report["relative_difference_Ncells_vs_NA"]), 1e-6
        )

    def test_dependency_classification_keeps_postulate_explicit(self):
        report = audit_unity()
        self.assertIn(
            "postulate",
            report["dependency_classification"]["N_A_cell_count"]
        )


if __name__ == "__main__":
    unittest.main()
