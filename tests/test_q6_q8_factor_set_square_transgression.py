import unittest
from scripts.audit_q6_q8_factor_set_square_transgression import audit

class Q8FactorSetSquareTransgressionTests(unittest.TestCase):
    def test_factor_set_and_section_change(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["extension"]["normalized_factor_set_cocycle_checks"], 64)
        self.assertEqual(result["extension"]["section_coboundary_checks"], 128)
        self.assertEqual(result["Q6_square_transgression"]["factor_set_product_equals_eta_on_faces"], 240)
        self.assertEqual(result["Q6_square_transgression"]["projected_face_holonomies"],
                         {"identity": 144, "i": 32, "j": 32, "k": 32})
        self.assertEqual(result["section_change"]["face_section_evaluations"], 1920)
        self.assertEqual(result["section_change"]["section_dependent_face_values"], 384)
        self.assertEqual(result["cubical_transgression"]["d_eta_equals_dB_checks"], 1280)
        self.assertEqual(result["cubical_transgression"]["d_eta_section_independence_checks"], 1280)
        self.assertEqual(result["cubical_transgression"]["raw_channel_bianchi_checks"], 2560)

if __name__ == "__main__":
    unittest.main()
