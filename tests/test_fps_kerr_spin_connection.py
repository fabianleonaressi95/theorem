import unittest
from scripts.audit_fps_kerr_spin_connection import audit

class TestFPSSpinConnection(unittest.TestCase):
    def test_exact_levi_civita_identities(self):
        result = audit()
        self.assertTrue(result["torsion_free_exact"])
        self.assertTrue(result["metric_compatibility_exact"])
        self.assertEqual(len(result["torsion_free_residuals"]), 24)
        self.assertEqual(len(result["metric_compatibility_residuals"]), 40)

if __name__ == "__main__":
    unittest.main()
