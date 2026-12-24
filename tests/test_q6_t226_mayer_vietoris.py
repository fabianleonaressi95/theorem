import unittest

from audits.q6_t226_mayer_vietoris import audit


class TestT226MayerVietoris(unittest.TestCase):
    def test_exact_integral_mayer_vietoris_certificate(self):
        result = audit()
        self.assertEqual(result["sheet_and_union_homology"]["minus"]["H2"], "Z^20")
        self.assertEqual(result["sheet_and_union_homology"]["plus"]["H2"], "Z^20")
        self.assertEqual(result["sheet_and_union_homology"]["union"]["H2"], "Z^111")
        self.assertEqual(result["interface"]["H1"], "Z^71")
        self.assertEqual(result["mayer_vietoris"]["H2_D"], "Z^111")
        self.assertEqual(result["mayer_vietoris"]["H1_D"], "0")
        self.assertTrue(result["mayer_vietoris"]["splits"])


if __name__ == "__main__":
    unittest.main()
