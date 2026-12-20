import unittest
from fractions import Fraction

from q6_vesica_polarization_spectral_measure import (
    audit, polarization_norm_squared, susceptibility, walsh_spectral_weights
)


class VesicaPolarizationSpectralMeasureTests(unittest.TestCase):
    def test_exact_weights(self):
        self.assertEqual(walsh_spectral_weights(), {2: 6, 4: 6, 6: 2})

    def test_weight_sum_is_geometric_norm(self):
        self.assertEqual(sum(walsh_spectral_weights().values()), 14)
        self.assertEqual(polarization_norm_squared(), 14)

    def test_exact_resolvent_at_epsilon_one(self):
        self.assertEqual(susceptibility(Fraction(1, 1)),
                         Fraction(6, 3) + Fraction(6, 5) + Fraction(2, 7))

    def test_exact_resolvent_at_epsilon_half(self):
        self.assertEqual(susceptibility(Fraction(1, 2)),
                         Fraction(12, 5) + Fraction(4, 3) + Fraction(4, 13))

    def test_nonpositive_epsilon_rejected(self):
        for eps in (0, -1):
            with self.assertRaises(ValueError):
                susceptibility(eps)

    def test_audit_epistemic_label(self):
        self.assertEqual(audit()["status"], "EXACT_CERTIFICATE")
        self.assertFalse(audit()["pi_over_sqrt_epsilon_claim"])


if __name__ == "__main__":
    unittest.main()
