import unittest

from scripts.audits.t316_integral_c2_extension import run_audit


class IntegralC2ExtensionTests(unittest.TestCase):
    def test_nonsplit_extension_in_both_degrees(self):
        result = run_audit()
        self.assertEqual(result["status"], "EXACT_COMBINATORIAL")
        self.assertEqual(result["swap_matrix"], [[0, 1], [1, 0]])
        self.assertFalse(result["extension"]["extension_splits_over_Z"])
        self.assertEqual(result["extension"]["cohomology"], "H^1(C2,Z_sign) = Z/2Z")
        for group in ("H3", "H5"):
            self.assertFalse(result["groups"][group]["extension_splits_over_Z"])
            self.assertEqual(result["groups"][group]["extension_class_in_H1_C2_Zsign"], "1 mod 2")

    def test_obstruction_is_parity_of_augmentation(self):
        result = run_audit()
        self.assertIn("augmentation 2n", result["extension"]["equivariant_section_obstruction"])


if __name__ == "__main__":
    unittest.main()
