import unittest

import numpy as np

from audits.q6_radial_shell_isotropy import radial_shell_isotropy_audit


class Q6RadialShellIsotropyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = radial_shell_isotropy_audit()

    def test_four_radial_shells_and_populations(self):
        shells = self.report["radial_shells"]
        self.assertEqual([item["count"] for item in shells], [12, 20, 20, 12])
        self.assertEqual(len(shells), 4)
        self.assertTrue(all(item["radius"] > 0 for item in shells))

    def test_antipodal_and_low_order_angular_isotropy(self):
        self.assertLess(self.report["antipodal_pairing_max_residual"], 1e-12)
        angular = self.report["angular_moments"]
        self.assertLess(angular["second_moment_frobenius_residual"], 1e-12)
        self.assertLess(angular["fourth_moment_frobenius_residual"], 1e-12)

    def test_claim_boundary_is_explicit(self):
        self.assertTrue(self.report["all_checks_pass"])
        limits = self.report["limits"]
        self.assertTrue(any("not proof of full continuous spherical symmetry" in x for x in limits))
        self.assertTrue(any("no lapse" in x for x in limits))
