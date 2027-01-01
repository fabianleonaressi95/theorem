import unittest

from scripts.audit_q6_fano_incidence_bivector_channels import run


class FanoIncidenceBivectorChannelsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run()

    def test_fano_and_module_dimensions(self):
        self.assertEqual(self.data["group_order"], 168)
        self.assertEqual(self.data["fano_line_count"], 7)
        self.assertEqual(self.data["incidence_module_dimension"], 14)
        self.assertEqual(self.data["wedge2_w_dimension"], 91)

    def test_canonical_six_plus_eight_decomposition(self):
        self.assertEqual(self.data["v6_character_norm"], 1)
        self.assertEqual(self.data["v8_character_norm"], 1)
        self.assertEqual(self.data["v6_v8_inner_product"], 0)
        self.assertEqual(self.data["v6_frobenius_schur_indicator"], 1)
        self.assertEqual(self.data["v8_frobenius_schur_indicator"], 1)

    def test_equivariant_bivector_channels(self):
        self.assertEqual(self.data["v6_multiplicity_in_wedge2_w"], 2)
        self.assertEqual(self.data["v8_multiplicity_in_wedge2_w"], 4)
        self.assertEqual(self.data["hom_w_to_wedge2_w_dimension"], 6)
        self.assertTrue(self.data["expected_distribution_matches"])


if __name__ == "__main__":
    unittest.main()
