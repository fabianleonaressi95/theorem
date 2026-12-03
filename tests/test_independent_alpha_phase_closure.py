import math
import unittest

from audits.independent_alpha_phase_closure import (
    angular_coefficients,
    closure_residual,
    overlap_ratio,
    reported_corrections,
    solve_tree_alpha,
    tree_audit,
)


class IndependentAlphaPhaseClosureTests(unittest.TestCase):
    def test_overlap_ratio_at_coincident_centres(self):
        self.assertAlmostEqual(overlap_ratio(0.0), 1.0, places=14)

    def test_tree_root_closes_uniform_theta_model(self):
        alpha = solve_tree_alpha(math.sqrt(2.0))
        self.assertAlmostEqual(closure_residual(alpha, math.sqrt(2.0)), 0.0, places=13)
        self.assertAlmostEqual(1.0 / alpha, 137.1901260816, places=8)

    def test_isotropic_measure_is_not_uniform_theta(self):
        coeffs = angular_coefficients()
        self.assertGreater(coeffs["isotropic_sphere"], coeffs["uniform_theta"])
        self.assertAlmostEqual(coeffs["uniform_theta"], math.sqrt(2.0), places=14)

    def test_measure_choice_changes_tree_prediction(self):
        values = tree_audit()
        self.assertAlmostEqual(values["uniform_theta"], 137.1901260816, places=8)
        self.assertAlmostEqual(values["isotropic_sphere"], 169.335824, places=5)

    def test_reported_correction_terms_are_finite(self):
        terms = reported_corrections(1.0 / 137.0)
        self.assertEqual(len(terms), 4)
        self.assertTrue(all(math.isfinite(x) for x in terms))

    def test_invalid_alpha_rejected(self):
        with self.assertRaises(ValueError):
            closure_residual(1.0, math.sqrt(2.0))


if __name__ == "__main__":
    unittest.main()
