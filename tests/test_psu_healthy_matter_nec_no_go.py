import unittest

from scripts.audit_psu_healthy_matter_nec_no_go import audit


class PSUHealthyMatterNECNoGoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_scope_is_general_minimal_matter_class(self):
        self.assertIn("arbitrary number", self.result["matter_class"])
        self.assertIn("minimal coupling", " ".join(self.result["assumptions"]))

    def test_both_kinetic_metrics_must_be_positive(self):
        assumptions = " ".join(self.result["assumptions"])
        self.assertIn("G_AB is positive semidefinite", assumptions)
        self.assertIn("h_IJ is positive semidefinite", assumptions)

    def test_geometry_violates_radial_nec_strictly(self):
        self.assertIn("-r0**2", self.result["required_geometry_radial_nec"])
        self.assertIn("R + 2", self.result["required_geometry_radial_nec"])
        self.assertIn("all finite l", self.result["strictly_negative_for"])

    def test_general_no_go_and_scope_limits(self):
        self.assertIn("NO_GO", self.result["conclusion"])
        self.assertIn("nonminimal torsion", " ".join(self.result["not_excluded"]))
        self.assertEqual(self.result["physical_psu_action"], "OPEN")


if __name__ == "__main__":
    unittest.main()
