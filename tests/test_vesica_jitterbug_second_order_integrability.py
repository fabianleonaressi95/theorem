import unittest

from scripts.audit_vesica_jitterbug_second_order_integrability import audit


class VesicaJitterbugSecondOrderIntegrabilityTests(unittest.TestCase):
    def test_six_internal_modes_are_second_order_integrable(self):
        report = audit(ds=0.02)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["rank_range"], [36, 36])
        self.assertEqual(report["nullity_range"], [12, 12])
        self.assertEqual(report["internal_tangent_dimension"], 6)
        self.assertLess(report["max_second_order_constraint_residual"], 1e-10)

    def test_every_sample_has_six_internal_modes(self):
        report = audit(ds=0.02)
        self.assertTrue(all(x["internal_basis_dimension"] == 6
                            for x in report["samples"]))


if __name__ == "__main__":
    unittest.main()
