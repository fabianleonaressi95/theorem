import unittest

from audits.q6_t237_johnson_to_torus_homology_obstruction import audit


class T237JohnsonToTorusHomologyObstructionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_source_and_target_homology(self):
        self.assertEqual(self.result["source_H1"], "Z^11 + Z/2")
        self.assertEqual(self.result["target_interface_H1"], "Z^2")

    def test_forced_kernel_lower_bound(self):
        self.assertEqual(self.result["minimum_free_kernel_rank"], 9)
        self.assertEqual(self.result["torsion_subgroup_forced_into_kernel"], "Z/2")
        self.assertEqual(self.result["kernel_contains"], "Z^9 + Z/2")

    def test_no_homology_injective_map(self):
        self.assertFalse(self.result["homology_injective_map_exists"])
        self.assertTrue(self.result["larger_target_or_selected_quotient_required"])

    def test_graph_level_injectivity_not_ruled_out(self):
        self.assertFalse(self.result["edge_injective_graph_map_ruled_out"])


if __name__ == "__main__":
    unittest.main()
