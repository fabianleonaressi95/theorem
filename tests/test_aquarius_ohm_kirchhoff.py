import unittest
from audits.aquarius_ohm_kirchhoff import audit_resistor_square

class AquariusOhmKirchhoffTests(unittest.TestCase):
    def test_exact_chain_identity_and_kcl_kvl_ohm(self):
        out = audit_resistor_square()
        self.assertTrue(out["chain_identity_exact"])
        self.assertLess(out["kcl_max_residual"], 1e-12)
        self.assertLess(out["kvl_face_residual"], 1e-12)
        self.assertLess(out["ohm_max_residual"], 1e-12)

    def test_joule_power_balance(self):
        out = audit_resistor_square()
        self.assertGreater(out["joule_power"], 0.0)
        self.assertLess(out["power_balance_abs_error"], 1e-12)
        self.assertTrue(out["positive_resistance"])

if __name__ == "__main__":
    unittest.main()
