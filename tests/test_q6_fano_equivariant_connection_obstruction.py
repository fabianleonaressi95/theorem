import unittest

from scripts.audit_q6_fano_equivariant_connection_obstruction import run


class FanoEquivariantConnectionObstructionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run()

    def test_group_order_and_exact_distribution(self):
        self.assertEqual(self.data["group_order"], 168)
        self.assertTrue(self.data["expected_distribution_matches"])

    def test_intertwiner_space_is_zero(self):
        self.assertEqual(self.data["inner_product_numerator"], 0)
        self.assertEqual(self.data["hom_dimension"], 0)
        self.assertTrue(self.data["arithmetic_exact"])


if __name__ == "__main__":
    unittest.main()
