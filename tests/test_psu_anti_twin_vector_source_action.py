import unittest

from scripts.audit_psu_anti_twin_vector_source_action import audit


class PSUAntiTwinVectorSourceActionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_both_maxwell_equations_are_satisfied(self):
        self.assertTrue(self.result["maxwell_first_integrals_exact"])

    def test_scalar_euler_lagrange_equation_is_satisfied(self):
        self.assertTrue(self.result["scalar_euler_lagrange_exact"])

    def test_all_four_stress_components_match(self):
        self.assertTrue(self.result["four_stress_components_exact"])
        self.assertEqual(self.result["stress_residuals"], ["0", "0", "0", "0"])

    def test_covariant_conservation(self):
        self.assertTrue(self.result["radial_conservation_exact"])

    def test_wrong_sign_is_explicit_and_physical_status_open(self):
        self.assertIn("phantom", self.result["vector_kinetic_sign"])
        self.assertIn("PHYSICAL_PSU_IDENTIFICATION_OPEN", self.result["status"])


if __name__ == "__main__":
    unittest.main()
