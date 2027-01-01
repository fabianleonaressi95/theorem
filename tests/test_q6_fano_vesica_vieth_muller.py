import unittest
from scripts.audit_q6_fano_vesica_vieth_muller import run

class FanoVesicaViethMullerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run()

    def test_exact_fano_commutant_obstruction(self):
        self.assertEqual(self.data["group_order"], 168)
        self.assertEqual(self.data["fano_lines"], 7)
        self.assertEqual(self.data["character_norm_v6"], 1)
        self.assertEqual(self.data["character_norm_v8"], 1)
        self.assertEqual(self.data["cross_inner_product"], 0)
        self.assertEqual(self.data["endomorphism_dimension_w"], 2)
        self.assertTrue(self.data["no_3_plus_3_split_inside_v6"])

    def test_only_scalar_sector_involutions(self):
        self.assertEqual(
            self.data["equivariant_involution_eigenspace_dimension_pairs"],
            [[14,0],[8,6],[6,8],[0,14]]
        )

    def test_classical_vesica_and_vieth_muller_geometry(self):
        self.assertTrue(self.data["vesica_classical_condition_s_equals_b"])
        self.assertAlmostEqual(self.data["vesica_half_height"],
                               self.data["expected_classical_half_height"], places=12)
        self.assertAlmostEqual(self.data["vieth_muller_radius"],
                               self.data["expected_classical_vm_radius"], places=12)

    def test_relative_eye_exchange_is_an_involution(self):
        self.assertLess(self.data["relative_eye_exchange_involution_error"], 1e-12)

if __name__ == "__main__":
    unittest.main()
