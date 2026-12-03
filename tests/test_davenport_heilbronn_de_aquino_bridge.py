import unittest
from audits.davenport_heilbronn_de_aquino_bridge import (
    audit, dh_kappa, dh_kappa_golden, dh_minimal_polynomial_residual,
    dh_root_number, dh_cayley_roundtrip,
)
class DavenportHeilbronnDeAquinoBridgeTests(unittest.TestCase):
    def test_radical_and_golden_forms_agree(self):
        self.assertAlmostEqual(dh_kappa(), dh_kappa_golden(), places=14)
    def test_minimal_polynomial(self):
        self.assertAlmostEqual(dh_minimal_polynomial_residual(dh_kappa()), 0.0, places=13)
    def test_root_number_is_unit_modulus(self):
        self.assertAlmostEqual(abs(dh_root_number()), 1.0, places=14)
    def test_cayley_parameter_reconstructs_root_number(self):
        self.assertAlmostEqual(abs(dh_root_number() - dh_cayley_roundtrip()), 0.0, places=14)
    def test_physical_bridge_is_not_claimed(self):
        self.assertIn("OPEN", audit()["common_operator_status"])
if __name__ == "__main__":
    unittest.main()
