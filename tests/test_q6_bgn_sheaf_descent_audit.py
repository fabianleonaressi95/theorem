import unittest

from scripts.audits.q6_bgn_sheaf_descent_audit import audit


class TestBGNSheafDescent(unittest.TestCase):
    def test_exact_flat_local_system(self):
        result = audit()
        self.assertEqual(result["A_equals_I_plus_2K_rank"], 64)
        self.assertEqual(result["cube_coordinate_transports"], 6)
        self.assertEqual(result["all_square_holonomies"], "IDENTITY (commuting powers of A)")

    def test_fano_quotient_obstruction(self):
        result = audit()
        self.assertEqual(result["rank_pi"], 7)
        self.assertEqual(result["dim_ker_pi"], 57)
        self.assertGreater(result["rank_pi_K_restricted_to_ker_pi"], 0)
        self.assertFalse(result["BGN_operator_descends_to_Fano_quotient"])
        self.assertEqual(result["K_witness_output_delta"], 6)


if __name__ == "__main__":
    unittest.main()
