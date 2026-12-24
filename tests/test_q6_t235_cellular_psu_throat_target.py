import unittest

from audits.q6_t235_cellular_psu_throat_target import audit


class T235CellularPsuThroatTargetTests(unittest.TestCase):
    def test_exact_cell_counts_and_homology(self):
        result = audit()
        self.assertEqual(result["cell_dimensions"], [6, 19, 22, 11, 2])
        self.assertEqual(result["betti_numbers"], [1, 2, 1, 0, 0])
        self.assertEqual(result["euler_characteristic"], 0)

    def test_chain_complex_and_antitwin_involution(self):
        result = audit()
        self.assertTrue(all(result["boundary_squared_zero"].values()))
        self.assertTrue(result["sheet_involution_squared_identity"])
        self.assertTrue(result["sheet_involution_chain_map"])

    def test_two_sheets_share_the_torus_worldtube(self):
        result = audit()
        self.assertEqual(result["interface_cell_dimensions"], [2, 5, 4, 1])
        self.assertTrue(result["two_sheets_intersect_exactly_in_interface"])
        self.assertTrue(result["relative_interface_homology_zero_by_deformation_retraction"])

    def test_throat_torus_generator_is_a_cycle(self):
        self.assertTrue(audit()["throat_torus_fundamental_cycle_closed"])

    def test_no_physical_or_q6_identification_is_claimed(self):
        self.assertIn("no metric or Q6 comparison map", audit()["status"])


if __name__ == "__main__":
    unittest.main()
