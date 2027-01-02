import unittest

from scripts.audit_geom_naressi_30_majorana_bb31_holonomy_bridge import audit


class TestGeomNaressi30MajoranaBB31Bridge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_majorana_bilinear_is_logical_iZ(self):
        r = self.result["candidate_spin_holonomy"]
        self.assertEqual(r["operator"], "gamma_3 gamma_4")
        self.assertEqual(r["logical_restriction"], "i Z_M")
        self.assertEqual(r["square"], "-I2")
        self.assertTrue(r["commutes_with_total_parity"])
        self.assertTrue(r["preserves_x4_zero_fiber"])

    def test_reflection_inverts_holonomy(self):
        r = self.result["candidate_spin_holonomy"]
        self.assertEqual(r["reflection_relation"],
                         "X_M U X_M^{-1} = U^{-1}")

    def test_bb31_exchange_is_not_that_reflection(self):
        r = self.result["BB31_exchange_comparison"]
        self.assertEqual(r["E_square"], "-I6")
        self.assertFalse(r["E_conjugates_J34_to_plus_or_minus_itself"])
        self.assertEqual(r["rank_EJ34ET_minus_J34"], 4)
        self.assertEqual(r["rank_EJ34ET_plus_J34"], 4)

    def test_bb31_four_form_leaks_from_logical_fiber(self):
        r = self.result["BB31_four_form_spinor_test"]
        self.assertEqual(r["compressed_square"], "I2")
        self.assertEqual(r["leakage_rank_out_of_logical_fiber"], 2)
        self.assertFalse(r["preserves_logical_fiber"])


if __name__ == "__main__":
    unittest.main()
