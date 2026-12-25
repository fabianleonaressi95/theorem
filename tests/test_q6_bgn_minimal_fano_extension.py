import unittest

from scripts.audits.q6_bgn_minimal_fano_extension import audit


class TestBGNMinimalFanoExtension(unittest.TestCase):
    def test_exact_observable_quotient(self):
        result = audit()
        self.assertEqual(result["rank_pi"], 7)
        self.assertEqual(result["observability_matrix_shape"], [35, 64])
        self.assertGreaterEqual(result["minimal_quotient_dimension"], 7)
        self.assertLessEqual(result["minimal_quotient_dimension"], 35)
        self.assertEqual(result["minimal_quotient_dimension"], 21)
        self.assertEqual(result["dimension_of_K_invariant_kernel"], 43)
        spectrum = result["induced_spectrum_multiplicities"]
        self.assertEqual(sum(spectrum.values()), 21)
        self.assertEqual(spectrum["plus_minus_sqrt2_total"] % 2, 0)
        self.assertEqual(result["induced_K_rank"], 21 - spectrum["zero"])
        self.assertEqual(result["induced_operator_relation"], "S O = O K (EXACT)")

    def test_minimality_and_invariance(self):
        result = audit()
        self.assertEqual(result["quotient_kernel_is_K_invariant"], True)
        self.assertEqual(result["quotient_kernel_subset_kernel_pi"], True)
        self.assertEqual(result["minimality"], "largest K-invariant subspace inside ker(pi)")


if __name__ == "__main__":
    unittest.main()
