import unittest

from scripts.audit_geom_bb_32_q6_covariant_transport import run


class GeomBB32Q6CovariantTransportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run()

    def test_all_links_are_exchange_compatible(self):
        self.assertEqual(self.result["q6_edges"], 192)
        self.assertEqual(self.result["exchange_intertwining_link_failures"], 0)
        self.assertEqual(self.result["SO6_link_failures"], 0)

    def test_all_square_holonomies_are_exchange_compatible(self):
        self.assertEqual(self.result["q6_square_plaquettes"], 240)
        self.assertEqual(self.result["plaquette_identity_count"], 224)
        self.assertEqual(self.result["plaquette_nontrivial_count"], 16)
        self.assertEqual(self.result["plaquette_exchange_intertwining_failures"], 0)

    def test_all_cube_boundaries_close_exactly(self):
        self.assertEqual(self.result["q6_three_cubes"], 160)
        self.assertEqual(self.result["cubical_bianchi_boundary_failures"], 0)

    def test_curvature_moves_the_binocular_baseline(self):
        self.assertTrue(self.result["active_plaquette_moves_baseline"])
        self.assertFalse(self.result["global_parallel_baseline_section_for_this_connection"])

    def test_original_diagonal_connection_is_not_exchange_compatible(self):
        self.assertFalse(self.result["original_diagonal_R_plus_R_link_commutes_with_E"])


if __name__ == "__main__":
    unittest.main()
