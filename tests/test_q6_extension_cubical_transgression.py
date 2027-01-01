import unittest
from scripts.audit_q6_extension_cubical_transgression import audit

class Q6ExtensionCubicalTransgressionTests(unittest.TestCase):
    def test_exact_transgression_and_primitive(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["cubical_obstruction"]["d_eta_equals_dB_on_cubes"], 160)
        self.assertEqual(result["cubical_obstruction"]["d_eta_equals_raw_Q8_Bianchi"], 320)
        self.assertEqual(result["cochain_comparison"]["GF2_boundary_matrix_rank"], 129)
        self.assertEqual(result["cochain_comparison"]["edge_primitive_support_size"], 64)
        self.assertEqual(result["face_discrepancy"]["normalized_set_theoretic_sections_exhausted"], 8)
        self.assertEqual(result["face_discrepancy"]["section_variant_face_evaluations"], 1920)

if __name__ == "__main__":
    unittest.main()
