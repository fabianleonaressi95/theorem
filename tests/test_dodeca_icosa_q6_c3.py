import unittest

from audits.dodeca_icosa_q6_c3 import c3_audit


class TestDodecaIcosaQ6C3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = c3_audit()

    def test_flag_orbits_are_forty_free_three_cycles(self):
        self.assertEqual(self.result["h3_flag_count"], 120)
        self.assertEqual(self.result["flag_orbit_count"], 40)
        self.assertEqual(self.result["flag_c3_orbit_sizes"], (3,) * 40)

    def test_signed_icosahedral_action_on_q6_squares(self):
        self.assertEqual(self.result["q6_square_count"], 240)
        self.assertEqual(self.result["q6_square_fixed_count"], 0)
        self.assertEqual(self.result["q6_square_orbit_count"], 80)
        self.assertEqual(self.result["q6_square_c3_orbit_sizes"], (3,) * 80)

    def test_signed_action_on_antipodal_pairs(self):
        self.assertEqual(self.result["q6_antipodal_pair_count"], 120)
        self.assertEqual(self.result["q6_pair_fixed_count"], 0)
        self.assertEqual(self.result["q6_pair_orbit_count"], 40)
        self.assertEqual(self.result["q6_pair_c3_orbit_sizes"], (3,) * 40)

    def test_c3_projector_dimensions(self):
        self.assertEqual(self.result["flag_projector_dimensions"], (40, 40, 40))
        self.assertEqual(self.result["square_projector_dimensions"], (80, 80, 80))
        self.assertEqual(self.result["pair_projector_dimensions"], (40, 40, 40))
        for group in ("flag_projector_errors", "square_projector_errors",
                      "pair_projector_errors"):
            for error in self.result[group].values():
                self.assertLess(error, 1e-10)

    def test_flag_laplacian_commutes_with_c3(self):
        self.assertLess(self.result["flag_laplacian_commutator_inf"], 1e-10)
        self.assertLess(self.result["flag_cross_sector_inf"], 1e-10)
        spectra = self.result["flag_sector_spectra"]
        self.assertEqual(tuple(len(s) for s in spectra), (40, 40, 40))
        self.assertEqual(sum(abs(x) < 1e-9 for x in spectra[0]), 1)
        self.assertTrue(all(x > 1e-9 for s in spectra[1:] for x in s))

    def test_natural_q6_edge_incidence_is_c3_invariant_but_not_flag_graph_isomorphic(self):
        audit = self.result["incidence_bridge_audit"]
        self.assertEqual(audit["q6_pair_boundary_edge_counts"], (8,))
        self.assertEqual(audit["q6_pair_edge_incidence_c3_commutator_inf"], 0)
        self.assertEqual(audit["q6_pair_edge_incidence_regular_degree"], 16)
        self.assertEqual(audit["q6_pair_edge_incidence_degree_histogram"], {16: 120})
        self.assertTrue(audit["canonical_edge_incidence_degree_obstruction"])

    def test_flag_pair_sets_are_c3_isomorphic_but_map_is_not_geometric(self):
        self.assertTrue(self.result["flag_pair_c3_equivariant_bijection_exists"])
        self.assertFalse(self.result["map_is_geometric_or_incidence_preserving"])
        self.assertEqual(len(set(self.result["constructed_flag_to_pair_map"])), 120)


if __name__ == "__main__":
    unittest.main()
