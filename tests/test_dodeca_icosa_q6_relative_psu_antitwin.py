import unittest

from audits.dodeca_icosa_q6_relative_psu_antitwin import run_audit


class TestRelativePSUAntiTwinBridge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_audit()

    def test_relative_cylinder_chain_complex(self):
        r = self.result
        self.assertEqual(r["model"], "relative cylinder (Q6 x I, Q6 x {0,1})")
        self.assertEqual(r["relative_chain_dimensions_degrees_1_to_4"],
                         [64, 192, 240, 160])
        self.assertEqual(r["relative_betti_degrees_1_to_3"], [1, 0, 0])
        self.assertEqual(r["d_squared_residuals"], [0.0, 0.0])

    def test_exact_rank_data_and_invariant_sector(self):
        r = self.result
        self.assertEqual(r["modular_prime"], 1000003)
        self.assertEqual(r["relative_boundary_ranks_degrees_2_to_4"],
                         [63, 129, 111])
        self.assertEqual(r["c3_invariant_chain_dimensions_degrees_1_to_4"],
                         [24, 64, 80, 56])
        self.assertEqual(r["c3_invariant_boundary_ranks_degrees_2_to_4"],
                         [23, 41, 39])
        self.assertEqual(r["c3_invariant_betti_degrees_1_to_3"], [1, 0, 0])

    def test_antitwin_exchange_is_an_odd_chain_involution(self):
        r = self.result
        self.assertEqual(r["sheet_exchange_square_residual"], 0.0)
        self.assertEqual(r["sheet_exchange_chain_residuals"], [0.0, 0.0, 0.0])
        self.assertEqual(r["sheet_exchange_h1_character"], -1)
        self.assertEqual(r["c3_invariant_bridge_cycle_augmentation"], 64)
        self.assertTrue(r["claims"]["bridge_mode_is_sheet_exchange_odd"])


if __name__ == "__main__":
    unittest.main()
