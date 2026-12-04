"""Regression tests for the exact 64-TG IVM simplex reconstruction.

The 24-cell complement is intentionally distinguished from the axial-incidence set.
"""
import unittest

from scripts.audit_64tg_ivm_tetrahedral_layers import audit


class Test64TGIVMTetrahedralLayers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_barycentre_grid_is_exact_bijection(self):
        grid = self.report["barycentre_grid"]
        self.assertEqual(grid["grid"], "{0,1,2,3}^3")
        self.assertEqual(grid["tetrahedra"], 64)
        self.assertTrue(grid["bijection"])

    def test_exact_20_20_24_partition(self):
        part = self.report["partition"]
        self.assertEqual(
            part["counts"],
            {"IVM_A": 20, "IVM_B": 20, "middle_24": 24},
        )
        self.assertTrue(part["disjoint_and_exhaustive"])
        self.assertFalse(part["middle_24_equals_axial_incidence_one"])
        self.assertEqual(part["middle_24_intersection_with_axial_incidence_one"], 6)
        self.assertEqual(part["middle_24_symmetric_difference_from_axial_incidence_one"], 36)

    def test_both_ivms_have_10_6_3_1_layers(self):
        for cluster in self.report["ivm_clusters"].values():
            self.assertEqual(cluster["layers_outer_to_inner"], [10, 6, 3, 1])
            self.assertEqual(cluster["shared_vertex_component_sizes"], [20])
            self.assertEqual(cluster["shared_edge_component_sizes"], [20])

    def test_central_inversion_pairs_the_two_clusters(self):
        inv = self.report["central_inversion"]
        self.assertEqual(inv["pairs"], 20)
        self.assertTrue(inv["maps_IVM_A_to_IVM_B"])
        self.assertTrue(inv["exact_vertex_coordinate_inversion"])

    def test_historical_claim_is_not_overstated(self):
        status = self.report["epistemic_status"]
        self.assertEqual(
            status["two_20_cell_tetrahedral_simplexes"],
            "EXACT_IN_THIS_FCC_D3_COORDINATE_MODEL",
        )
        self.assertEqual(
            status["simplex_middle_24_equals_pr895_axial_incidence_one"],
            "FALSE_INTERSECTION_6_OF_24",
        )
        self.assertEqual(
            status["historical_40_plus_24_source_correspondence"],
            "OPEN_DUE_TO_DISTINCT_24_CELL_SUBSETS",
        )


if __name__ == "__main__":
    unittest.main()
