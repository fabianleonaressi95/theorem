"""Regression tests for the T279-bis period-5/H3 degree-five restriction."""
import unittest

from audits.t279bis_dh5_cartan_restriction import audit


class T279BisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_h3_invariance_and_convolution(self):
        r = self.result
        self.assertEqual(r["status"], "PASS_T279_BIS_DH5_CARTAN_RESTRICTION")
        self.assertTrue(all(r["ambient_H3_invariance_by_generators"]))
        self.assertTrue(all(r["compressed_left_H3_invariance_by_generators"]))
        self.assertEqual(r["right_convolution_identity_entries_checked"], 120 * 120)

    def test_degree_five_fourier_blocks(self):
        blocks = self.result["fourier_blocks"]
        self.assertEqual([b["C2_sign"] for b in blocks], ["+", "-"])
        for block in blocks:
            self.assertEqual(block["degree"], 5)
            self.assertEqual(len(block["DH_block_raw_integer_matrix"]), 5)
            self.assertEqual(len(block["T280_face_energy_block"]), 5)
            self.assertEqual(block["DH_operator_normalization_denominator"], 90)

    def test_exact_degree_five_block_obstructions(self):
        plus, minus = self.result["fourier_blocks"]
        self.assertEqual(plus["DH_central_projection_scalar_raw"], "-801086/5")
        self.assertEqual(minus["DH_central_projection_scalar_raw"], "-1343278/5")
        for block in (plus, minus):
            self.assertFalse(block["DH_block_is_scalar"])
            self.assertEqual(block["DH_noncentral_residual_rank_mod_prime"], 5)
            self.assertEqual(block["commutator_rank_mod_prime"], 4)
            self.assertEqual(block["span_dimension_of_I_face_DH_mod_prime"], 3)
