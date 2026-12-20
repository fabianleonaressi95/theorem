"""Regression tests for T295 exact A5 kernel leakage."""
import unittest
from audits.t295_dh5_a5_kernel_leakage import audit


class T295Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_all_59_nonidentity_elements_move_both_kernels(self):
        for block in self.result["blocks"]:
            self.assertEqual(block["nonidentity_A5_elements"], 59)
            self.assertTrue(block["all_nonidentity_elements_move_kernel"])

    def test_exact_leakage_ranks(self):
        plus, minus = self.result["blocks"]
        self.assertEqual(plus["kernel_dimension"], 2)
        self.assertEqual(minus["kernel_dimension"], 3)
        self.assertEqual(plus["leakage_rank_histogram"], {"2": 59})
        self.assertEqual(minus["leakage_rank_histogram"], {"2": 59})

    def test_exact_intersection_dimensions(self):
        plus, minus = self.result["blocks"]
        self.assertEqual(plus["intersection_dimension_histogram"], {"0": 59})
        self.assertEqual(minus["intersection_dimension_histogram"], {"1": 59})


if __name__ == "__main__":
    unittest.main()
