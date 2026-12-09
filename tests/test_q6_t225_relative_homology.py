import unittest

from audits.q6_t225_relative_homology import audit


class TestT225IntegralRelativeHomology(unittest.TestCase):
    def test_exact_integral_certificate(self):
        result = audit()
        self.assertEqual(result["relative_chain_dimensions_C0_C1_C2"], (22, 96, 165))
        self.assertEqual(result["boundary_ranks_d1_d2"], (22, 74))
        self.assertEqual(result["unimodular_minor_determinants"], (-1, 1))
        self.assertEqual(result["relative_betti_numbers"], (0, 0, 91))
        self.assertEqual(result["relative_homology"]["H1"], "0")
        self.assertFalse(result["torsion_in_H1"])


if __name__ == "__main__":
    unittest.main()
