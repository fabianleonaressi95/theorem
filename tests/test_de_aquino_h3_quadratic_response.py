import unittest
from fractions import Fraction
from audits.de_aquino_h3_quadratic_response import q, q_positive_identity, exact_de_aquino_threshold_data, h3_quadratic_audit, audit

class DeAquinoH3QuadraticResponseTests(unittest.TestCase):
    def test_exact_positive_completion(self):
        for x in (Fraction(-10), Fraction(-1), Fraction(0), Fraction(5, 4), Fraction(100)):
            self.assertEqual(q_positive_identity(x), 0)
            self.assertGreater(q(x), 0)
    def test_polynomial_has_no_real_zero_by_positive_form(self):
        self.assertEqual(q(Fraction(0)), Fraction(1, 2))
        self.assertEqual(q(Fraction(5, 4)), Fraction(397, 768))
    def test_de_aquino_threshold_exact(self):
        data = exact_de_aquino_threshold_data()
        self.assertEqual(data["xi_squared"], "5/4")
        self.assertEqual(data["sqrt_1_plus_xi_squared"], "3/2")
        self.assertEqual(data["mass_ratio_at_threshold"], "0")
    def test_h3_operator_exact_certificate(self):
        result = h3_quadratic_audit()
        self.assertEqual(result["dimension"], 120)
        self.assertEqual(result["trace_qL"], "69")
        self.assertEqual(result["diagonal_entries"], ["23/40"])
        self.assertEqual(result["edge_entries"], ["-1/30"])
        self.assertEqual(result["row_sums"], ["1/2"])
        self.assertFalse(result["entrywise_nonnegative"])
        self.assertTrue(result["positive_definite"])
    def test_direct_identification_refuted_and_coupling_conditional(self):
        result = audit()
        self.assertEqual(result["direct_identification"]["status"], "REFUTED")
        self.assertEqual(result["conditional_coupling"]["status"], "CONDITIONAL")
        self.assertEqual(result["de_aquino_eqs_121_124"]["status"], "SEPARATE")

if __name__ == "__main__":
    unittest.main()
