import unittest

from scripts.audits.t316_equivariant_tetra_q6_chain_map import build_map


class T316EquivariantTetraQ6ChainMapTest(unittest.TestCase):
    def test_tetrahedral_boundary_maps_equivariantly_and_nontrivially_to_q6(self):
        result = build_map()
        self.assertEqual(result["group_order"], 24)
        self.assertEqual(result["source_cells_by_degree"], [4, 6, 4])
        self.assertEqual(result["target_cells_by_degree"], [64, 192, 240])
        self.assertTrue(result["equivariance_checked_for_all_24_group_elements"])
        self.assertTrue(result["all_four_face_images_are_2_cycles"])
        self.assertTrue(result["fundamental_cycle_image_nonzero"])
        self.assertTrue(result["induced_H2_map_nonzero"])
        self.assertFalse(result["extends_over_filled_3_simplex"])


if __name__ == "__main__":
    unittest.main()
