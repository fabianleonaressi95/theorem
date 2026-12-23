import unittest

from scripts.audits.t316_explicit_gl32_seven_dimensional_module import build_audit


class TestT316ExplicitGL32SevenDimensionalModule(unittest.TestCase):
    def test_explicit_integral_module_and_s4_sign_line(self):
        result = build_audit()
        self.assertEqual(result["GL(3,2)_order"], 168)
        self.assertEqual(result["augmentation_dimension"], 7)
        self.assertEqual(result["augmentation_character"], [7, -1, 1, -1, 0, 0])
        self.assertEqual(result["irreducibility_inner_product"], "1")
        self.assertEqual(result["S4_sign_projector_rank"], 1)
        self.assertEqual(result["S4_sign_line_basis_vector"],
                         [-1, 1, 1, -1, -1, 1, 1])


if __name__ == "__main__":
    unittest.main()
