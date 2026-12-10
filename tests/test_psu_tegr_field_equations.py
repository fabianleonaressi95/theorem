import unittest

from scripts.audit_psu_tegr_field_equations import audit


class PSUTEGRFieldEquationTests(unittest.TestCase):
    def test_exact_field_equation_audit(self):
        result = audit()
        self.assertEqual(result["mixed_einstein_components_checked"], 4)
        self.assertEqual(
            result["Gtt_closed_form"],
            "r0**2/r**4 + 1/(r*(R+r))",
        )
        self.assertTrue(result["Gtt_strictly_positive_for_r0,R>0"])
        self.assertFalse(result["vacuum_compatible_for_any_lapse"])

    def test_lapse_reconstruction_is_conditional(self):
        result = audit()
        self.assertIn("p_l", result["lapse_reconstruction"])
        self.assertIn("matter closure remains open", result["scope"])


if __name__ == "__main__":
    unittest.main()
