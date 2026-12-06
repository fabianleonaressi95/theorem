import math
import unittest

from audits.nardelli_nume_checks import (
    compact_mother_identity_literal,
    page46_dn_reconstruction,
    de_aquino_dimensionless_factor,
    de_aquino_mass_ratio,
    de_aquino_critical_xi,
)


class NardelliNumeChecks(unittest.TestCase):
    def test_dn_normalization(self):
        dn = 2.0 * math.sqrt(2.0) / math.pi
        self.assertAlmostEqual(math.pi**2 * dn**2, 8.0, places=13)
        self.assertAlmostEqual((math.pi**2 * dn**2) ** 4, 4096.0, places=10)

    def test_root_seven_fixed_points_are_zero_and_one(self):
        # x^(1/7) = x for x >= 0 iff x is 0 or 1.
        for x in (0.0, 1.0):
            self.assertAlmostEqual(x ** (1.0 / 7.0), x)
        for x in (0.5, 1.618665, 2.0):
            self.assertNotAlmostEqual(x ** (1.0 / 7.0), x, places=8)

    def test_arithmetic_closure_is_not_golden_ratio(self):
        value = 5825.0 ** (1.0 / 18.0)
        phi = (1.0 + math.sqrt(5.0)) / 2.0
        self.assertAlmostEqual(value, 1.6187623962596995, places=13)
        self.assertGreater(abs(value - phi), 7.0e-4)

    def test_cmmi_literal_does_not_match_declared_value(self):
        value = compact_mother_identity_literal()
        self.assertAlmostEqual(value, 0.008686996700095402, places=14)
        self.assertGreater(abs(value - 1.6181840272), 1.0)

    def test_page46_rounded_values_do_not_reconstruct_exact_dn(self):
        result = page46_dn_reconstruction()
        self.assertAlmostEqual(result["seventh_root"], 1.0497711145819613, places=13)
        self.assertAlmostEqual(result["reconstructed_dn"], 0.9003221253740529, places=13)
        self.assertGreater(abs(result["absolute_error"]), 5.0e-6)
        self.assertGreater(abs(result["relative_error"]), 5.0e-6)

    def test_de_aquino_transcription_is_dimensionless_with_energy_input(self):
        # Dimensional consistency is established analytically in the audit;
        # this only checks that the numerical evaluator is finite and positive.
        value = de_aquino_dimensionless_factor(2.0, 1.0, 1.5, 1.0e-21)
        self.assertTrue(math.isfinite(value))
        self.assertGreater(value, 0.0)

    def test_de_aquino_mass_response_and_critical_threshold(self):
        xi_critical = de_aquino_critical_xi()
        self.assertAlmostEqual(xi_critical, math.sqrt(5.0) / 2.0, places=14)
        self.assertAlmostEqual(de_aquino_mass_ratio(0.0), 1.0, places=14)
        self.assertAlmostEqual(de_aquino_mass_ratio(xi_critical), 0.0, places=14)
        self.assertLess(de_aquino_mass_ratio(1.2), 0.0)

    def test_derivative_arithmetic_discrepancy(self):
        value = 1.0 / (7.0 * 17.944 * 5.412)
        self.assertAlmostEqual(value, 0.001472, places=5)
        self.assertGreater(abs(value - 0.0423), 0.04)


if __name__ == "__main__":
    unittest.main()
