import unittest

from audits.q6_t239_johnson_surface_transfer_to_genus11_interface import audit


class T239JohnsonSurfaceTransferTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_base_and_cover_cell_counts(self):
        self.assertEqual(self.result["base_surface_f_vector"], [20, 90, 60])
        self.assertEqual(self.result["cover_surface_f_vector"], [40, 180, 120])
        self.assertEqual(self.result["cover_surface_genus"], 11)

    def test_two_lifts_for_every_base_cell(self):
        self.assertEqual(self.result["lift_counts_per_base_cell"],
                         {"vertices": 2, "edges": 2, "faces": 2})
        self.assertEqual(self.result["source_chain_group_ranks"], [20, 90, 60])
        self.assertEqual(self.result["target_interface_chain_group_ranks"], [40, 180, 120])

    def test_integral_chain_transfer_and_shared_interface(self):
        self.assertEqual(self.result["transfer_chain_map_checks"], {0: 20, 1: 90, 2: 60})
        self.assertTrue(self.result["transfer_is_integral"])
        self.assertTrue(self.result["transfer_has_disjoint_cell_supports"])
        self.assertTrue(self.result["embedded_in_t238_shared_interface_at_t0"])

    def test_projection_and_deck_symmetry(self):
        self.assertEqual(self.result["projection_transfer_checks"], {0: 20, 1: 90, 2: 60})
        self.assertEqual(self.result["projection_after_transfer"],
                         "2 * identity on C_*(Sigma_J; Z)")
        self.assertTrue(self.result["deck_involution_exchanges_all_cell_lifts"])
        self.assertTrue(self.result["local_graph_covering_bijective_on_vertex_stars"])

    def test_scope_is_not_overclaimed(self):
        self.assertEqual(self.result["chain_group_maps_injective"], [True, True, True])
        self.assertFalse(self.result["homology_H1_injectivity_claimed"])
        self.assertFalse(self.result["physical_embedding_or_lorentzian_solution"])


if __name__ == "__main__":
    unittest.main()
