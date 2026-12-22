import unittest
from q6_continuum_meridian_spectral_limit import product_torus_counts, audit


class ContinuumMeridianCountsTests(unittest.TestCase):
    def test_general_support_and_norm(self):
        for d in (1, 2, 3):
            counts = product_torus_counts(5, d)
            N = 5 ** d
            self.assertEqual(counts["polarization_support"], 2 * (N - 1))
            self.assertEqual(counts["polarization_norm_squared"], 2 * (N - 1))
            self.assertEqual(counts["swap_odd_dimension"], N * (N - 1) // 2)

    def test_n7_line_and_three_torus_counts(self):
        report = audit()["counts_n7"]
        self.assertEqual(report["meridian_cycle"]["states_per_circle"], 7)
        self.assertEqual(report["meridian_cycle"]["swap_odd_dimension"], 21)
        self.assertEqual(report["three_torus"]["states_per_circle"], 343)
        self.assertEqual(report["three_torus"]["swap_odd_dimension"], 58653)

    def test_physical_meridian_remains_open(self):
        self.assertEqual(audit()["status"]["identification_of_a_physical_1d_meridian"], "OPEN")


if __name__ == "__main__":
    unittest.main()
