"""Regression tests for exact T291 degree-five characteristic polynomials."""
import sympy as sp
import unittest

from audits.t291_exact_dh5_characteristic_polynomials import audit


class T291Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_both_central_signs_have_exact_integral_polynomials(self):
        blocks = self.result["blocks"]
        self.assertEqual([b["C2_sign"] for b in blocks], ["+", "-"])
        for block in blocks:
            coeffs = block["raw_coefficients_descending"]
            self.assertEqual(len(coeffs), 6)
            self.assertTrue(all(isinstance(x, int) for x in coeffs))
            self.assertEqual(coeffs[0], 1)

    def test_exact_self_adjointness_and_root_isolation(self):
        for block in self.result["blocks"]:
            self.assertEqual(block["self_adjointness"], "EXACT: G B = (G B)^T")
            intervals = block["exact_real_root_isolating_intervals"]
            self.assertEqual(sum(x["multiplicity"] for x in intervals), 5)
            # A rational eigenvalue is represented by a degenerate exact
            # interval [r,r]; irrational roots have strict rational bounds.
            self.assertTrue(all(
                sp.Rational(x["lower"]) <= sp.Rational(x["upper"])
                for x in intervals
            ))

    def test_normalized_polynomial_is_exact_rational(self):
        x = sp.Symbol("x")
        for block in self.result["blocks"]:
            p = sp.sympify(block["normalized_class_average_characteristic_polynomial"])
            self.assertEqual(sp.Poly(p, x).degree(), 5)
            self.assertEqual(sp.Poly(p, x).LC(), 1)

    def test_exact_kernel_and_inertia(self):
        plus, minus = self.result["blocks"]
        self.assertEqual((plus["exact_rank"], plus["exact_nullity"]), (3, 2))
        self.assertEqual(plus["inertia"], {"negative": 2, "zero": 2, "positive": 1})
        self.assertEqual((minus["exact_rank"], minus["exact_nullity"]), (2, 3))
        self.assertEqual(minus["inertia"], {"negative": 2, "zero": 3, "positive": 0})

    def test_square_free_status_is_explicit(self):
        for block in self.result["blocks"]:
            self.assertIsInstance(block["square_free"], bool)
            self.assertIn("discriminant", block)


if __name__ == "__main__":
    unittest.main()
