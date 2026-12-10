import math
import unittest
import numpy as np

from scripts.q6_ahk_d5_face_base_integrals_plackett import orthant4_plackett, compute


class PlackettOrthantTests(unittest.TestCase):
    def test_independent_coordinates(self):
        probability, error = orthant4_plackett(np.eye(4))
        self.assertAlmostEqual(probability, 1.0 / 16.0, places=14)
        self.assertLess(error, 1e-12)

    def test_block_diagonal_pair_correlations(self):
        a, b = 0.3, -0.4
        correlation = np.eye(4)
        correlation[0, 1] = correlation[1, 0] = a
        correlation[2, 3] = correlation[3, 2] = b
        expected = (0.25 + math.asin(a)/(2*math.pi)) * (0.25 + math.asin(b)/(2*math.pi))
        probability, error = orthant4_plackett(correlation)
        self.assertAlmostEqual(probability, expected, delta=2e-11)
        self.assertLess(error, 1e-10)

    def test_all_five_face_values_are_positive(self):
        rows, summary = compute()
        self.assertEqual(len(rows), 5)
        self.assertTrue(all(row["base_integral"] > 0 for row in rows))
        self.assertFalse(summary["interval_certified"])
        self.assertTrue(all(row["status"] == "NUMERIC_1D_PLACKETT" for row in rows))


if __name__ == "__main__":
    unittest.main()
