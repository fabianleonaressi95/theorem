import unittest

from scripts.audits.t316_mod2_unipotent_swap import run_audit


class Mod2UnipotentSwapTests(unittest.TestCase):
    def test_nonsemisimple_jordan_block_in_both_degrees(self):
        result = run_audit()
        self.assertEqual(result["status"], "EXACT_COMBINATORIAL")
        for group in ("H3", "H5"):
            data = result["groups"][group]
            self.assertEqual(data["N_equals_S_minus_I"], [[1, 1], [1, 1]])
            self.assertEqual(data["N_squared"], [[0, 0], [0, 0]])
            self.assertEqual(data["rank_N"], 1)
            self.assertEqual(data["kernel_dimension"], 1)
            self.assertEqual(data["image_dimension"], 1)
            self.assertTrue(data["kernel_equals_image"])
            self.assertEqual(data["jordan_blocks"], [2])

    def test_integral_index_two_does_not_claim_torsion(self):
        result = run_audit()
        self.assertEqual(result["integral_link"]["eigensublattice_index"], 2)
        self.assertIn("does not by itself imply", result["integral_link"]["warning"])


if __name__ == "__main__":
    unittest.main()
