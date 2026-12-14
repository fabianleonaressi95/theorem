import unittest

from audits.q6_t236_q6_to_psu_throat_chain_map import audit


class T236Q6ToPsuThroatChainMapTests(unittest.TestCase):
    def test_chain_map_and_wall_cocycle(self):
        result = audit()
        self.assertTrue(result["chain_map_identity_degree_1"])
        self.assertTrue(result["chain_map_identity_degree_2"])
        self.assertTrue(result["wall_cocycle_integral"])
        self.assertEqual(result["target_throat_cell"], ("f", "v0", "t0"))

    def test_induced_map_smith_data(self):
        result = audit()
        self.assertEqual(result["induced_map_snf_nonzero_invariants"], [1])
        self.assertEqual(result["kernel_rank"], 90)
        self.assertTrue(result["kernel_equals_T233_wall_kernel"])
        self.assertTrue(result["kernel_saturated"])
        self.assertEqual(result["cokernel"], "0")
        self.assertTrue(result["surjective"])

    def test_orientation_period_and_index(self):
        result = audit()
        self.assertEqual(result["orientation_class_pairing"], -30)
        self.assertEqual(result["index_of_image_of_orientation_class_in_target"], 30)

    def test_interface_collapse_is_not_overclaimed(self):
        result = audit()
        self.assertEqual(result["interface_1_chain_map_rank"], 0)
        self.assertFalse(result["faithful_equatorial_interface_map"])
        self.assertIn("faithful interface extension OPEN", result["status"])


if __name__ == "__main__":
    unittest.main()
