import unittest
from audits.q6_600cell_2i_module_bridge import binary_icosahedral_audit, full_audit, sl2_5

class TestQ6600Cell2IModuleBridge(unittest.TestCase):
    def test_binary_icosahedral_group_exact_order(self):
        result = binary_icosahedral_audit()
        self.assertEqual(len(sl2_5()),120)
        self.assertEqual(result["twoI_order"],120)
        self.assertEqual(result["center_order"],2)
        self.assertEqual(result["antipodal_vertex_pairs"],60)
        self.assertTrue(result["left_action_regular"])
        self.assertTrue(result["600_cell_antipodal_pair_action_regular"])

    def test_q6_pair_orbit_profile_and_stabilizers(self):
        result = full_audit()
        self.assertEqual(result["a5_target_q6_antipodal_pair_orbits"],(15,15,30,30,30))
        self.assertEqual(result["q6_pair_stabilizer_orders"],(4,4,2,2,2))
        self.assertEqual(sum(result["a5_target_q6_antipodal_pair_orbits"]),120)

    def test_no_equivariant_bijection_from_600_cell_quotient(self):
        result = full_audit()
        self.assertEqual(result["twoI_and_600_cell"]["antipodal_vertex_pairs"],60)
        self.assertFalse(result["600_cell_antipodal_pairs_A5_equivariant_bijection_to_q6_pairs"])

    def test_no_equivariant_bijection_from_two_sheet_h3_flags(self):
        result = full_audit()
        self.assertEqual(result["h3_two_sheet_source_orbits"],(60,60))
        self.assertFalse(result["h3_two_sheet_A5_equivariant_bijection_to_q6_pairs"])

    def test_intertwiner_space_dimension(self):
        result = full_audit()
        self.assertEqual(result["complex_intertwiner_space_dimension"],240)
        self.assertEqual(result["status"]["intertwiner_existence"],"YES_NONUNIQUE")

if __name__ == "__main__":
    unittest.main()
