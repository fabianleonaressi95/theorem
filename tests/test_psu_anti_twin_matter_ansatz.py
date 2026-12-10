import unittest

from scripts.audit_psu_anti_twin_matter_ansatz import audit


class PSUAntiTwinMatterAnsatzTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exchange_symmetric_doublet_and_current(self):
        self.assertIn("CONDITIONAL_RADIAL_DOUBLEt", self.result["matter_model_status"])
        self.assertIn("Phi -> S Phi", self.result["exchange_symmetry"])
        self.assertIn("phi_plus", self.result["internal_current_radial"])

    def test_healthy_doublet_violates_no_nec(self):
        self.assertIn(">=0", self.result["healthy_scalar_nec"])
        self.assertIn("negative radial null", self.result["healthy_doublet_no_go"])

    def test_radial_doublet_cannot_supply_required_anisotropy(self):
        self.assertEqual(self.result["radial_doublet_anisotropy"], "p_x-p_y=0")
        self.assertIn("R*r0**2", self.result["required_geometry_anisotropy"])
        self.assertIn("including indefinite K", self.result["anisotropy_no_go"])

    def test_model_remains_conditional(self):
        self.assertIn("NO_GO", self.result["conclusion"])
        self.assertEqual(self.result["physical_psu_action"], "OPEN")
        self.assertEqual(self.result["unique_lapse_and_frolov_matching"], "OPEN")


if __name__ == "__main__":
    unittest.main()
