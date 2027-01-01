import unittest
from scripts.audit_q6_genuine_binary_octahedral_curvature import audit

class TestQ6GenuineBinaryOctahedralCurvature(unittest.TestCase):
    def test_nonflat_2o_connection_and_bianchi(self):
        result=audit()
        self.assertEqual(result["status"],"PASS")
        connection=result["connection"]
        self.assertTrue(connection["is_genuinely_2O_valued"])
        self.assertTrue(connection["is_nonflat"])
        self.assertEqual(connection["curvature_order"],6)
        bianchi=result["bianchi"]
        self.assertEqual(bianchi["uncorrected_identity_checks"],320)
        self.assertEqual(bianchi["old_Q8_B_minus_one_defects"],16)
        gauge=result["2O_gauge_covariance"]
        self.assertEqual(gauge["bianchi_checks"],7680)

if __name__=="__main__":
    unittest.main()
