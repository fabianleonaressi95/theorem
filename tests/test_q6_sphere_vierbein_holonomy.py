import unittest

from scripts.audit_q6_sphere_vierbein_holonomy import run


class Q6SphereVierbeinHolonomyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run()

    def test_six_majorana_clifford_algebra(self):
        self.assertLess(self.data["clifford_anticommutator_max_error"], 1e-10)
        self.assertLess(self.data["bivector_commutator_error"], 1e-10)
        self.assertLess(self.data["bivector_12_square_plus_identity_error"], 1e-10)
        self.assertLess(self.data["bivector_45_square_plus_identity_error"], 1e-10)

    def test_trivial_reference_latitudes(self):
        self.assertLess(self.data["equatorial_holonomy_identity_error"], 1e-10)
        self.assertLess(self.data["north_limit_holonomy_identity_error"], 1e-10)

    def test_nontrivial_unitary_holonomy(self):
        self.assertLess(self.data["sample_theta_pi_over_3_unitarity_error"], 1e-10)
        self.assertGreater(self.data["sample_theta_pi_over_3_nontrivial_distance"], 1e-6)

    def test_cap_flux_and_loop_transport_agree(self):
        self.assertLess(self.data["sample_vs_cap_flux_holonomy_error"], 1e-10)


if __name__ == "__main__":
    unittest.main()
