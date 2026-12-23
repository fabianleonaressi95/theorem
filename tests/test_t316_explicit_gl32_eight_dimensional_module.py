import unittest

from scripts.audits.t316_explicit_gl32_eight_dimensional_module import build_audit


class TestT316ExplicitGL32EightDimensionalModule(unittest.TestCase):
    def test_explicit_rational_8d_module(self):
        result = build_audit()
        self.assertEqual(result["GL(3,2)_order"], 168)
        self.assertEqual(result["coset_permutation_degree"], 28)
        self.assertEqual(result["central_projector_rank"], 8)
        self.assertEqual(result["irreducible_character"], [8, 0, -1, 0, 1, 1])
        self.assertEqual(result["irreducibility_inner_product"], 1)
        self.assertEqual(result["S4_sign_projector_rank"], 0)


if __name__ == "__main__":
    unittest.main()
