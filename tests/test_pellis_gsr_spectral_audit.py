import unittest
from decimal import Decimal
from audits.pellis_gsr_spectral_audit import audit, PHI, PI, ball_l0_dirichlet_fourier


class TestPellisGSRSpectralAudit(unittest.TestCase):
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

    def test_shell_interface_double_counting(self):
        report = audit(10)
        unique = Decimal(report["interface_area"]["unique_interfaces_sum_of_R_squared_over_R0_squared"])
        doubled = Decimal(report["interface_area"]["sum_of_shell_boundary_areas_factor_over_4pi_R0_squared"])
        self.assertGreater(doubled, unique)


if __name__ == "__main__":
    unittest.main()
