"""Regression tests for the T289 compact D5-IV weighted FEM audit."""
import unittest

from audits.t289_d5iv_compact_fem_crosswalk import audit, solve_radial_spectrum


class T289Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_spectrum_positive_and_mesh_refinement(self):
        rows = self.result["refinement_T1"]
        self.assertEqual(len(rows), 3)
        for row in rows:
            self.assertEqual(len(row["eigenvalues"]), 5)
            self.assertTrue(all(x > 0 for x in row["eigenvalues"]))
            self.assertEqual(row["eigenvalues"], sorted(row["eigenvalues"]))
        # Conforming Q1 Rayleigh-Ritz values decrease under this nested refinement.
        for coarse, fine in zip(rows, rows[1:]):
            for a, b in zip(coarse["eigenvalues"], fine["eigenvalues"]):
                self.assertLessEqual(b, a + 1e-7)

    def test_rank_two_density_and_boundary_setup(self):
        self.assertEqual(self.result["root_system"], "B2")
        self.assertEqual(self.result["restricted_root_multiplicities"], [1, 1, 3, 3])
        self.assertEqual(self.result["boundary_conditions"]["outer_geodesic_arc"], "Dirichlet")
        self.assertIn("not Dirichlet", self.result["boundary_conditions"]["theta_zero_and_pi_over_four"])

    def test_no_forced_pellis_q_squared_match(self):
        ratios = self.result["fine_mesh_D5_ratios"]
        pellis = self.result["pellis_within_shell_reference_ratios_q_squared"]
        self.assertGreater(abs(ratios[1] - pellis[1]), 1.5)
        self.assertEqual(self.result["status"], "PASS_T289_D5IV_WEIGHTED_FEM_AUDIT")

    def test_radius_dependence_is_reported(self):
        vals = [row["dimensionless_ground_T2_lambda1"] for row in self.result["radius_comparison"]]
        self.assertGreater(max(vals) - min(vals), 10.0)


if __name__ == "__main__":
    unittest.main()
