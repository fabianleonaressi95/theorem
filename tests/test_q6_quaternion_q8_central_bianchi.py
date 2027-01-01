import unittest
from scripts.audit_q6_quaternion_q8_central_bianchi import audit

class TestQ6QuaternionQ8CentralBianchi(unittest.TestCase):
    def test_exact_audit(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["uncorrected_lift_Bianchi"]["central_minus_one_defects"], 16)
        self.assertEqual(result["central_2_cochain"]["corrected_Bianchi_checks"], 320)
        self.assertEqual(result["central_2_cochain"]["corrected_defects"], 0)
        self.assertEqual(result["gauge_covariance"]["corrected_Bianchi_checks"], 7680)

if __name__ == "__main__":
    unittest.main()
