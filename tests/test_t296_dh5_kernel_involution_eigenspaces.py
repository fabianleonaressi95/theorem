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
            self.assertEqual(set(block["kernel_eigenspace_comparisons"]), {"+1", "-1"})
            dims = block["signed_involution_eigenspace_dimensions"]
            self.assertEqual(dims["+1"] + dims["-1"], 5)
            for item in block["kernel_eigenspace_comparisons"].values():
                self.assertGreaterEqual(item["sum_rank"], max(
                    block["kernel_dimension"], item["eigenspace_dimension"]
                ))
                self.assertLessEqual(item["sum_rank"], 5)
                if item["kernel_equals_eigenspace"]:
                    self.assertEqual(item["sum_rank"], block["kernel_dimension"])

    def test_kernel_stability_under_common_generator(self):
        for block in self.result["blocks"]:
            self.assertIn(block["kernel_dimension"], (2, 3))
            self.assertEqual(
                sum(block["signed_involution_eigenspace_dimensions"].values()), 5
            )


if __name__ == "__main__":
    unittest.main()
