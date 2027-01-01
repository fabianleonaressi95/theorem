import unittest
from scripts.audit_geom_bb_26_eye_exchange_majorana_lift import audit


class GeomBB26EyeExchangeMajoranaLiftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result=audit()

    def test_tetrahedral_C2_matrix(self):
        self.assertEqual(self.result["M_square"],"M9^2 = 81 I")
        self.assertEqual(self.result["M_determinant"],"det(M9)=729, hence det(M)=1")

    def test_plain_swap_is_pin_type(self):
        self.assertEqual(self.result["plain_channel_swap_square"],"I6")
        self.assertEqual(self.result["plain_channel_swap_determinant"],-1)

    def test_oriented_swap_is_spin_type_order_four(self):
        self.assertEqual(self.result["oriented_channel_swap_square"],"-I6")
        self.assertEqual(self.result["oriented_channel_swap_determinant"],1)

    def test_relative_complex_structure_covariance(self):
        self.assertEqual(self.result["relative_complex_structure_checks"],48)

    def test_combined_geometric_channel_exchange(self):
        self.assertEqual(self.result["combined_plain_exchange_square"],"I6")
        self.assertEqual(self.result["combined_plain_exchange_determinant"],-1)
        self.assertEqual(self.result["combined_oriented_exchange_square"],"-I6")
        self.assertEqual(self.result["combined_oriented_exchange_determinant"],1)
        self.assertEqual(self.result["combined_exchange_Q_identity_checks"],2)


if __name__=="__main__":
    unittest.main()
