import unittest

from q6_heawood_kernel_cycles import audit


class Q6HeawoodKernelCycleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = audit()

    def test_fundamental_cycle_counts(self):
        self.assertEqual(self.c["source_tree_edges"], 62)
        self.assertEqual(self.c["target_tree_edges"], 13)
        self.assertEqual(self.c["source_fundamental_cycle_count"], 106)
        self.assertEqual(self.c["target_fundamental_cycle_count"], 8)
        self.assertEqual(self.c["kernel_cycle_count"], 98)

    def test_kernel_is_an_integral_basis(self):
        c = self.c
        self.assertTrue(c["source_cycle_basis_integral_identity"])
        self.assertTrue(c["target_cycle_basis_integral_identity"])
        self.assertTrue(c["kernel_cycles_closed"])
        self.assertTrue(c["kernel_cycles_map_to_zero"])
        self.assertTrue(c["kernel_basis_extra_chord_block_is_identity"])
        self.assertTrue(c["kernel_basis_is_integral_Z_basis"])

    def test_singer_matrix_is_exact_and_order_seven(self):
        c = self.c
        self.assertEqual(len(c["singer_matrix_on_kernel_H1"]), 98)
        self.assertTrue(c["singer_matrix_reconstructs_all_moved_cycles"])
        self.assertTrue(c["singer_matrix_order_7"])
        self.assertEqual(c["singer_kernel_character"], [98, 0, 0, 0, 0, 0, 0])


if __name__ == "__main__":
    unittest.main()
