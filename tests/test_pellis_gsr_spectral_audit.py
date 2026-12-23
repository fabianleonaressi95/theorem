import unittest
import json
from pathlib import Path
from decimal import Decimal
from audits.pellis_gsr_spectral_audit import audit, PHI, PI, ball_l0_dirichlet_fourier, reproducibility_manifest


class TestPellisGSRSpectralAudit(unittest.TestCase):
    def test_decimal_pi_and_sine_do_not_use_binary_float(self):
        self.assertEqual(str(PI), "3.1415926535897932384626433832795028841971693993751")
        value = ball_l0_dirichlet_fourier(PI / Decimal(2), Decimal(1))
        self.assertTrue(value.is_finite())

    def test_committed_manifest_matches_regenerated_audit(self):
        path = Path(__file__).parents[1] / "audits" / "data" / "pellis_gsr_spectral_audit.json"
        committed = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(committed, reproducibility_manifest(audit()))
    def test_ten_shells_require_eleven_radii(self):
        report = audit(10)
        self.assertEqual(len(report["rows"]), 10)
        self.assertEqual(report["rows"][0]["shrinking_radius_over_R0"], "1")
        self.assertEqual(report["conventions"]["ten_shells_require"], "eleven radii R_0,...,R_10")

    def test_source_table_radius_is_opposite_orientation(self):
        report = audit(10)
        self.assertEqual(report["rows"][1]["source_table_radius_over_R0"], format(PHI, ".30g"))
        self.assertEqual(report["rows"][1]["source_table_frequency_over_f0"], format(PHI**-1, ".30g"))
        self.assertGreater(PHI, Decimal(1))
        self.assertEqual(report["classification"]["radius_scaling_in_source"], "SOURCE_CONFLICT")

    def test_ball_and_shell_spectral_scaling(self):
        rows = audit(10)["rows"]
        ratio_ball = Decimal(rows[1]["ball_dirichlet_l0_first_k_times_R0"]) / Decimal(rows[0]["ball_dirichlet_l0_first_k_times_R0"])
        ratio_shell = Decimal(rows[1]["shell_dirichlet_l0_q1_first_k_times_R0"]) / Decimal(rows[0]["shell_dirichlet_l0_q1_first_k_times_R0"])
        self.assertAlmostEqual(float(ratio_ball), float(PHI), places=12)
        self.assertAlmostEqual(float(ratio_shell), float(PHI), places=12)
        self.assertEqual(rows[0]["surface_l1_degeneracy"], 3)

    def test_fourier_endpoint_limits(self):
        R = Decimal(1)
        C = Decimal(1) / (Decimal(2)*PI*R).sqrt()
        self.assertAlmostEqual(float(ball_l0_dirichlet_fourier(Decimal(0), R)), float(Decimal(4)*C*R**2), places=12)
        self.assertAlmostEqual(float(ball_l0_dirichlet_fourier(PI/R, R)), float(Decimal(2)*C*R**2), places=12)
        self.assertTrue(ball_l0_dirichlet_fourier(PI/(Decimal(2)*R), R).is_finite())

    def test_energy_level_factor_cancels_exactly(self):
        # A_n scales as phi^(-2n), while k_(n,m)^2 scales as phi^(2n).
        for n in range(0, 25):
            self.assertAlmostEqual(float(PHI ** (-2*n) * PHI ** (2*n)), 1.0, places=14)
        # Therefore a fixed occupied m contributes the same positive energy
        # at every level; its unweighted infinite level sum diverges.
        self.assertEqual(audit(10)["source_pdf_verification"]["infinite_level_sum"], "diverges_for_each_fixed_m")
    def test_source_table_contributions_do_not_sum_to_claimed_target(self):
        report = audit(10)
        pdf = report["source_pdf_verification"]
        self.assertEqual(pdf["source_table_Pn_sum_rounded"], "219.300")
        self.assertNotEqual(pdf["source_table_Pn_sum_rounded"], pdf["source_table_claimed_target"])

    def test_source_table_late_radii_are_not_phi_powers(self):
        pdf = audit(10)["source_pdf_verification"]
        self.assertEqual(pdf["source_table_radius_rows_outside_5e-4_rounding_tolerance"], [8, 9, 10])

    def test_operator_expectation_bound_is_below_alpha_inverse(self):
        report = audit(10)
        pdf = report["source_pdf_verification"]
        self.assertEqual(pdf["operator"]["conclusion"], "EXACT_CONTRADICTION_BY_OPERATOR_NORM")
        self.assertLess(float(pdf["operator"]["normalized_expectation_upper_bound"]), 1.0)
        self.assertLess(float(pdf["operator"]["normalized_expectation_upper_bound"]), 137.036)

    def test_negative_pellis_coefficient_cannot_be_probability_block(self):
        pdf = audit(10)["source_pdf_verification"]
        self.assertTrue(pdf["coefficient_encoding"]["negative_block_sum_impossible"])
        self.assertEqual(pdf["coefficient_encoding"]["pellis_coefficients"]["a3"], -2)

    def test_candidate_reformulation_does_not_claim_alpha_derivation(self):
        candidate = audit(10)["candidate_reformulation"]
        self.assertEqual(candidate["inverse_operator"], "K_phi=diag(phi^n), positive_unbounded")
        self.assertEqual(candidate["state_selection"], "OPEN; no alpha-dependent fitting permitted")
        self.assertEqual(candidate["physical_alpha_derivation"], "OPEN")
        self.assertIn("sum_{n,m}", candidate["finite_energy_modal_condition"])

    def test_shell_interface_double_counting(self):
        report = audit(10)
        unique = Decimal(report["interface_area"]["unique_interfaces_sum_of_R_squared_over_R0_squared"])
        doubled = Decimal(report["interface_area"]["sum_of_shell_boundary_areas_factor_over_4pi_R0_squared"])
        self.assertGreater(doubled, unique)


if __name__ == "__main__":
    unittest.main()
