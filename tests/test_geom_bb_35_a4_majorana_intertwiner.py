import unittest
from scripts.audit_geom_bb_35_a4_majorana_intertwiner import run
class GeomBB35A4IntertwinerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.data=run()
    def test_a4_restriction_and_schur_dimension(self):
        self.assertEqual(self.data["A4_order"],12)
        self.assertEqual(self.data["A4_intertwiner_dimension"],1)
        self.assertEqual(self.data["A4_equivariance_checks"],12)
    def test_metric_conformality(self):
        self.assertTrue(self.data["metric_conformality_exact"])
        self.assertGreater(self.data["metric_scale_c"],0)
    def test_full_s4_obstruction(self):
        self.assertTrue(self.data["full_S4_transposition_obstruction_nonzero"])
    def test_binocular_eye_exchange_is_a4_element(self):
        self.assertTrue(self.data["eye_exchange_is_in_A4"])
        self.assertTrue(self.data["eye_exchange_intertwining_exact"])
    def test_order_four_exchange_block(self):
        self.assertEqual(self.data["exchange_block_square"],"-I_6")
        self.assertTrue(self.data["exchange_isometry_exact"])
        self.assertEqual(self.data["diagonal_A4_commutation_checks"],12)
        self.assertTrue(self.data["orthogonal_intertwiner_unique_up_to_sign"])
if __name__=="__main__": unittest.main()
