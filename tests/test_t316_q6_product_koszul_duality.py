import unittest
from scripts.audits.t316_q6_product_koszul_duality import run_audit


class ProductKoszulDualityTests(unittest.TestCase):
    def test_exact_product_cell_counts(self):
        result = run_audit()
        self.assertEqual(result["status"], "EXACT_CERTIFICATE")
        self.assertEqual(result["primal_product_cell_counts_C0_to_C4"],
                         [64, 192, 240, 144, 36])
        self.assertEqual(result["dual_product_cell_counts_C0_to_C4"],
                         [36, 144, 240, 192, 64])

    def test_koszul_signs_and_chain_condition(self):
        result = run_audit()
        self.assertEqual(result["koszul_rule"],
                         "left factor term multiplied by (-1)^q; right factor term has sign +1")
        self.assertEqual(result["orientation_shuffle"],
                         "(-1)^(q*(2-p)) for primal bidegree (p,q)")
        self.assertEqual(result["dual_boundary_nonzero_entries"],
                         [288, 864, 960, 384])
        self.assertEqual(result["boundary_squared_zero_checks"], 3)


if __name__ == "__main__":
    unittest.main()
