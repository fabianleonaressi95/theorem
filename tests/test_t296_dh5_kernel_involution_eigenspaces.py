import unittest
from audits.t296_dh5_kernel_involution_eigenspaces import audit


class T296KernelInvolutionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_common_stabilizer_is_an_involution(self):
        self.assertEqual(self.result["status"], "PASS_T296_EXACT_INVOLUTION_EIGENSPACE_AUDIT")
        self.assertEqual(self.result["ambient_group_order"], 120)

    def test_kernel_dimensions_and_eigenspace_comparison_recorded(self):
        blocks = self.result["blocks"]
        self.assertEqual([b["kernel_dimension"] for b in blocks], [2, 3])
        for block in blocks:
            self.assertEqual(
                set(block["kernel_eigenspace_comparisons"]), {"+1", "-1"}
            )
            dims = block["signed_involution_eigenspace_dimensions"]
            self.assertEqual(dims["+1"] + dims["-1"], 5)

    def test_kernel_is_contained_in_an_involution_eigenspace(self):
        for block in self.result["blocks"]:
            comparisons = block["kernel_eigenspace_comparisons"]
            self.assertTrue(any(
                item["sum_rank"] == item["eigenspace_dimension"]
                and item["eigenspace_dimension"] == block["kernel_dimension"]
                and item["kernel_equals_eigenspace"]
                for item in comparisons.values()
            ), "Kernel should coincide with one full eigenspace if the proposed identification holds")


if __name__ == "__main__":
    unittest.main()
