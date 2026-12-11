import unittest

import sympy as sp

from scripts.audit_psu_3p1_t2_ultrastatic_source import ultrastatic_source


class PSU3P1T2UltrastaticSourceTests(unittest.TestCase):
    def test_exact_conserved_source_and_nec(self):
        result = ultrastatic_source()
        self.assertEqual(result["covariant_conservation"], "exactly zero")
        self.assertIn("strictly violated", result["radial_nec"])
        self.assertEqual(
            result["kappa_rho_plus_p_l"],
            "-r0**2*(R+2*r)/(r**4*(R+r))",
        )

    def test_exact_stress_profiles(self):
        result = ultrastatic_source()
        self.assertEqual(result["kappa_rho"], "-r0**2/r**4 - 1/(r*(R+r))")
        self.assertEqual(result["kappa_p_l"], "l**2/(r**3*(R+r))")
        self.assertEqual(result["kappa_p_x"], "r0**2/(r**3*(R+r))")
        self.assertEqual(result["kappa_p_y"], "r0**2/r**4")

    def test_throat_data_and_status(self):
        result = ultrastatic_source()
        self.assertEqual(result["throat"]["kappa_p_l"], "0")
        self.assertIn("MICROPHYSICAL_PSU_ACTION_OPEN", result["status"])


if __name__ == "__main__":
    unittest.main()
