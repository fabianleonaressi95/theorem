import unittest

from scripts.audit_q6_discrete_sphere_connection import run


class Q6DiscreteSphereConnectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run()

    def test_exact_q6_cell_counts(self):
        self.assertEqual(self.data["q6_vertices"], 64)
        self.assertEqual(self.data["q6_edges"], 192)
        self.assertEqual(self.data["q6_square_plaquettes"], 240)
        self.assertEqual(self.data["q6_three_cubes"], 160)

    def test_spherical_curvature_on_sixteen_plaquettes(self):
        self.assertEqual(self.data["active_theta_phi_plaquettes"], 16)
        self.assertEqual(self.data["inactive_plaquettes"], 224)
        self.assertLess(self.data["active_plaquette_flux_max_error"], 1e-10)
        self.assertGreater(self.data["active_holonomy_nontrivial_distance"], 1e-6)

    def test_link_and_plaquette_unitarity(self):
        self.assertLess(self.data["plaquette_unitarity_max_error"], 1e-10)
        self.assertLess(self.data["inactive_plaquette_identity_max_error"], 1e-10)

    def test_all_cubical_bianchi_boundaries(self):
        self.assertLess(self.data["cubical_bianchi_max_error"], 1e-10)

    def test_no_canonical_embedding_overclaim(self):
        self.assertFalse(self.data["canonical_q6_to_sphere_map_claimed"])


if __name__ == "__main__":
    unittest.main()
