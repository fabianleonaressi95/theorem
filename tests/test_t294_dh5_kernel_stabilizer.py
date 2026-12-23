"""Regression tests for exact DH kernel stabilizers."""
import unittest

from audits.t294_dh5_kernel_stabilizer import audit


class T294Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_both_stabilizers_are_order_two(self):
        for block in self.result["blocks"]:
            self.assertEqual(block["stabilizer_order"], 2)
            self.assertTrue(block["is_cyclic_order_two"])
            self.assertTrue(block["identity_present"])
            generator = block["nonidentity_generator"]
            self.assertEqual(
                generator["ambient_permutation_on_five_coordinates"],
                [0, 1, 2, 3, 4],
            )
            self.assertEqual(
                generator["A5_permutation_on_six_Sylow5_subgroups"],
                [0, 1, 2, 3, 4, 5],
            )
            self.assertEqual(generator["C2_bit"], 1)

    def test_same_stabilizer_in_both_sign_sectors(self):
        plus, minus = self.result["blocks"]
        self.assertEqual(plus["stabilizer_elements"], minus["stabilizer_elements"])

    def test_subgroup_closure(self):
        for block in self.result["blocks"]:
            self.assertTrue(block["inverse_closure_verified"])
            self.assertEqual(block["multiplication_closure_checks"], 4)
            self.assertEqual(block["residual_rank_histogram"], {"0": 2, "2": 118})


if __name__ == "__main__":
    unittest.main()
