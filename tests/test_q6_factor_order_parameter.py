import unittest
from scripts.audit_q6_factor_order_parameter import audit, d_value

class TestQ6FactorOrderParameter(unittest.TestCase):
    def test_spectrum(self):
        r = audit()
        self.assertEqual(r["spectrum_multiplicities"], {"-1": 7, "0": 50, "1": 7})
        self.assertEqual(r["trace"], 0)
    def test_sector_values(self):
        self.assertEqual(d_value(1, 0), 1)
        self.assertEqual(d_value(0, 1), -1)
        self.assertEqual(d_value(1, 1), 0)
        self.assertEqual(d_value(0, 0), 0)
    def test_translation_disturbs_order_parameter(self):
        for v in range(1, 8):
            self.assertNotEqual(d_value(0, 0), d_value(v, 0))
            self.assertNotEqual(d_value(0, 0), d_value(0, v))

if __name__ == "__main__": unittest.main()