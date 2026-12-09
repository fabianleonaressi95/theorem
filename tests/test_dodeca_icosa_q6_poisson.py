import unittest

from audits.dodeca_icosa_q6_poisson import flag_graph_poisson_audit


class DodecaIcosaQ6PoissonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = flag_graph_poisson_audit()

    def test_poisson_source_is_compatible(self):
        self.assertEqual(self.result["flag_count"], 120)
        self.assertEqual(self.result["degree"], 3)
        self.assertAlmostEqual(self.result["source_sum"], 0.0, places=12)

    def test_green_solution_has_zero_mean_and_small_residual(self):
        self.assertAlmostEqual(self.result["potential_mean"], 0.0, places=12)
        self.assertLess(self.result["poisson_residual_inf"], 1e-10)

    def test_flag_graph_shell_profile(self):
        self.assertEqual(
            self.result["shell_sizes"],
            (1, 3, 5, 7, 9, 11, 12, 12, 12, 12, 11, 9, 7, 5, 3, 1),
        )

    def test_poisson_potential_is_not_radial(self):
        self.assertFalse(self.result["potential_is_radial"])
        self.assertGreater(self.result["shell_spreads"][1], 1e-3)

    def test_quadratic_distance_ansatz_is_not_the_graph_poisson_solution(self):
        self.assertFalse(self.result["quadratic_ansatz_is_poisson_solution"])


if __name__ == "__main__":
    unittest.main()
