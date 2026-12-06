import unittest

from audits.h3_flag_exact_spectrum import (
    coxeter_relation_audit,
    exact_flag_adjacency,
    exact_laplacian_characteristic_polynomial,
)


class TestExactH3FlagSpectrum(unittest.TestCase):
    def test_exact_coxeter_group_and_flag_graph(self):
        audit = coxeter_relation_audit()
        self.assertEqual(audit["group_order"], 120)
        self.assertEqual(audit["generator_orders"], (2, 2, 2))
        self.assertEqual(audit["coxeter_pair_product_orders"], (5, 3, 2))
        adjacency, laplacian, _, elements = exact_flag_adjacency()
        self.assertEqual(len(elements), 120)
        self.assertEqual(len(adjacency), 120)
        self.assertTrue(all(sum(row) == 3 for row in adjacency))
        self.assertTrue(all(sum(row) == 0 for row in laplacian))

    def test_exact_characteristic_polynomial(self):
        try:
            import sympy as sp
        except ImportError:
            self.skipTest("install project symbolic extra for exact charpoly test")

        t = sp.Symbol("t")
        expected = (
            t * (t - 6) * (t - 4)**6 * (t - 2)**6
            * (t**4 - 16*t**3 + 91*t**2 - 216*t + 181)**3
            * (t**4 - 12*t**3 + 48*t**2 - 74*t + 35)**4
            * (t**4 - 12*t**3 + 48*t**2 - 70*t + 23)**4
            * (t**4 - 8*t**3 + 19*t**2 - 12*t + 1)**3
            * (t**5 - 18*t**4 + 123*t**3 - 394*t**2 + 581*t - 306)**5
            * (t**5 - 12*t**4 + 51*t**3 - 92*t**2 + 65*t - 12)**5
        )
        actual = exact_laplacian_characteristic_polynomial()
        self.assertEqual(sp.expand(actual - expected), 0)
        self.assertEqual(sp.Poly(actual, t).degree(), 120)


if __name__ == "__main__":
    unittest.main()
