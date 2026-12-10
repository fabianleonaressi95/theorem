import unittest

from scripts.audit_psu_anti_twin_matter_ansatz import audit


class PSUAntiTwinMatterAnsatzTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exchange_symmetric_doublet_and_current(self):
        self.assertIn("CONDITIONAL_EFFECTIVE_ANSATZ", self.result["matter_model_status"])
        self.assertIn("Phi -> S Phi", self.result["exchange_symmetry"])
        self.assertIn("K_AB", self.result["internal_current_radial"])

    def test_stress_tensor_and_radial_nec(self):
        stress = self.result["stress_components"]
        self.assertIn("phi_plus", stress["rho"])
        self.assertIn("phi_minus", stress["p_l"])
        self.assertEqual(self.result["radial_null_contraction"],
                         "k_d*Derivative(phi_minus(l), l)**2 + 2*k_o*Derivative(phi_minus(l), l)*Derivative(phi_plus(l), l) + k_d*Derivative(phi_plus(l), l)**2")
        self.assertIn(">=0", self.result["healthy_scalar_nec"])

    def test_minimal_healthy_doublet_cannot_source_throat(self):
        self.assertIn("NO_GO", self.result["conclusion"])
        self.assertIn("<0", self.result["throat_geometry_requires"])
        self.assertEqual(self.result["physical_psu_action"], "OPEN")
        self.assertEqual(self.result["unique_lapse_and_frolov_matching"], "OPEN")


if __name__ == "__main__":
    unittest.main()
